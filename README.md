# SHELLGEI ONLINE JUDGE

[シェル芸オンラインジャッジ](https://shellgei-online-judge.com/) は、シェルコマンドで問題を解く Web アプリです。

## 初めて開発する方へ

- **検査だけ**なら [Python](docs/DEVELOPMENT.md#ホストでの検査) または [frontend](docs/DEVELOPMENT.md#frontendをホストで検査する場合) から。Docker・DB・TLS は不要です。
- **全体を起動する**なら [開発手順](docs/DEVELOPMENT.md#目的別の入口) に沿って rootless Docker を準備します。
- 変更前に [作業規約](AGENTS.md)、変更後に [反映方法](docs/DEVELOPMENT.md#変更を反映する) と [検査一覧](docs/DEVELOPMENT.md#変更内容に応じた検査) を確認してください。
- 日々の検査・作問・依存確認・CI 確認には [保守コマンド](docs/DEVELOPMENT.md#保守コマンド) を使えます。

## 全体の構成

[画面と nginx](frontend/README.md) → [公開 API](docs/API.md) → [backend](backend/README.md) → runner → [sandbox](deploy/sandbox/README.md)

runner だけが Docker ソケットを使います。提出ごとに隔離して実行し、backend が結果を判定して DB に保存します。
**提出コマンドや回答例をホストや backend で実行しないでください。**

## 開発・仕様の文書

| 目的 | 読む順番 |
| --- | --- |
| 問題を作る | [設計と提案](docs/problem-authoring.md) → [既存の設計記録](docs/problem-design-notes.md) → [問題データと判定](problems/README.md) |
| 実行環境を変える | [隔離と制約](SECURITY.md) → [Docker 統合テスト](backend/tests/integration/README.md) |
| リスクを調べる | [未解決の課題と検証記録](docs/security/README.md) |

## 運用・公開の文書

| 目的 | 読む順番 |
| --- | --- |
| 初回構築 | [ホストと TLS](docs/PRODUCTION_HOST.md) → [本番設定と起動](docs/PRODUCTION.md) → [自動配備](docs/AUTODEPLOY.md) |
| 変更の公開 | [CI と成果物](docs/CI.md) → [配備の確認](docs/AUTODEPLOY.md#3-pushして確認する) ／ [リリース](docs/RELEASE.md) |
| 障害対応 | [配備失敗](docs/AUTODEPLOY.md#4-失敗した場合) → [復旧](docs/PRODUCTION.md#ロールバック) ／ [運用スクリプト](deploy/README.md) |

## 履歴・過去の設計

[更新履歴](UPDATE_HISTORY.md) · [v3 移行](docs/refactoring/README.md) · [移行前の挙動](docs/refactoring/legacy-behavior.md)

## 謝辞

- 旧sandboxで[シェル芸botのDockerイメージ](https://github.com/theoremoon/ShellgeiBot-Image)を利用していました。現在の構成は[独自sandbox文書](./deploy/sandbox/README.md)を参照してください
- [jiro4989/websh](https://github.com/jiro4989/websh)のシステム構成を参考にしています

## 参考

- [上田ブログ/シェル芸のトップページ](https://b.ueda.tech/?page=01434)
- [theoremoon/ShellgeiBot-Image](https://github.com/theoremoon/ShellgeiBot-Image)
- [ryuichiueda/ShellGeiData](https://github.com/ryuichiueda/ShellGeiData)
- [jiro4989/websh](https://github.com/jiro4989/websh)
- [シェル芸bot](https://x.com/minyoruminyon)

## License

- [Apache License 2.0](./LICENSE)
