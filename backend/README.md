# Backend と runner

公開 API は `soj_backend.main:app`、内部 API は `soj_runner.main:app` です。
両者は `soj_shared` の型・検証処理だけを共有し、互いの実装を import しません。

## 開発とテスト

[Python の検査](../docs/DEVELOPMENT.md#ホストでの検査) · [Docker 統合テスト](tests/integration/README.md) · [ホスト監視 CLI](../docs/PRODUCTION.md#runnerとは独立したsandbox監視)

## 主な構成

- `soj_backend` は問題を読み、runner に実行を依頼し、結果を判定・保存します。
- `soj_runner` は認証と sandbox の起動・監視・回収を担当します。隔離を変える前に [制約](../SECURITY.md) を確認してください。
- `soj_shared` は入力・問題定義・通信形式・ログを扱い、DB や Docker に依存しません。
- `soj_tools` は問題整備と監視用です。本番イメージには含めません。

## 変更箇所の案内

| 変更したい内容 | 最初に読む実装 | 合わせて確認する契約 |
| --- | --- | --- |
| HTTP入力・DTO・status | `soj_backend/api/api_shellgei.py`、`soj_backend/models/public_api.py`、`soj_shared/submission_request.py` | [Public API](../docs/API.md) |
| 提出から判定・保存までの順序 | `soj_backend/submit_solution.py` | [提出use case](#提出use-case) |
| 正誤判定・画像検証 | `soj_backend/judge.py`、`soj_backend/image_validation.py` | [問題データ](../problems/README.md) |
| runnerへの通信・内部model | `soj_backend/runner_client.py`、`soj_shared/runner_protocol.py` | [内部runner protocol](#内部runner-protocol) |
| sandbox実行・回収・制限 | `soj_runner/run_shellgei.py`、`soj_runner/sandbox_executor.py`、`soj_runner/container_manager.py` | [SECURITY.md](../SECURITY.md)、[Docker統合テスト](./tests/integration/README.md) |
| DB保存・migration・権限 | `soj_backend/execution_log_repository.py`、`soj_backend/database_admin.py`、`soj_backend/migrations/` | [実行ログとDB migration](#実行ログとdb-migration) |
| 問題の読込・revision | `soj_shared/problem_repository.py`、`soj_shared/problem_schema.py` | [問題データ](../problems/README.md) |

## 提出use case

`SubmitSolutionService` は問題の存在確認 → runner 実行 → 判定 → ログ保存の順に処理し、`SubmissionResult` を返します。HTTP への変換は `api_shellgei.py` が担当します。

- 未登録・混雑・runner 停止は [HTTP エラー](../docs/API.md#http-statusとerror) として扱います。
- 時間切れや出力超過も結果を保存します。保存だけ失敗した場合は提出 ID なしで結果を返します。
- [テキスト判定](../problems/README.md#text判定) は `TextJudgeInput` を使い、ファイルを読みません。予期しない例外を不正解に変換しません。

## 内部runner protocol

backendからrunnerへの実行境界は、`soj_shared/runner_protocol.py`の
`RunnerGateway`、`RunnerExecutionRequest`、`RunnerExecutionResponse`と、
`soj_shared/models/execution.py`の`ExecutionResult`を正本とします。requestとresponseは
`protocol_version: 4`、backend生成の`request_id`、起動時検証済み
problem dataのSHA-256 `problem_revision`を必須とし、
未知version、未知field、欠落field、文字列・画像上限超過を拒否します。

requestは`protocol_version`、`request_id`、`problem_revision`、`shellgei`、
`problem_id`、responseは`protocol_version`、`request_id`、`problem_revision`と
構造化された`result`で構成します。両processのrevisionまたはrequest IDが
異なる場合は実行結果を受理せずfail-closedとします。
`result`は`status`、
分離した`stdout`・`stderr`、`exit_code`、`timed_out`、`truncated`、
`duration_ms`、任意の`artifact`・`display_artifact`・`error`を保持します。
`artifact`は判定用で、problem schemaと一致する`path`、`media_type`、Base64 `data`を保持します。
`display_artifact`は固定の`media/output.gif`・`image/gif`だけを許可し、採点には使いません。
両画像のdata合計にも既存の上限を適用します。version 3とは混在できません。
これは外部公開APIではなく、backendとrunnerを同時に更新する内部protocolです。
実行endpointはbody parse前にBearer認証し、認証後のbodyも8 KiBまでとします。
`/internal/health`はprocessのliveness、`/internal/ready`はproblem revisionと
sandbox poolのreadinessを返します。認証、body上限、readinessのsecurity上の
保証は[SECURITY.md](../SECURITY.md#runnerとdocker-socketの権限)を参照してください。
legacy submission APIとDBの互換列には結合済み出力・数字判定codeをmappingします。
v3 submission APIとDBの構造化列は分離した実行・判定情報を保持します。
公開field・HTTP status・legacy互換性の正本は[Public API](../docs/API.md)です。

## 実行ログとDB migration

`soj_backend/models/execution_log.py`の`ExecutionLogEntry`は、problem ID、command、構造化された
実行metadataと判定だけをrepositoryへ渡します。IP address、HTTP header、User-Agent、
画像artifact、内部errorはfieldとして受け取らず、`soj_backend/execution_log_repository.py`も
保存しません。利用目的、保持期間、backupを含むsecurity仕様は
[実行ログとDockerログ](../SECURITY.md#実行ログとdockerログ)を正本とします。

backendは起動時にschemaが`head`であることと、PostgreSQLのruntime roleの権限を
読み取りだけで確認します。未migration・未知revision・過剰/不足権限では受付を開始しません。
SQLiteの単体testではschema revisionだけを検査します。権限境界は実PostgreSQLで検証します。

管理処理は`soj_backend.database_admin`を使用します。`MIGRATION_DATABASE_URL`でschemaを
更新し、`head`指定時は`DATABASE_URL`のユーザー・passwordから専用runtime roleを設定します。
接続設定の条件は[共通する環境変数](../docs/DEVELOPMENT.md#共通する環境変数の条件)、
許可する権限は[DB権限境界](../SECURITY.md#dbの管理用資格情報と通常実行role)を参照してください。
CLIは`.env`を自動読込せず、失敗時にURL・SQL・内部例外を出力しません。
backendと管理CLIは、driver省略の`postgresql://`を`postgresql+psycopg2://`として
初期化します。SQLAlchemyの既定driverに依存せず、収録済みpsycopg2と既存のURL設定を維持します。

ComposeのDBにはhost portを設けません。管理service・コンテナ内clientの使用方法は
[DBへの管理アクセス](../docs/DEVELOPMENT.md#dbへの管理アクセス)を参照してください。
ホスト上で別途用意したDBへ接続する場合は、両URLをホストから到達できる同じDBへ明示し、repository rootで実行します。
管理用schema・専用roleの準備は、backendを停止して行います。

```sh
PYTHONPATH=backend poetry run python -m soj_backend.database_admin head
```

migrationとrole設定はそれぞれtransactionです。migration成功後にrole設定が失敗した場合は、
schemaだけ更新済みとなり得ます。backendを起動せず原因を解消して`head`を再実行してください。
role設定は冪等でpasswordも同期します。既存の特権role・他role所属・所有物があるroleは、
自動降格や所有者変更をせず拒否します。runtime用には新しい専用role名を使ってください。
DBのPUBLIC CREATE/TEMP、public schemaのPUBLIC CREATE、管理対象表・sequenceのPUBLIC権限を
取り消すため、他アプリと共用するDBにはそのまま適用しません。既存roleの列単位grant等が
ポリシーに反する場合も、検査で拒否し、無関係な権限を自動的に整理しません。

明示revisionへのrollbackはschemaだけを戻し、roleを削除しません。
低水準の`database_migrations` CLIはschema単体の検証用に残しますが、本番更新は管理CLIを使用します。
[本番の更新・既存環境移行](../docs/PRODUCTION.md#更新デプロイ)と
[ロールバック](../docs/PRODUCTION.md#ロールバック)を参照してください。

## 本番runtime image

[Dockerfile](Dockerfile) は共通ステージで [APT](../ci/prepare_apt.sh) と [pip](../ci/bootstrap_pip.py) を更新します。
Compose が `backend`（既定）と `runner` のビルド先を選びます。Poetry はビルド時だけ使い、`poetry.lock` から共通と各サービスの依存を導入します。

| 対象 | 収録するもの | 収録しないもの |
| --- | --- | --- |
| 共通 | API framework依存、`soj_shared`、schema v3と画像data | Poetry、pytest、ruff、mypy、型stub、test、開発CLI、legacy問題data・script |
| backend | `soj_backend`、Pillowによる画像判定、runner HTTP client、DB driver・repository・migration | Docker SDK、sandbox実行・管理module、runner endpoint |
| runner | `soj_runner`、内部API、Docker SDK、sandbox実行・管理module | 公開API、画像判定・Pillow、DB driver・repository・migration |

実行UID、read-only filesystem、socket権限は
[SECURITY.md](../SECURITY.md#backendrunnerの実行権限)、socket GIDの設定方法は
[開発手順](../docs/DEVELOPMENT.md#runner用socket-groupの設定)を正本とします。
本番container内にはPoetryがないため、運用commandは`python -m soj_backend.database_admin`
のように実行します。imageの検証方法は[Docker統合テスト](./tests/integration/README.md#本番runtime-imageの検証)を参照してください。

製品versionの管理とv3移行の概要は[リリース手順](../docs/RELEASE.md)を参照してください。

## 参考

下記記事を参考にさせていただきました。

- FastAPI + nginx: https://qiita.com/junzai/items/4b737a4fafbe888bc709
