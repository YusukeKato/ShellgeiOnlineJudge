FROM python:3.12.16-slim-trixie@sha256:962f801b08c870ac2a51b72bf02dae38c9a4162319e5e882ec244e198188d54e AS python-base

# 初回APTからTLS検証とretry/redirect抑止を適用し、APT・shadow・zlib修正版を全派生stageへ継承する。
COPY ci/prepare_apt.sh /tmp/soj-prepare-apt.sh
RUN sh /tmp/soj-prepare-apt.sh debian /etc/ssl/certs/ca-certificates.crt \
    && apt-get install -y --no-install-recommends --only-upgrade \
        login.defs=1:4.17.5-0+deb13u1 passwd=1:4.17.5-0+deb13u1 \
        zlib1g=1:1.3.dfsg+really1.3.1-1+deb13u1 \
    && rm -f /tmp/soj-prepare-apt.sh /etc/apt/apt.conf.d/99soj-apt-bootstrap \
    && rm -rf /var/lib/apt/lists/*

# OS CA修正版を含むbaseから、pipと新規venvのseedもhash検証付きで更新する。
COPY ci/bootstrap_pip.py /tmp/soj-bootstrap-pip.py
RUN python /tmp/soj-bootstrap-pip.py --update-ensurepip \
    && rm /tmp/soj-bootstrap-pip.py

FROM python-base AS build-tools

# Poetryはbuild stageだけに置き、lock済み依存をruntime専用venvへ導入する。
RUN pip install --no-cache-dir poetry==2.5.1 certifi==2026.10.23 \
    && python -m venv /opt/venv
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="/opt/venv/bin:${PATH}"
WORKDIR /build
COPY pyproject.toml poetry.lock ./

FROM build-tools AS backend-dependencies
RUN poetry install --only main,backend --no-root --no-interaction --no-ansi

FROM build-tools AS runner-dependencies
RUN poetry install --only main,runner --no-root --no-interaction --no-ansi

FROM python-base AS runtime-common
LABEL org.opencontainers.image.version="3.0.4"

# backend・runner共通の最終イメージにDebianの修正済みPCRE2・glibc・zstd・OpenSSLを収録する。
RUN apt-get update \
    && apt-get install -y --no-install-recommends --only-upgrade \
        libpcre2-8-0=10.46-1~deb13u3 libc6=2.41-12+deb13u6 libc-bin=2.41-12+deb13u6 libzstd1=1.5.7+dfsg-1+deb13u1 \
        libssl3t64=3.5.10-1~deb13u1 openssl=3.5.10-1~deb13u1 openssl-provider-legacy=3.5.10-1~deb13u1 \
    && rm -rf /var/lib/apt/lists/*

ENV PATH="/opt/venv/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOME=/tmp
RUN groupadd --gid 10001 soj \
    && useradd --uid 10001 --gid 10001 --no-create-home --home-dir /tmp --shell /usr/sbin/nologin soj
WORKDIR /app/backend

# 専用API・DB・Docker実装へ依存しない共有packageと問題dataを収録する。所有者はrootのままにする。
COPY backend/soj_shared/ ./soj_shared/
COPY problems/v3/ ./problems/v3/
COPY problems/image/ ./problems/image/
USER 10001:10001

FROM runtime-common AS runner
COPY --from=runner-dependencies /opt/venv /opt/venv
COPY backend/soj_runner/ ./soj_runner/
CMD ["uvicorn", "soj_runner.main:app", "--host", "0.0.0.0", "--port", "8001", "--no-proxy-headers", "--no-access-log"]

# 最終stageを公開backendとし、target未指定の既存buildも公開API用imageを生成する。
FROM runtime-common AS backend
COPY --from=backend-dependencies /opt/venv /opt/venv
COPY backend/soj_backend/ ./soj_backend/
CMD ["uvicorn", "soj_backend.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-proxy-headers", "--no-access-log"]
