# Docker統合テスト

この文書は、Docker統合テストの実行条件、コマンド、検証範囲の正本です。

通常のbackendテストでは、`docker` markerが付いたテストを除外します。
Docker統合テストは実際のsandboxコンテナを生成・削除するため、
隔離されたrootless Docker環境でのみ実行してください。
本番ホストや共有CI runnerでは実行しないでください。

## 実行対象を選ぶ

Python依存の導入とDockerを使わない基本検査は[開発手順](../../../docs/DEVELOPMENT.md)を参照してください。
以下の検査には、同じrootless daemon上のbuild済みimageと、検査ごとの明示flagが必要です。
`docker` markerだけの指定では、追加flagが必要な検査も収集されますがskipされます。

| 検査 | pytestの選択 | 有効化する環境変数 | 事前に用意するimage | flag不足時 |
| --- | --- | --- | --- | --- |
| [基本Dockerテスト](#共通準備と基本dockerテスト) | `-m docker` | `SOJ_RUN_DOCKER_TESTS=1` | sandbox、派生DB、互換性検査用の旧PostgreSQL、nginx | Docker全体をskip。追加flagなしでは下記のruntime・Compose・全問題回帰もskip |
| [全問題のsandbox回帰](#全問題のsandbox回帰) | `-m full_regression` | 上記と`SOJ_RUN_FULL_REGRESSION=1` | sandbox | 全問題回帰をskip。Compose経路は別flagも必要 |
| [本番runtime image](#本番runtime-imageの検証) | `test_runtime_images.py`。監視CLI検査は`test_sandbox_health_docker.py` | 上記のDocker flagと`SOJ_RUN_RUNTIME_IMAGE_TESTS=1` | sandbox、派生DB、backend、runner、frontend | runtime image・監視CLI検査をskip |
| [Compose・browser・配備script](#composeとブラウザのe2e) | `-m compose_e2e` | 上記のDocker flagと`SOJ_RUN_COMPOSE_E2E=1` | sandboxと、backend・runner・frontend・browser・派生DBの5つのtest image | Compose・配備script検査をskip。全問題提出は追加flagが必要 |
| Compose経路の全問題提出 | `-m compose_e2e` | Docker・Composeのflagに加え`SOJ_RUN_FULL_REGRESSION=1` | Compose・browserと同じ | 全問題提出だけをskip |

image参照用の環境変数とbuildコマンドは各節にあります。test本体は不足imageを自動build・pullしません。
flagの指定漏れやskipを成功の代わりに扱わず、pytestのsummaryで実行・skip範囲を確認してください。
image不足は通常失敗になりますが、PostgreSQL retention testはDB image不足でskipし、
nginx単体testはOpenSSLがない場合にskipします。

## 共通準備と基本Dockerテスト

次のイメージを、rootless daemonへ事前にbuild・取得してください。
sandboxの指定・更新方針は[本番運用](../../../docs/PRODUCTION.md#sandbox専用image)を参照してください。

```sh
export DOCKER_HOST="unix://${XDG_RUNTIME_DIR}/docker.sock"
docker build --file deploy/sandbox/Dockerfile --tag soj-sandbox:local .
export SANDBOX_IMAGE_ID="$(docker image inspect soj-sandbox:local --format '{{.Id}}')"
PYTHONPATH=backend poetry run python -c \
  'import subprocess; from tests.postgres_support import upstream_postgres_image; subprocess.run(["docker", "pull", upstream_postgres_image()], check=True)'
docker pull "$(sed -n 's/^FROM \(nginx:[^ ]*\).*$/\1/p' frontend/Dockerfile)"
docker build --file deploy/postgres/Dockerfile --tag soj-db:local .
```

DBの実行にはbuild済みの派生imageを使用します。`SOJ_DB_IMAGE`で上書きでき、省略時は
本番Composeのimage名を使用します。公式PostgreSQLのpullは既存volume互換性testの移行元用です。
移行元は`tests/postgres_support.py`で更新先とは独立した旧15.19へ固定します。
`test_postgres_image.py`は専用volumeで旧15.19→修正版の派生image→旧15.19の実version遷移と読み書き、
非rootのPID 1、正常停止とdata保持を確認します。本番volumeには接続しません。

リポジトリのルートから、rootless socketを指定して実行します。

```sh
export DOCKER_HOST="unix://${XDG_RUNTIME_DIR}/docker.sock"
SOJ_RUN_DOCKER_TESTS=1 poetry run pytest -m docker
```

### 基本Dockerテストの検証範囲

`test_database_roles.py`は専用の一時PostgreSQLで旧行・所有者を維持したrole分離、保存・retention、
DDL・migration表更新・採番変更・role昇格の拒否、権限の後付け検知とrollback/re-upgradeを検証します。

テストでは下記を確認します。

- 接続先daemonがrootlessであること
- sandbox・frontend・DBの対象libraryと、両Python runtimeの修正版・tracestateの正常・不正headerの互換性
  （固定値はDockerfile・lock、実収録下限は各image testを参照）
- cgroup v2によるCPU・メモリ・PID制限が実際に反映されていること
- 独自Ubuntu imageの必要コマンド、sudo・Go等の不在、setuid/setgidの除去、loopbackのみのnetwork、
  ImageMagickの未収録、textimg単体での日本語・ANSI色のJPEG/GIF出力、
  glibc各packageの実修正下限と日本語locale、ShellGeiDataの追加directoryとrevision記録（`test_sandbox_tools.py`）
- 基本的なDocker隔離設定
- sandbox imageの`VOLUME`宣言がなく、実containerに予期しないmountがないこと
- 動的sandboxのlogging driverが`none`であること
- sandboxの待機PID 1のstdin、stdout、stderrが`/dev/null`であること
- 同じownerの旧sandboxをrunner起動時に回収すること
- root filesystemがread-onlyであること
- 通常ファイルの書き込み先が、容量・inode制限付きの
  `/work`、`/tmp`、`/media`、`/dev`に限定されていること
- 多数の小ファイルと複数の大きなファイルがtmpfs上限を超えられないこと
- working directory、HOME、一時ファイル、入力ファイル、画像問題が動作すること
- 使用済みcontainerの書き込み状態が次のrequestへ残らないこと
- 一時PostgreSQL上でlegacy DBからのforward migration、構造化列のrollback、
  migration失敗時のtransactional DDL rollbackが機能すること
- `ExecutionLogRepo`による期間・件数上限、NUL保存時の正規化、
  lock timeoutとrollback後の再保存が機能すること
- `test_postgres_retention.py`では専用DBのlock中に非同期保存を満杯にし、
  awaitのcancel後も追加保存を拒否し、lock解除後に同じworkerで保存が復帰すること
  （受付上限の正本は[実行ログの制約](../../../SECURITY.md#実行ログとdockerログ)）。
  開始前cancel・後始末の例外・shutdown競合・v3/legacy応答は
  `backend/tests/test_execution_log_admission.py`の非Docker testで検査する
- 無出力コマンドのタイムアウト
- Docker execのstdout・stderr分離、非0終了code、所要時間の取得
- コンテナ削除
- 実行中コンテナからの上限付き画像取得
- 既知のアニメーションGIFの全10frame・delay保持、固定回収path・symlink・FIFO・byte上限・timeout・出力上限・次の提出への非残存（`test_gif_display_docker.py`）
- workerの回復
- 実nginxで、sandboxを開始しないrequestが
  正常requestと共有の実行開始枠を消費しないこと
- 実nginxで、client指定のHostを内部upstream名へ置き換え、
  [HTTPの制約](../../../SECURITY.md#ネットワークとhttpの制約)で指定したforwarded headerを
  backendへ転送しないこと

## 全問題のsandbox回帰

現在登録されている全問題の回帰テストには、追加の明示指定が必要です。

```sh
SOJ_RUN_DOCKER_TESTS=1 SOJ_RUN_FULL_REGRESSION=1 \
  poetry run pytest -m full_regression
```

この回帰ではschema v3の全登録問題から`reference_solution`を読み、実sandboxで実行します。
runnerとjudgeには起動時検証済みの同じ不変problem repositoryを注入し、fixture、
期待出力、正解画像がrequestごとのfile再読込なしで利用される経路を検証します。
legacy `yaml_data/`とのsemantic一致と意図した改訂の範囲は、
[問題データ仕様](../../../problems/README.md)に従いnon-Docker testで別途検証します。

### 個別の参照解・別解・誤答

以下の個別testは基本Dockerテストでも実行します。`SOJ_RUN_FULL_REGRESSION`は不要です。
全登録問題の参照解答をまとめて確認する上記の回帰と、個別の誤答・境界条件の検査を区別してください。

`test_regex_solutions.py`は正規表現1〜10番の参照解答・別解と、部分一致・過剰な抽出・反復や境界の取り違えによる誤答を検査します。
`test_reservation_problem.py`は未受付者を求める問題の参照解答と3つの別解を実行し、
集合差の逆転・重複の残存・部分一致による除外・初出判定前の予約抽出を不正解として区別します。
`test_remaining_problem_solutions.py`は通常21〜51・練習問題の改訂に関係する別解と誤答を検証します。
画像5問ではテスト用JPEGをsandboxで出力し、想定画像の受理と、異なる画素・寸法の拒否を検査します。
`test_error_context_solutions.py`は通常61の参照解答・行番号集合を使う別解と、
前後行の欠落・区間区切りの混入・ERRORの境界誤認・同内容の別行の欠落・重なった行の二重出力を実sandboxで区別します。
`test_ordering_solutions.py`は通常62・63の参照解答・数値キーや先行作業数を使う別解と、
辞書順・数値比較方法・逆順・表記の変更・作業の欠落・関係の逆転による誤答を実sandboxで区別します。
`test_byte_display_solutions.py`はod練習の参照解答・10進バイト経由の別解と、
重複の省略・入力の空白やLFの削除・文字単位の変換・大文字16進数・アドレス混入の誤答を実sandboxで区別します。
`test_base64_solutions.py`はBase64練習の参照解答・標準入力経由・折り返し除去の別解と、
行ごとの復号・空行削除・連続スペースの圧縮・未復号の誤答を実sandboxで区別します。
`test_unique_visitors_solutions.py`は通常68の参照解答・配列別解と、アクセス回数の集計・失敗の混入・
訪問者全体や時刻付き全行の重複除去・隣接する組だけの除去・同率逆順の誤答を実sandboxで区別します。
`test_sha256_solutions.py`はSHA-256練習の参照解・標準入力経由の別解と、末尾LF・全改行・内部スペースの削除、
ファイル名付き出力・大文字16進数・MD5への取り違えの6誤答を、実sandboxで区別します。

`test_sales_leaders_solutions.py`は通常69の参照解・2回読みの別解と、売上の辞書順比較・同率首位の欠落・
グループ整列の省略・全体最大値だけの抽出・商品名の逆順を実sandboxで区別します。
`test_service_changes_solutions.py`は通常71のcomm参照解・配列別解と、片方向のみの抽出・
多重集合としての比較・ラベル順の整列・追加と削除の逆転・部分一致による名前の欠落を実sandboxで区別します。
`test_paste_solutions.py`はpaste練習の参照解・awk別解と、直列結合の省略・空行削除や圧縮・
余分な末尾カンマ・タブ区切り・整列と重複除去の6誤答を実sandboxで区別します。
`test_fold_solutions.py`はfold練習の参照解・awk別解と、幅の誤り・元の行の連結・
切り捨て・整列の6誤答、短い行・幅ちょうど・1文字超過・空行の境界条件を検査します。
`test_pending_tasks_solutions.py`は通常74の参照解・awk別解、接頭辞・元の行番号・整列・空白・番号書式の6誤答と、
該当なし・1件・10件・空の作業名を確認します。
`test_problem_printf_solutions.py`はprintf練習の参照解・echo別解、未復元・書式との混同・
タブ破壊・二重解釈の5誤答、6境界条件とecho別解のoption解釈の限界を実sandboxで確認します。
Supply Chain CIは既存の13ファイル・34項目に加え、`test_problem_*_solutions.py`に一致する新しい個別解法testを自動収集します。
一致するfileがない場合は既存の検査をそのまま実行します。全Docker統合テストとは別です。
全問題回帰では、画像以外の回答例の正解と、画像問題の掲載回答例が `convert` 未収録で画像を出力できないことを確認します。
`test_new_standard_solutions.py`は通常53〜60の参照解答と別解、および初出優先、差の逆転、
境界の部分一致、空欄を失う分割、大小文字の未統一、結合キーの重複除去、
タブの固定幅置換・元のスペースの変更、終了時刻を含む区間、指定された集計時刻の欠落の誤答を実sandboxで区別します。

`test_revised_standard_solutions.py`は改訂した通常問題3・5〜20の参照解答・別解と、
累積の欠落、丸め違い、改行の全削除、探索範囲の不足、記録や空白の破壊、置換漏れに加え、
行列の向き、逐次置換、集合の取りこぼし、数値順・安定性、1の素数扱い、
不等号の境界、最短周期との混同、素因数集計の重複除去等の誤答を区別します。

## CA信頼ストアの回帰

本番runtimeのscan前とbrowser image作成後には、
[CA信頼ストア検査](../../../docs/CI.md#ca信頼ストアの検査)も行います。
networkを使わず実imageのOS・Python・Node CAを公開証明書fixtureと照合し、
漏えいCAの拒否だけでなく正常TLSの許可も確認します。
このCLIはpytestのmarkerとは別の明示commandで、通常の非Docker unit testでは起動しません。

## 本番runtime imageの検証

Debianのbackend・runnerは実収録zlib packageのvendor修正下限に加え、
通信なしで通常のnative gzip書き込み・CRC結合を検査します。
CI用browserの別Python baseも起動時に実package下限を確認します。
upstreamのversion文字列だけではDebian backportを区別できません。
固定versionと限定更新の範囲は[是正記録](../../../docs/security/dependency-remediation-history.md#2026-11-09のdebian-zlib更新)を参照してください。


`test_runtime_images.py`は追加の明示flagと、本番5種類のbuild済みimageを必要とします。
[共通準備](#共通準備と基本dockerテスト)でsandbox・派生DBを用意し、rootless環境を確認したうえで、
リポジトリrootからbackend・runner・frontendをbuildします。

```sh
export DOCKER_HOST="unix://${XDG_RUNTIME_DIR}/docker.sock"
docker build --file backend/Dockerfile --target backend --tag soj-backend:runtime-test .
docker build --file backend/Dockerfile --target runner --tag soj-runner:runtime-test .
docker build --file frontend/Dockerfile --build-arg VITE_SOJ_URL= --tag soj-frontend:runtime-test .
SOJ_RUN_DOCKER_TESTS=1 SOJ_RUN_RUNTIME_IMAGE_TESTS=1 \
  SOJ_BACKEND_RUNTIME_IMAGE=soj-backend:runtime-test \
  SOJ_RUNNER_RUNTIME_IMAGE=soj-runner:runtime-test \
  SOJ_COMPOSE_FRONTEND_IMAGE=soj-frontend:runtime-test \
  poetry run pytest backend/tests/integration/test_runtime_images.py \
    backend/tests/integration/test_sandbox_health_docker.py
```

backend・runner・frontend・DB・sandboxの本番5種類について、OCI versionラベルが製品versionの正本と一致することを確認します。
backend・runnerでは、両最終イメージのlibc6・libc-binがDebianの修正revision以降であることを確認します。
frontendでは、実際のnginx binaryとExpat・XSLT・X11/XPM・Brotli・zlib packageが公開修正版以降であること、不要なcurl/wcurl・libcurl packageと共有libraryが存在しないことも確認します。
DBではXSLT・Kerberosを含む実package下限と、専用volumeの旧image→更新image→旧imageの読み書きを検査します。
nginx単体testのbaseは`frontend/Dockerfile`から読み取り、本番baseの更新に追従します。
ホスト監視CLIのtestは、別ownerを除外し、runner停止・削除後のsandbox残存を読み取りだけで検出することを確認します。

実imageのPython・Expat修正版、非rootでの共有・専用package全moduleのimport、
開発tool・逆側package・runner側Pillowの不在、問題data読込、socket補助groupの
必要性を確認します。一時的なbackend・runner・PostgreSQLを内部networkへ配置し、
Composeと同じ実行制限でtext/image判定とDB保存まで検証します。test ownerだけの
sandbox・container・networkを終了時に回収し、本番volumeや公開portは使用しません。
frontend/nginxとbrowserを含む検証は、次のCompose E2Eで行います。

## ComposeとブラウザのE2E

`test_compose_e2e.py`は実際の`docker-compose.yml`を読み込み、rootless確認wrapperで
frontend/nginx、backend、runner、PostgreSQLを起動します。DB起動後に同じbackend imageの
一時`migrate` serviceでschemaと専用app roleを準備し、通常用credentialだけをbackendへ渡します。上記と同じ隔離環境でのみ
実行してください。Docker Compose v2以降、`openssl`、DB・browserを含むbuild済みの5つのtest imageが必要です。
ホストのbrowserやNode.jsは使用しません。browser imageはdigest固定の公式Nodeを使い、
同じmajorの修正版でPlaywrightのprivate binaryをvenv転送前に置換します。
CLIと実行時driverが同じbinaryを使うこと・修正下限・OS CA利用を
[CA検査](../../../ci/check_ca_trust.py)と通常の画面E2Eで確認します。

`test_production_deploy.py`は下記のCompose E2Eと同じimage・有効化変数を使い、
専用DBで自動配備scriptのDB保持、migration、HTTPS実行・保存確認、失敗時の受付停止を検査します。
DB volumeと更新前のデータを保持し、PostgreSQLでdumpを読み取れることも確認します。
Git取得とarchive loadは既存のlocal imageで代替し、SSH・systemd・GitHub署名検証は実行しません。

初回HTTPSの起動待ちはCompose E2Eと共通の補助処理を使います。
配備testは60秒、Compose E2Eは90秒の期限で、GETの通信失敗・HTTP非200を待ち直します。
各requestのsocket timeoutは最大5秒か残り時間の短い方に制限し、証明書検証エラーは即座に失敗します。
期限切れ時は直近のHTTP statusまたは例外の型と、専用serviceの状態・health・終了code・OOM状態を出力します。
response本文、環境変数、credential、serviceの生ログは診断へ含めません。
提出・配備処理そのものの失敗を、この起動待ちで再試行することはありません。
待機・証明書エラー・期限切れ診断の回帰は[非Docker test](../test_compose_readiness.py)で検査します。

リポジトリrootで、現在のコードから検証対象をbuildします。

```sh
export DOCKER_HOST="unix://${XDG_RUNTIME_DIR}/docker.sock"
docker info --format '{{json .SecurityOptions}}'  # name=rootlessを確認する
docker build --file backend/Dockerfile --target backend --tag soj-backend:compose-test .
docker build --file backend/Dockerfile --target runner --tag soj-runner:compose-test .
docker build --file frontend/Dockerfile --build-arg VITE_SOJ_URL= --tag soj-frontend:compose-test .
docker build --file backend/tests/integration/browser/Dockerfile --tag soj-browser:compose-test .
docker build --file deploy/postgres/Dockerfile --tag soj-db:compose-test .

export SOJ_DB_IMAGE=soj-db:compose-test
export SOJ_COMPOSE_BACKEND_IMAGE=soj-backend:compose-test
export SOJ_COMPOSE_RUNNER_IMAGE=soj-runner:compose-test
export SOJ_COMPOSE_FRONTEND_IMAGE=soj-frontend:compose-test
export SOJ_COMPOSE_BROWSER_IMAGE=soj-browser:compose-test
SOJ_RUN_DOCKER_TESTS=1 SOJ_RUN_COMPOSE_E2E=1 \
  poetry run pytest -m compose_e2e
```

`SOJ_COMPOSE_BROWSER_IMAGE`はbrowser test（`test_browser_submissions_and_display`）だけが使います。
未指定でも他のCompose testは実行でき、browser testは失敗します。
`VITE_SOJ_URL`の空文字は同一originを使用するためのtest build設定です。
frontendはloopbackの動的portだけへ公開し、DBのhost portは公開しません。
testはimageをpull/buildせず、指定されたimage IDを使います。通常のDocker統合testでは
`SOJ_RUN_COMPOSE_E2E`未指定によりskipされます。Compose経路の全問題回帰も実行する場合は、
上記のimage環境変数を維持して、追加flagを指定します。

```sh
SOJ_RUN_DOCKER_TESTS=1 SOJ_RUN_COMPOSE_E2E=1 SOJ_RUN_FULL_REGRESSION=1 \
  poetry run pytest -m compose_e2e
```

検証内容:

- DBのhost port割当がなく、内部networkの管理service・backendから接続できること
- TLS nginxの静的配信・CSP・問題一覧と、public v3 APIの正解、不正解、timeout、出力上限、画像判定
- 応答header、保存IDと最小権限の通常roleによるPostgreSQLの実保存行の一致
- 内部network経由のrunner認証失敗・problem revision不一致と、実行前の拒否
- test DB停止中の判定保持と`persistence: unavailable`、DB復帰後の再保存と停止前の行の保持
- test runner停止中の503、SIGKILL後の明示再起動による旧sandbox回収、再提出の成功
- runner PID 1のSIGTERM終了後に、Composeのrestart policyで自動再起動して受付が復帰すること
- Chromiumから実UIを操作し、正解・不正解・timeout・出力上限・画像の表示とDB保存を確認
- 追加flag有効時は、全manifest問題の参照解答をnginxから提出し、判定・DB保存まで確認

Docker経由のkillは手動停止として扱われるため、強制終了後の回収と自動再起動は
別の経路として検証します。runner停止中に独立reaperがsandboxを回収する保証は追加しません。
その制約は[SOJ-002](../../../docs/security/README.md#soj-002-runner-crash後の独立した期限強制)へ残します。

testは`soj-e2e-<UUID>`のproject、container名、owner label、DB volume、networkを使用します。
呼出元の`.env`やDB接続情報は継承せず、専用の秘密鍵・共有secret・DB passwordを生成します。
rootless namespace内のsocket GIDを実測し、runnerだけへsocketと補助groupを渡します。
本番のreadonly、capability、tmpfs、logging、service間network制約は維持します。
browser containerはfrontend側networkだけに接続し、socketやDB credentialを持ちません。

正常終了・assert失敗・通常の中断では、service停止と`down --volumes`を試みた後に
当該ownerのsandboxを回収し、専用Compose資源とsandboxの残存がないことを検査します。
回収に成功したら一時credential・証明書fileも削除します。
停止・回収の1段階が失敗しても、残るcleanupを試みます。pytest自身のSIGKILLやhost停止では
finallyを実行できないため、残ったproject名を確認し、そのprojectの生成済み`compose.yml`と
`test.env`を指定してrootless wrapperの`down --volumes`を実行してください。
その後、`com.shellgei-online-judge.owner=<同じproject名>` labelが一致するsandboxだけを確認・削除します。
他projectを巻き込むpruneは使用しません。

ブラウザ専用Dockerfileは、lock済みの任意`e2e` groupと、それに対応するChromiumを導入します。
本番targetや通常の`poetry install`にはこのgroupを含めません。
browser scriptも実際のPlaywright型情報で検査する場合は`poetry install --with e2e`を実行します。
browser本体のホストへのinstallは不要です。構築方法の参考は
[PlaywrightのDocker文書](https://playwright.dev/python/docs/docker)です。

### 問題追加時の画面検査

共通ブラウザ検査は、正解・不正解・timeout・出力上限・画像/GIF・言語切替・カテゴリ選択を毎回確認します。
browser上のGIFアニメーションとJPEGでの採点・GIF表示の両立、共通UIと選択した問題の実提出・DB保存も照合します。
ブラウザのversion表示が製品versionの正本と一致することも確認します。
日英の表示切替・言語設定保存・入力と結果の維持、320〜1,440pxの7画面幅での問題選択・案内画面・
コード枠の横スクロールを検査します。Chromiumのviewport検査であり、実機のiOS/Android・
ソフトウェアキーボードは別途確認してください。

ブラウザ検査の画面画像はpytest一時ディレクトリの`soj-ui/`へ保存します。test専用の提出だけを含みます。
CIでは共通機能・正規表現・各問題の画像を、browser jobごとの`browser-ui-review-<job番号>` artifactへ14日間保存します。
保存pathは[Supply Chain CI](../../../.github/workflows/supply_chain.yaml)を正本とします。

問題ごとの詳細表示は共通関数で検査し、独立した期待値は各問題のdata検査で確認します。
新問ごとに表示関数、固定提出件数、画像保存stepを追加しません。

- `SOJ_BROWSER_PROBLEM_IDS='["STANDARD-00000065"]'`のようにJSON配列を指定すると、指定問題と
  空白・空行・日本語の代表例Base64、通常カテゴリの代表例68を検査します。正規表現代表例1も共通検査に含みます。
- 未指定または`all`は全問題です。週次・手動CI・共通code変更・判定不能な差分ではこのmodeを使います。
- 全件modeでは`SOJ_BROWSER_SHARD=k/n`（既定`0/1`）で、ID順にn個へ分けたk番目の問題だけを開きます。
  CIはn=3の3 jobで並列に検査し、各問題をちょうど1回検査します。共通機能の検査は各jobで実施します。
  指定問題だけのmodeは分割しません。分割と件数照合は`soj_tools.problem_review.browser_plan`を正本とします。
- CIは問題dataと個別test・文書だけの変更なら追加・変更したIDを自動選択します。
  文書はMarkdown（`*.md`）で、frontendが取り込み得る`frontend/src/`・`frontend/public/`配下を除きます。
  文書だけの変更では代表例だけを検査します。
  不明IDを手動指定した場合は失敗させ、指定漏れを成功として扱いません。
- 共通関数`check_problem`で詳細を確認する各対象は1回だけ実提出し、結果を保持して日英320/1440pxの表示を確認します。
  text問題では入力・想定出力・実提出結果を`text_content()`の完全一致で照合し、Base64練習を含む空行、日本語、連続スペース、末尾LFを保持します。
  画像問題では正解画像と結果画像の表示を確認します。カテゴリから問題を選んだ際のURL更新も確認し、
  提出前後×日英×320/1,440pxの8枚を`problem-<ID>-<phase>-<width>-<language>.png`として共通artifactへ保存します。
- 正規表現の共通検査`check_regex_problems`は別経路です。代表1問、全件modeでは全REGEX問題を直接URLで開き、
  `to_have_text`で入力・実提出結果を照合します。提出前の日英×320/1,440pxの4枚を
  `regex-<number>-<width>-<language>.png`として同じartifactへ保存します。`<number>`は全REGEX問題での通し番号です。
  全件modeのREGEXは`check_problem`の対象から外し、共通機能の画像も同じartifactへ保存します。
- 提出件数は選択対象から独立に算出し、すべてのIDの一意性とtest DB保存を検査します。
  全件modeにも対応するためbrowserの待機上限は900秒です。
- 全問題回帰の対象はこの選択値で減らしません。新問の参照解・別解・誤答の実sandbox検査も別途実行します。

ローカルで新問だけの画面を調べる例（上記のCompose imageとimage参照の環境変数を準備した後）：

```sh
SOJ_RUN_DOCKER_TESTS=1 SOJ_RUN_COMPOSE_E2E=1 \
  SOJ_BROWSER_PROBLEM_IDS='["STANDARD-00000065"]' poetry run pytest \
    backend/tests/integration/test_compose_e2e.py::test_browser_submissions_and_display
```

## 対象外の耐性試験

下記のテストは含めません。

- fork bomb
- ホストディスク枯渇
- Docker daemon停止
- 大量コンテナ生成など、極端な負荷条件を扱う耐性試験

これらはホスト側watchdogを備え、スナップショットから復元できる使い捨てVMでのみ実行してください。

APT更新時は実runtimeのpackage下限と一時設定の不在を検査します。OpenTelemetryのtraceparent検査は512/513文字の短い境界入力を使います。
初回取得の保護とCAの扱いは[CI文書](../../../docs/CI.md#ca信頼ストアの検査)を参照してください。
