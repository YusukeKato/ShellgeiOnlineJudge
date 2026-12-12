# 配備用ファイル

[開発環境](../docs/DEVELOPMENT.md) · [本番ホスト](../docs/PRODUCTION_HOST.md) · [本番運用](../docs/PRODUCTION.md)

## image構成

- [sandbox](sandbox/README.md) は提出を実行する Ubuntu 環境です。
- [PostgreSQL](../docs/PRODUCTION.md#postgresql派生image) は本番 DB 用に更新を加えたイメージです。

## 補助スクリプト

| ファイル | 役割 |
| --- | --- |
| [rootless-compose.sh](rootless-compose.sh) | 接続先が rootless であることを確認し、ソケットのパスを runner に渡して Compose を実行 |
| [ci/deploy.py](../ci/deploy.py) | CI の結果を確認して SSH で転送 |
| [production.py](production.py) | 検証済みイメージを既存環境へ反映。失敗時は [自動配備の復旧手順](../docs/AUTODEPLOY.md#4-失敗した場合) を参照 |
