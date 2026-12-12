# セキュリティ課題と対応状況

[未解決課題](#issue-tracker) · [次の作業](#recommended-next-steps) · [本番での確認](#production-only-verification) · [テスト](#test-coverage) · [過去の調査](#current-baseline)

隔離の仕様は [SECURITY.md](../../SECURITY.md)、運用手順は [本番運用](../PRODUCTION.md) を参照してください。
以下は記録時点の評価です。対応前に対象コミット・配備版・実機設定を照合します。

## Issue tracker

### Open / Partially resolved / Deferred

| 課題 | 優先度・状態 | 残るリスクと次の作業 |
| --- | --- | --- |
| [SOJ-022](#soj-022の現在の停止対象) | P1・一部対応（スキャナー分類 High/Critical） | 残存する指摘を公式修正版と照合。対象 main の CI・署名・配備を確認 |
| [SOJ-002](#open-issue-details) | P1・一部対応（Medium） | runner 停止後の独立した期限強制がない。ホスト監視と通知の接続を確認 |
| SOJ-006 | P1・保留（Medium） | runner 侵害時に同一 daemon の DB・画面・TLS 鍵に影響。専用ホストか使い捨て VM への分離を検討 |
| SOJ-012 | P2・一部対応（Medium） | ログ制限ではホスト I/O・DB・イメージ容量を制御できない。専用領域・クォータ・監視を検討 |
| SOJ-019 | P2・一部対応（Medium） | [CI](../CI.md) の必須検査・レビュー保護、署名・[配備と復旧](../AUTODEPLOY.md) を照合。初期取得時の間接依存と第三者イメージの供給元検証は未完 |
| SOJ-021 | P3・一部対応（Low） | 非公開の脆弱性報告窓口と受付手順を決定 |

## Recommended next steps

### 作業再開手順

1. 最新 main と作業ツリーを確認し、[前回の確認範囲](#current-baseline) からの差を調べます。
2. 成立条件・影響・優先度を再評価し、緊急度の高い項目から対応します。未確認事項と本番固有の条件を区別してください。
3. [作業規約](../../AGENTS.md) に従って修正・テスト・文書を同期し、結果と未確認範囲を記録します。

## SOJ-022の現在の停止対象

最新の判定は対象コミットの [CI とスキャン結果](../CI.md#scannerと停止条件) で確認します。
**停止対象 0 件でも、脆弱性がないとは限りません。** 過去の結果や取得失敗を現在の安全性の根拠にしないでください。

## SOJ-022の一時許容と撤去条件

旧リスク受容policyは2026-10-04、旧Python誤検出例外は2026-10-05に失効し、非適用の監査記録として残っています。
統合候補`e52b19b`の記録では適用0です。policy・専用処理の撤去は未実施で、別の変更としてレビューします。
[当時の承認条件・影響評価・撤去条件](./dependency-remediation-history.md#soj-022の一時許容と撤去条件)を保存しています。
現行の期限・実装照合・失効時の挙動は[CI文書](../CI.md#未修正python脆弱性の一時的なリスク受容)を参照してください。
期限延長・対象拡張を、この履歴を根拠に行わないでください。

## SOJ-022：依存・imageの是正記録

過去の依存・DB・Python・独自sandboxの是正と検証結果は、
[依存・image是正の記録](./dependency-remediation-history.md#soj-022依存imageの是正記録)へ移しました。
当時の結果を現在のscan・本番確認として扱いません。

## Resolved issues

解決済み課題の一覧、commit、testとSOJ-011・SOJ-020の詳細は
[解決済み課題と部分対応の検証記録](./resolved-issues.md#resolved-issues)へ移しました。
現在の残存経路は[未解決課題](#open--partially-resolved--deferred)で管理します。

## Open issue details

### SOJ-002: runner crash後の独立した期限強制

問題:

- watchdogはrunner process内のthreadであり、runner停止中は期限を強制できません。
- Docker daemonだけでsandboxを期限切れにする機能は実装していません。
- runnerが再起動しない場合、sandboxは起動時回収まで残る可能性があります。

重要性:

- Composeの`restart: always`と起動時回収が正常に働けば、残存時間は限定されます。
- daemon障害やrunner再起動失敗が重なる場合は、回収が遅延します。

現在の防御:

- owner・runner instance labelと一意なcontainer名
- 同じownerの旧sandboxをpool作成前に削除し、失敗時はrunner起動を拒否
- containerをcreate直後から管理し、start前の失敗も名前から回収
- 回収確認不能なcontainer名をprocess内hard capへ保持
- cleanupの直列化と、実行thread終了後の最終削除
- Composeの`restart: always`
- rootless daemonを読み取るホスト監視CLI。runner状態とowner単位のsandbox残存・台数異常・instance混在を検出

不足と次の対応:

- ホスト監視CLIをproductionの定期監視・alertへ接続する（repository上の実装・検証のみ完了）
- 1 ownerにつきrunnerを1 instanceに限定する
- runnerとは独立したreaperによる期限強制が必要か運用要件を決定する
- 独立したreaperを追加する場合は、Docker socket権限の増加と分離方法を先に評価する

想定変更範囲:

- production監視・alert設定
- 必要と判断した場合のみ、runnerと独立した回収component

[2026-09-05の実装・検証記録](./resolved-issues.md#soj-002-ホスト監視cliの部分対応)を参照してください。

残存リスクを踏まえ、SOJ-002はMedium、P1、Partially resolvedとします。

## Deferred issues

### Architecture変更が必要

- SOJ-006は、runnerを専用hostまたは使い捨てVMへ移す必要があります。
  現在の内部HTTPは平文・固定URLであり、そのまま別hostへ公開してはいけません。

### Product方針が必要

- SOJ-021の非公開脆弱性報告窓口は、運用判断が必要です。

### CI・運用基盤が必要

- SOJ-019は、構成したCIとSSH promotionの実運用確認、review保護、第三者供給元検証が必要です。

Deferredは不要という意味ではありません。
必要な前提が整った時点でseverityとpriorityを再評価してください。

## Production-only verification

### 外側reverse proxy、TLS、client IP

- Repository guarantees:
  - Compose frontendは既定で`127.0.0.1:8443`だけに公開します。
  - 内部nginxはTLS 1.2/1.3、body・connection・proxy timeoutを設定します。
  - frontendは第三者script・外部fontを読み込まず、CSPで同一originへ制限します。
- Development environment verified:
  - repositoryのnginx設定testとlocal smoke testがあります。
  - rootless Docker上の実nginxで、CSP、Vite asset配信、第三者script不在を確認しています。
- Production verification required:
  - 公開443のTLS設定、証明書更新、HSTS、Host allowlist
  - upstream証明書検証、実client単位rate/connection limit、XFF trust
  - client IPを揮発性の受付制御だけに使用し、proxy・WAF・分析基盤へ
    raw値やhashを保存しないこと

### rootless Docker、kernel、runtime isolation

- Repository guarantees:
  - wrapperはlocal Unix socket以外とrootful daemonを拒否します。
  - Composeはrunnerの接続先をUnix socketへ固定し、runnerはrootless・cgroup条件と
    sandboxの制限実効値を検査します。
  - runner単体には接続先schemeを拒否する検査はなく、Compose外でもlocal rootless
    Unix socketを明示する運用が必要です。
- Development environment verified:
  - 直近のDocker統合testでrootless・cgroup v2・systemd、resource制限と隔離設定を確認。
    検証内容は[Docker統合テスト](../../backend/tests/integration/README.md)を参照します。
- Production verification required:
  - Docker、containerd、runc、kernelのversionとsecurity update
  - cgroup delegation、builtin seccomp、AppArmor/SELinuxの実状態
  - rootless userのsubuid/subgidと、専用VM・専用userの維持

### storage、logging、monitoring、backup

- Repository guarantees:
  - DB execution logとCompose service logには上限があります。
  - 現在の制限値は`SECURITY.md`を正本とします。
- Development environment verified:
  - retention unit・PostgreSQL integration testを実行しました。
  - 動的sandboxのlogging driver `none`とPID 1のstdio分離を検証しました。
- Production verification required:
  - VM、Docker data、DB volumeの容量・inode quotaとalert
  - PostgreSQL WAL、autovacuum、backup、restore test
  - orphan sandbox、Docker error、429、5xx、timeoutの監視

### secretsと権限

- Repository guarantees:
  - `.env`、TLS key、Git履歴はDocker build contextから除外します。
  - runner secretはbackendとrunnerだけへ渡します。
- Development environment verified:
  - R3-025でGit履歴と現在の作業treeをGitleaksでscanし、検出なし。
    対象commitと検証範囲は[R3-025の検証記録](../refactoring/README.md#r3-025-harden-ci-and-software-supply-chain-checks)を参照。
    GitHub上での継続実行は反映後に確認する。
- Production verification required:
  - secret生成・rotation・保管、`.env` mode、backup暗号化
  - GitHub token権限、branch protection、secret scanning、push protection
  - TLS private keyをrunner daemonの影響範囲から分離できるか

## Test coverage

非Docker検査は[開発手順](../DEVELOPMENT.md#6-テスト)、Dockerの実行条件とコマンドは、
[Docker統合テスト](../../backend/tests/integration/README.md)を参照してください。

### 不足しているtest

- Docker create応答timeoutとdaemon停止を使うfailure test
- 外側proxyを含むpublic Host allowlistとsecurity header
- 対象main SHAでのOIDC署名・required checks・本番配備の実運用確認（統合候補のCIは確認済み）
- 外側proxyと複数送信元を含む負荷・公平性test

fork bomb、host disk枯渇、daemon停止等は、通常の開発PCで実行しません。
必要な場合は、watchdogとsnapshot復元を備えた使い捨てVMを使用してください。

<details>
<summary>検査と実装の対応表</summary>

### 現在存在する重要test

- `backend/tests/test_input_validation.py`
  - problem ID、path traversal、command長、NUL、extra JSON field
- `backend/tests/test_container_manager.py`
  - hard cap、rootless/cgroup fail-closed、create/start失敗、
    起動時回収、cleanup競合
- `backend/tests/test_run_shellgei.py`
  - archive準備、exec、artifact取得、cleanupの失敗、timeout、出力上限、
    stdout/stderr・終了code分離、invalid UTF-8、NUL、文字数上限、所要時間、
    実行slot、kill完了待ち、background cleanup
- `backend/tests/test_runner_boundary.py`
  - secret、version付き固定schema、response上限、backend/runner分離、
    problem revision・request ID不一致の拒否
- `backend/tests/test_runner_http_security.py`
  - body読込前の認証、認証後body上限、HTTP framing
- `backend/tests/test_public_api_v3.py`、`test_http_boundary.py`
  - v3 DTO・HTTP status、内部error非公開、Host・slash・security header
- `backend/tests/test_database_migrations.py`、`test_execution_log_retention.py`
  - migration、retention、NUL、commit失敗時rollback、非同期保存・保存失敗時の応答
- `backend/tests/test_runner_protocol.py`
  - version 3 request/response JSON往復、未知version・field、構造化resultの
    status整合性・不変性・合計上限
- `backend/tests/test_text_judge.py`
  - text空白規則、literal衝突、終了code・stderr policy、timeout、切り詰め
- `backend/tests/test_image_judge.py`
  - JPEG/GIF、欠損・破損・path・MIME、全画素比較、旧先頭除外の回帰
- `backend/tests/test_problem_repository.py`
  - 起動時schema・画像・manifest検証、不変lookup、revision再計算
- `backend/tests/test_nginx_config.py`
  - nginx directiveの静的確認
- `backend/tests/integration/test_nginx_admission.py`
  - 実nginxで、非実行requestと正常requestが
    共有のsandbox開始枠を消費しないこと
- `backend/tests/integration/test_docker_executor.py`
  - 実containerの起動時回収、filesystem、resource、logging、
    isolation、stdout/stderr・終了code、timeout、画像、状態分離
- `backend/tests/integration/test_postgres_retention.py`
  - 実PostgreSQLのmigration・transactional DDL rollback、期間・件数制限、
    NUL保存、lock timeoutとrollback後の再保存
- `backend/tests/integration/test_full_problem_regression.py`
  - manifestに登録された全回答例の判定（画像問題は convert 未収録による wrong_image）
- `backend/tests/integration/test_runtime_images.py`
  - build済み本番imageの非root・依存境界・socket group、内部network上の実行・判定・DB保存
- `backend/tests/integration/test_compose_e2e.py`
  - 実ComposeのTLS nginx・提出・DB保存、認証/revision拒否、DB/runner停止復帰、browser操作、全問題回帰
- `backend/tests/test_ci_policy.py`、`test_supply_chain.py`と`ci/`
  - workflow権限境界、toolの改変・symlink拒否、脆弱性gate、実scannerの検出・異常終了
- `frontend/src/legacy_behavior.test.jsx`、`playground.test.jsx`
  - typed API検証、正解・不正解・実行失敗・判定エラー表示、timeout、abort、
    二重送信と問題選択・提出responseの競合

</details>

## Current baseline

[初回監査](audit-2026-08-23.md) · [依存更新とスキャン](dependency-remediation-history.md) · [解決済みの課題](resolved-issues.md)

<details>
<summary>2026 年 10 月の限定照合と確認範囲</summary>

この節は記録済みの照合対象を示します。以降の限定確認で全体監査のbaselineを更新したとは扱いません。
2026-10-17のDB保存受付の確認は[Current security status](#current-security-status)、
10月11日・7日の依存更新の範囲は[SOJ-022の確認時点](#soj-022の現在の停止対象)を参照してください。
本番host・公開proxy・WAF・実際のDB・監視基盤は、別途確認が必要です。

- 限定照合日: 2026-10-07
- branch: `integration/security-and-three-problems-20261007`
- 確認対象commit: `e52b19b780fef0af5a5676c4613707e6127eae7e`
- commit subject: `Merge runtime security fixes and three new problems`
- 確認時のworktree: clean
- 対象: SOJ-022の限定更新と問題62・63・PRACTICE-od-01の統合差分、ローカル検証、同一commitのGitHub CI
- 当該照合の変更: Python・対象OS library・source-map-jsの更新と3問追加を統合。詳細は[統合候補の検証結果](./dependency-remediation-history.md#2026-10-07の統合候補とgithub-ci)を参照
- 対象外: 未解決課題全体の再監査、本番host、外側reverse proxy、WAF、実際の本番DBと監視基盤

全体監査の過去baselineは2026-09-06の`34a9041`です。この限定確認によって、他の未解決課題を解決済みとは扱いません。

baseline以降に変更がある場合は、先に差分を確認してください。

```sh
git status --short
git log -1 --oneline
git diff e52b19b780fef0af5a5676c4613707e6127eae7e
```

この文書に記録されたscan・修正確認は、次の時点と対象に限ります。最新scanの再実行結果ではありません。

| 記録時点 | 対象と確認範囲 | 残る確認 |
| --- | --- | --- |
| 2026-10-11 | gosu・textimgのGo 1.26.9への更新とrootless統合。個別ID・結果は[Go更新記録](./dependency-remediation-history.md#2026-10-11のgo標準library更新) | 記録時点では同一headの全CI成功までmerge・配備を停止 |
| 2026-10-07 | 統合候補`e52b19b`のsource・5製品で停止対象・例外・リスク受容0。非ブロック指摘は残る。[GitHub CI確認記録](./dependency-remediation-history.md#2026-10-07の統合候補とgithub-ci) | mainの同一SHAのCI・署名・本番配備とは別の結果 |

</details>

## Current security status

以下の「現在」は各検証時点を指します。現在の対応事項は [課題一覧](#issue-tracker) で管理します。

<details>
<summary>過去の対応と検証結果（本番の現況を示すものではありません）</summary>

- [12月9日のランタイム更新](./dependency-remediation-history.md#2026-12-09のランタイム更新)
- [12月5日の依存更新とCI復旧](./dependency-remediation-history.md#2026-12-05の依存更新とci復旧)
- [提出用UbuntuのOpenSSL・TIFF・util-linux更新](./dependency-remediation-history.md#2026-12-03の提出用ubuntu更新)
- [定期CIの失敗原因と依存更新後のローカル検証](./dependency-remediation-history.md#2026-12-02のsupply-chain-ci修正)
- [frontend・提出用UbuntuのExpat更新](./dependency-remediation-history.md#2026-11-26のexpat更新)
- [本番4イメージのzstd更新とUbuntu版の追跡](./dependency-remediation-history.md#2026-11-25のzstd更新)
- [frontendのnginx更新](./dependency-remediation-history.md#2026-11-24のnginx更新)

- [backend・runnerのDebian glibc更新](./dependency-remediation-history.md#2026-11-22のdebian-glibc更新)

- [frontend・DBのlibxml2更新](./dependency-remediation-history.md#2026-11-21のlibxml2更新)

- [frontend nginxとfrontend・DBのOpenSSL更新](./dependency-remediation-history.md#2026-11-19のnginxopenssl更新)

- backend・runnerの共通依存に関する[FastAPIの是正記録](./dependency-remediation-history.md#2026-11-18のfastapi更新)。

- PostgreSQLの同一major内更新、gosu・textimgのGo build版、Ubuntu sandboxのglibcを修正版へ固定します。
  DBの旧版との実version遷移・volume互換性、最終binaryのGo inventoryとglibc実packageの下限を検査します。
  公開悪用の成立とpackage該当を分け、host kernel・Docker更新を完了したとは扱いません。
  [2026-11-14の是正記録](./dependency-remediation-history.md#2026-11-14のpostgresqlgoglibc更新)を参照してください。

- build/CI用NodeとPlaywrightのprivate Nodeを、公式修正版へ限定更新します。
  public nginx/Pythonの実行経路と分けて評価し、実binary・通常build/画面・OS CAを確認します。
  [2026-11-12の是正記録](./dependency-remediation-history.md#2026-11-12のnode更新)を参照してください。

- frontend・DBのlibxsltとDBのkrb5-libs、開発/build用Vite・minimatchを限定更新します。
  固定値は各Dockerfile・frontend package/lockを正本とし、実imageの修正下限・DB互換性・通常の開発検査を確認します。
  package検出と公開経路の悪用成立を区別し、Vite dev serverを本番nginxと混同しません。
  [2026-11-11の是正記録](./dependency-remediation-history.md#2026-11-11のxsltkerberosviteminimatch更新)を参照してください。

- backend・runnerとCI用browserのDebian zlibをvendor修正版へ限定更新します。
  共通Python baseで更新し、実package下限と通常のgzip・CRC処理、API・DB・画面を検査します。
  package検出を公開入力からのmemory破壊成立とは扱いません。
  [2026-11-09の是正記録](./dependency-remediation-history.md#2026-11-09のdebian-zlib更新)を参照してください。

- Pydantic・SQLAlchemyと開発toolの依存更新を統合します。対象versionはlockを正本とし、
  JSON/Pythonの入力検証、DB保存・migration・復旧、実imageの責務分離とfrontendを検査します。
  [2026-11-08の依存統合記録](./dependency-remediation-history.md#2026-11-08の依存統合)を参照してください。

- frontendとDBのAlpine zlibを、追加のmemory安全性修正を含むvendor版へ限定更新します。
  固定値は各Dockerfileを正本とし、実imageのpackage下限と通常のHTTP/TLS・DB互換性を検査します。
  CVE-2026-4738のpackage検出をSOJでの公開RCE成立とは扱いません。
  [2026-11-08の是正記録](./dependency-remediation-history.md#2026-11-08のzlib更新)を参照してください。

- APTの初回取得を保護し、OpenTelemetry APIと開発検査用Undiciを限定更新します。
  固定値は[APT bootstrap](../../ci/prepare_apt.sh)と各lock、到達条件と検証範囲は
  [2026-11-06の是正記録](./dependency-remediation-history.md#2026-11-06のaptotelundici更新)を参照してください。

- frontendの開発検査用minimatchを修正版へ限定overrideしています。
  既存callerでは告知の最適化条件を選択しておらず、本番nginxへも収録しませんが、
  依存自体の修正版を使用します。固定値は[package](../../frontend/package.json)と[lock](../../frontend/yarn.lock)を正本とします。
  [2026-11-04の記録](./dependency-remediation-history.md#2026-11-04のminimatch更新)に、互換性と未修正項目の区別を記載しています。

- frontendのExpatをvendor修正版へ限定更新し、実frontend imageに収録されたpackageの下限を検査します。
  固定値は[frontend Dockerfile](../../frontend/Dockerfile)を正本とします。
  [2026-11-03の是正記録](./dependency-remediation-history.md#2026-11-03のfrontend-expat更新)に対象と検証範囲を記載しています。
  公開HTTPからのXML処理への到達は未確認で、Python内蔵版・Ubuntu sandbox・hostのExpatを同時に是正したとは扱いません。

- certifiの追加CA削除とPlaywright driverのCA対策を含むDependabot更新を反映しています。
  build・CI用certifiもrunnerのlockと同期し、TLS検証とCA拒否検査を維持します。
  対象・互換性の評価は[2026-11-01の依存統合記録](./dependency-remediation-history.md#2026-11-01の依存統合)を参照してください。

- Python・内蔵Expat、sandboxのBrotli、DBのOpenSSL、frontend/DBのmusl-utilsと
  共有依存OpenTelemetry APIを限定更新します。固定値は各Dockerfile・lockを正本とします。
  根拠・到達条件と検査範囲は
  [2026-10-28の限定是正記録](./dependency-remediation-history.md#2026-10-28のruntime修正更新)を参照してください。
  対象headのCI・署名・本番確認はPRで照合し、API・DB契約とsandbox・TLS制限は維持します。

- frontendのBrotli runtime libraryと、開発検査用のZod・Undiciをvendor修正版へ限定更新しています。
  固定値は[frontend Dockerfile](../../frontend/Dockerfile)と[lock](../../frontend/yarn.lock)を正本とします。
  収録packageから公開request経由の悪用成立までは確認していません。
  対象経路・検証範囲・残存事項は
  [2026-10-25の限定是正記録](./dependency-remediation-history.md#2026-10-25のbrotlizodundici更新)を参照してください。
  TLS・CA、API・sandbox制限、scan停止条件は維持します。

- frontendの不要なcurl/libcurlを通常のpackage依存解決で削除し、
  CVE-2026-92392の対象client/libraryを実行用imageへ残さない構成にしています。
  nginx本体・module・起動script、CA、外部端末向けcurl例は維持します。
  対象と検証範囲は[2026-10-22の限定是正記録](./dependency-remediation-history.md#2026-10-22のfrontend-curllibcurl削除)を参照してください。
  ローカル候補の検証と本番反映の完了を区別し、CI・配備は対象commitで別途確認します。

- eMudhra中間CA鍵漏えいへの対応として、OS CA、runnerのcertifi、Pythonのpip/ensurepip、
  Node.js・Goのbuild環境を更新します。
  現行version・取得hashは[lock](../../poetry.lock)を正本とします。
  [2026-10-21の限定是正記録](./dependency-remediation-history.md#2026-10-21のcertifi信頼ストア更新)に
  公式情報・到達条件・検証範囲を記載しています。TLS検証とscan停止条件は維持します。
  [CA検査](../CI.md#ca信頼ストアの検査)で漏えいCA経由の12 chainの拒否と正常chainの許可を必須にします。
  その他の固定値は各Dockerfile・`ci/bootstrap_pip.py`を正本とします。
  本番hostの更新は運用者の担当であり、アプリimageの配備とは別に確認します。
- frontendのnginx baseとX11/XPM libraryをvendor修正版へ更新しています。
  共有TLS session cacheを使うため、nginxのTLS session ticketの指摘も対象です。
  X11/XPMはimageへ収録されていますが、通常のHTTP処理からの到達経路は確認していません。
  固定versionは[frontend Dockerfile](../../frontend/Dockerfile)を正本とし、実imageのversion検査と
  最新DBによるscanを併用します。対象・検証時点・残存指摘は
  [2026-10-19の是正記録](./dependency-remediation-history.md#2026-10-19のfrontend-nginxx11xpm更新)を参照してください。
  TLS検証、API・sandbox制限、scanの停止条件は維持します。
- backend用Pillowを13.0.0へ更新し、12.3.0までが対象となる画像decoderの公開指摘に対応します。
  現在のversionは[依存定義](../../pyproject.toml)と[lock](../../poetry.lock)を正本とします。
  [GIFコメント解析の指摘](https://github.com/python-pillow/Pillow/security/advisories/GHSA-74r2-7ff9-mjj2)は、
  sandboxから返るGIFをbackendが開く処理へ到達します。byte上限は維持しますが、画素上限だけでは
  コメント解析のCPU負荷を制御できません。750,000 bytes以内での実際の可用性影響は未計測です。
  [13.0.0の互換性変更](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html)に対し、
  画像判定・GIFの原本bytes、frame・delay・loop保持、破損入力・上限検査を回帰対象とします。
  sandboxとrunnerの制限、判定方法、public APIの仕様は維持します。
- DB遅延時の実行ログ滞留に対し、保存入口の非待機受付制限を実装しています
  （2026-10-17検証）。保証範囲は
  [実行ログの制約](../../SECURITY.md#実行ログとdockerログ)を参照してください。
  rootlessの使い捨て環境で実proxy・Uvicorn・runner・PostgreSQLを使い、通常DBの16提出は
  全件保存、25秒のDBロック中の18切断提出では未完了保存最大4件・観測待ちキュー0件・
  満杯拒否3件、解除後の保存復帰を確認しました。DB遅延は管理側の故障注入であり、
  外部利用者がDB遅延自体を作れるとの確認ではありません。専用資源は回収済みです。
  継続回帰は`test_execution_log_admission.py`と`test_postgres_retention.py`で行います。
- SOJ-022の限定更新と3問追加を統合した`e52b19b`は、GitHubのFastAPI・React・Supply Chain CIが成功しました。
  [統合候補の検証結果](./dependency-remediation-history.md#2026-10-07の統合候補とgithub-ci)を参照してください。
  当該候補のsourceと全5製品では停止対象・例外・リスク受容0を確認しましたが、runtimeの非ブロック指摘は残ります。
  Windows mypyのOSポリシー拒否自体は未解決です。本番の状態は、mainの同一SHAのCI・署名・配備結果と照合します。
- インターネット公開には、外側proxyまたはWAFの
  実client単位の受付制御を別途確認する必要があります。
- runner異常終了後のsandboxは再起動時に回収します。
  Docker daemon単独の有効期限はないため、SOJ-002を部分解決として追跡します。
- read-only root、tmpfs容量・inode、CPU、memory、swap、PID、
  capability、network、IPC、timeout等の主要sandbox制限は実装され、
  現在のrootless開発環境で実効値を確認しています。
- backendからDocker socketを外し、認証付き内部runnerへ分離した設計は有効です。
  ただし、runnerと他serviceは同じrootless daemonとVMを共有しています。
- R3-023の非root image分離に加え、SOJ-011でDB管理処理を独立serviceへ分離しました。
  通常roleの最小権限とbackend起動時の読み取り検証を実装済みです（`4eec07b`でcommit済み、本番移行は未実施）。
- 本番の外側proxy、kernel、LSM、filesystem quota、監視、backup等は
  repositoryだけでは確認できません。

</details>

## 移動した記録へのリンク

<details>
<summary>以前の見出しから記録を開く</summary>

### 2026-10-11のGo標準library更新

[移動先の記録](./dependency-remediation-history.md#2026-10-11のgo標準library更新)を参照してください。

### 2026-10-07の統合候補とGitHub CI

[移動先の記録](./dependency-remediation-history.md#2026-10-07の統合候補とgithub-ci)を参照してください。

### 2026-10-07の統合前候補の検証結果

[移動先の記録](./dependency-remediation-history.md#2026-10-07の統合前候補の検証結果)を参照してください。

### 2026-09-30: frontend libexpatの是正

[移動先の記録](./dependency-remediation-history.md#2026-09-30-frontend-libexpatの是正)を参照してください。

### 2026-09-20の再スキャン記録

[移動先の記録](./dependency-remediation-history.md#2026-09-20の再スキャン記録)を参照してください。

### 更新と互換性

[移動先の記録](./dependency-remediation-history.md#更新と互換性)を参照してください。

### 派生DBの是正

[移動先の記録](./dependency-remediation-history.md#派生dbの是正)を参照してください。

### 同一DBでのscan比較

[移動先の記録](./dependency-remediation-history.md#同一dbでのscan比較)を参照してください。

### Python判定と内蔵Expatの検査

[移動先の記録](./dependency-remediation-history.md#python判定と内蔵expatの検査)を参照してください。

### 回帰検査

[移動先の記録](./dependency-remediation-history.md#回帰検査)を参照してください。

### 残存項目

[移動先の記録](./dependency-remediation-history.md#残存項目)を参照してください。

### 独自sandboxの是正

[移動先の記録](./dependency-remediation-history.md#独自sandboxの是正)を参照してください。

### SOJ-011: DB runtime roleの分離

[移動先の記録](./resolved-issues.md#soj-011-db-runtime-roleの分離)を参照してください。

### SOJ-020: DBのhost port廃止と接続設定の必須化

[移動先の記録](./resolved-issues.md#soj-020-dbのhost-port廃止と接続設定の必須化)を参照してください。

</details>
