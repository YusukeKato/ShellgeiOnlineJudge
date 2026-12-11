"""提出用の画像ツールに依存せず、既知の画像で回収・判定を検査する。"""

import base64
import gzip
from pathlib import Path


def write_image_command(data: bytes, extension: str) -> str:
    """テスト画像のバイトをsandbox内の所定の出力先へ復元するコマンドを返す。"""
    encoded = base64.b64encode(gzip.compress(data, mtime=0)).decode("ascii")
    return f"echo {encoded} | base64 -d | gzip -dc > media/output.{extension}"


def animated_gif_command() -> str:
    """表示検査用の10フレームGIFを、公開APIの文字数上限内で出力する。"""
    return write_image_command(
        Path(__file__).with_name("ten_frames.gif").read_bytes(), "gif"
    )
