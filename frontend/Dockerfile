# --- Build Stage ---
FROM node:22.23.5@sha256:e13726ca604184d7a91fcacab1fc09eefd642dc28e79ac34e85540dd93b78cfb AS builder

WORKDIR /app/frontend

COPY frontend/package.json frontend/yarn.lock* ./
RUN yarn install --frozen-lockfile

COPY frontend/ ./
COPY backend/soj_shared/version.json /app/backend/soj_shared/version.json

# Viteのbuild成果物へ埋め込む公開情報だけを受け取る。
# DB資格情報などを含むルートの.envはbuild contextへコピーしない。
ARG VITE_SOJ_URL
ARG VITE_UPDATE_DATE
ARG VITE_X_URL
ARG VITE_GITHUB_REPO_URL
ARG VITE_GITHUB_AUTHOR_URL
ARG VITE_BLOG_URL
ARG VITE_MIXI2_URL
ENV VITE_SOJ_URL=${VITE_SOJ_URL} \
    VITE_UPDATE_DATE=${VITE_UPDATE_DATE} \
    VITE_X_URL=${VITE_X_URL} \
    VITE_GITHUB_REPO_URL=${VITE_GITHUB_REPO_URL} \
    VITE_GITHUB_AUTHOR_URL=${VITE_GITHUB_AUTHOR_URL} \
    VITE_BLOG_URL=${VITE_BLOG_URL} \
    VITE_MIXI2_URL=${VITE_MIXI2_URL}
RUN yarn typecheck
RUN yarn build

# --- Serve Stage ---
FROM nginx:1.31.11-alpine3.24@sha256:05bbdd396baa23e1a0d84ea5d8794b5fc2ff3f1039570159041fd859d7fec96e
LABEL org.opencontainers.image.version="3.0.3"

# nginx・X11/XPM・Brotli・zlib等のvendor修正版を維持し、CAの不信頼化も適用する。
# SOJでは使わないcurlを削除し、CVE-2026-92392対象のlibcurlも残さない。
# 通常の依存解決で削除し、将来ほかのpackageがlibcurlを要求したらbuildを停止する。
RUN apk add --no-cache --upgrade ca-certificates=20261020-r0 ca-certificates-bundle=20261020-r0 busybox=1.37.0-r32 busybox-binsh=1.37.0-r32 ssl_client=1.37.0-r32 libcrypto3=3.5.10-r0 libssl3=3.5.10-r0 libuuid=2.42.3-r1 libexpat=2.11.0-r0 libxml2=2.13.9-r5 libxslt=1.1.43-r4 pcre2=10.49-r0 zlib=1.4-r0 zstd-libs=1.6.0-r1 tiff=4.7.2-r0 libx11=1.8.14-r0 libxpm=3.5.20-r0 brotli-libs=1.2.1-r0 musl-utils=1.2.6-r3 \
    && apk --no-network del curl \
    && ! apk --no-network info --exists libcurl

# ビルド成果物をNginxの公開ディレクトリにコピー
COPY --from=builder /app/frontend/dist /usr/share/nginx/html

# 問題データを公開ディレクトリにコピー
COPY problems/ /usr/share/nginx/html/

# Nginx設定ファイルをコピー
COPY frontend/nginx/default.conf /etc/nginx/conf.d/default.conf

EXPOSE 443
CMD ["nginx", "-g", "daemon off;"]
