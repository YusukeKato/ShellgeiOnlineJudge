"""Dockerfileの固定値を読み、Alpine共通パッケージの変更漏れを見つける。"""

from collections import defaultdict
import gzip
from pathlib import Path
import re
import tarfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
IMAGES = {
    "db": "deploy/postgres/Dockerfile",
    "frontend": "frontend/Dockerfile",
    "backend/runner": "backend/Dockerfile",
    "sandbox": "deploy/sandbox/Dockerfile",
}

# 修正版の下限は、ビルドに使う固定値を誤って下げても検出できるよう独立させる。
COMMON = (
    "busybox>=1.37.0-r32",
    "busybox-binsh>=1.37.0-r32",
    "ssl_client>=1.37.0-r32",
    "libcrypto3>=3.5.10-r0",
    "libssl3>=3.5.10-r0",
    "musl>=1.2.6-r3",
    "musl-utils>=1.2.6-r3",
    "zlib>=1.4-r0",
    "zstd-libs>=1.6.0-r1",
    "libxml2>=2.13.9-r5",
    "libxslt>=1.1.43-r4",
)
ALPINE_MINIMUM = {
    "db": (*COMMON, "krb5-libs>=1.22.3-r0"),
    "frontend": (
        *COMMON,
        "libexpat>=2.11.0-r0",
        "libx11>=1.8.14-r0",
        "libxpm>=3.5.20-r0",
        "brotli-libs>=1.2.1-r0",
    ),
}


def pinned_packages(text: str) -> dict[str, str]:
    """最終Alpineステージの明示固定を取り出し、未固定・重複や未知の書式で停止する。"""
    stage = text.rsplit("\nFROM ", 1)[-1].replace("\\\n", " ")
    lines = re.findall(r"^RUN apk add --no-cache --upgrade ([^&\n]+)", stage, re.M)
    if len(lines) != 1:
        raise ValueError("expected one pinned runtime apk add")
    pins: dict[str, str] = {}
    for token in lines[0].split():
        name, _, version = token.partition("=")
        if not re.fullmatch(r"[a-z0-9.+_-]+=\S+-r\d+", token) or name in pins:
            raise ValueError(f"invalid or duplicate pin: {token}")
        pins[name] = version
    return pins


def alpine_inventory() -> tuple[str, dict[str, dict[str, str]]]:
    """同じ配布系列のDBとfrontendで共通の固定値・下限対象の抜けを検査する。"""
    inventory: dict[str, dict[str, str]] = defaultdict(dict)
    branches = set()
    for image, minimum in ALPINE_MINIMUM.items():
        text = (ROOT / IMAGES[image]).read_text()
        branch = re.search(r"-alpine(\d+\.\d+)@", text.rsplit("\nFROM ", 1)[-1])
        if not branch:
            raise ValueError(f"{image}: unknown Alpine branch")
        branches.add(branch[1])
        pins = pinned_packages(text)
        # musl本体はmusl-utilsが要求するため実イメージだけで下限を確認。
        missing = {rule.split(">=")[0] for rule in minimum} - {"musl"} - pins.keys()
        if missing:
            raise ValueError(f"{image}: missing pins {sorted(missing)}")
        for name, version in pins.items():
            inventory[name][image] = version
    if len(branches) != 1:
        raise ValueError("check Alpine branches separately")
    for name, versions in inventory.items():
        if len(set(versions.values())) != 1:
            raise ValueError(f"inconsistent {name}: {versions}")
    return branches.pop(), dict(inventory)


def alpine_versions(branch: str) -> dict[str, set[str]]:
    """本番amd64用の公式一覧をHTTPSで取得する。候補表示専用で、展開やインストールは行わない。"""
    versions: dict[str, set[str]] = defaultdict(set)
    for channel in ("main", "community"):
        url = f"https://dl-cdn.alpinelinux.org/alpine/v{branch}/{channel}/x86_64/APKINDEX.tar.gz"
        with (
            urlopen(url, timeout=30) as response,
            gzip.GzipFile(fileobj=response, mode="rb") as stream,
            tarfile.open(fileobj=stream, mode="r|") as archive,
        ):
            if not response.url.startswith("https://"):
                raise ValueError("HTTPS required")
            for entry in archive:
                if entry.name != "APKINDEX":
                    continue
                if not entry.isfile() or entry.size > 64 * 1024 * 1024:
                    raise ValueError(f"invalid APKINDEX: {channel}")
                data = archive.extractfile(entry)
                if data is None:
                    raise ValueError(f"invalid APKINDEX: {channel}")
                pairs = re.findall(rb"^P:([^\n]+)\nV:([^\n]+)", data.read(), re.M)
                if not pairs:
                    raise ValueError(f"empty APKINDEX: {channel}")
                for name, version in pairs:
                    versions[name.decode()].add(version.decode())
                break
            else:
                raise ValueError(f"missing APKINDEX: {channel}")
    return dict(versions)


def check_dependencies(online: bool) -> int:
    """Alpine配布終了は非ゼロで通知し、DebianとUbuntuの明示固定値も表示する。"""
    branch, packages = alpine_inventory()
    available = alpine_versions(branch) if online else None
    unavailable = False
    for name, images in sorted(packages.items()):
        pin = next(iter(images.values()))
        print(f"alpine {name}={pin} ({', '.join(images)})")
        if available is not None and pin not in available.get(name, set()):
            print("  unavailable, listed:", sorted(available.get(name, set())))
            unavailable = True
    for image in ("backend/runner", "sandbox"):
        text = (ROOT / IMAGES[image]).read_text()
        for pin in sorted(set(re.findall(r"(?<!\S)[a-z][a-z0-9+.-]*=[0-9]\S*", text))):
            print(f"{image} {pin}")
    return int(unavailable)
