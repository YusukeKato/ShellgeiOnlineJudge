# セキュリティモデルと制約

外部入力はすべて信頼せず、提出はネットワークを切った使い捨ての sandbox でだけ実行します。
**rootless Docker でもカーネルとホストは共有します。** runner の侵害やホスト障害の影響は残ります。

[未解決課題](docs/security/README.md) · [開発環境](docs/DEVELOPMENT.md) · [本番運用](docs/PRODUCTION.md)

## 目次

| 確認すること | 該当箇所 |
| --- | --- |
| 提出を隔離する仕組み | [経路](#実行経路) · [コンテナ設定](#sandboxコンテナの設定) · [実行枠と時間](#実行時間と同時実行数) · [回収](#コンテナの終了処理) |
| データの扱い | [出力と画像](#stdoutstderr画像) · [入力の分離](#リクエストごとのデータ分離) · [ログと保持期限](#実行ログとdockerログ) |
| 権限 | [rootless](#rootless-dockerの強制) · [ブラウザ](#frontendのbrowser境界) · [サービスと DB](#backendrunnerの実行権限) · [Docker ソケット](#runnerとdocker-socketの権限) |
| 公開時の対策 | [通信と HTTP](#ネットワークとhttpの制約) · [依存とイメージ](#依存関係とイメージの制約) · [追加対策](#必要な追加対策) |

## 実行経路

```text
frontend（nginx）
    -> backend（FastAPI）
        -> PostgreSQL
        -> 認証付きrunner API（内部network）
            -> rootless Docker socket
                -> sandboxコンテナ
```

Docker ソケットを持つのは内部 runner だけです。backend と sandbox には渡しません。
sandbox は常に `network_mode=none` で実行し、外部・Compose 内・ホストへの通信を許可しません。

[内部 API](backend/README.md#内部runner-protocol) は共有シークレットで認証します。実行内容はコマンドと問題 ID のみです。
プロトコル版・[問題データの SHA-256](problems/README.md#problem-data-revision)・リクエスト ID を照合します。
イメージ、マウント、権限、デバイスなどの Docker オプションは受け付けません。

## sandboxコンテナの設定

runner は起動時に 3 コンテナを用意します。待機中・実行中・削除失敗分の合計も最大 3 個です。
削除時は匿名ボリュームも破棄し、失敗分の枠は補充しません。

- sandbox imageを必須の`SANDBOX_IMAGE_ID`で指定し、SHA-256のimmutable ID/referenceだけを許可
  （build・更新手順は[本番運用](./docs/PRODUCTION.md#sandbox専用image)を参照）
- image metadataに`VOLUME`宣言がないことを作成前に検証
- 作成後のDocker inspectでbind、volume、allowlist外mountがないことを検証
- rootless Docker daemon上で実行
- `network_mode=none`
- `ipc_mode=none`
- メモリ512 MiB
- memory swap合計512 MiB
- CPU 0.5 core
- PID上限50
- 全Linux capabilityをdrop
- `no-new-privileges`
- root filesystemをread-onlyでmount
- `/work`を64 MiB、inode上限4,096のtmpfsとしてmount
- `/tmp`を32 MiB、inode上限4,096のtmpfsとしてmount
- `/media`を100 MiB、inode上限1,024のtmpfsとしてmount
- `/dev`を64 MiB、inode上限1,024のtmpfsとしてmount
- `/work`と`/tmp`は生成したscriptや一時実行ファイルとの互換性のため実行可能
- `/media`と`/dev`は`noexec`
- すべてのtmpfsは`nosuid,nodev`
- file size ulimitを50 MBに設定
- 1processあたりのfile descriptor上限を256に設定
- core dumpを無効化
- 管理用label `com.shellgei-online-judge.sandbox=true`

sandbox内のコマンドはコンテナ内rootとして動きます。
独自Ubuntu imageは収録対象を明示したコマンドを追加し、sudo等を収録せず、
通常fileのsetuid/setgid属性を除去します。提出用イメージにはImageMagickを収録しません。
収録内容・画像policy・互換性の正本は[sandbox文書](./deploy/sandbox/README.md)です。
コマンドの省略や画像policyを、任意コード実行に対するDockerの隔離の代替とはしません。

通常のcommandと問題入力は`/work`に配置します。
working directoryも`/work`です。
`HOME`は`/tmp/home`、`TMPDIR`は`/tmp`です。

既存の画像問題が使用する相対パス`media/output.jpg`は、
`/work/media`から`/media`へのsymlinkで維持します。
問題用の既存データを相対パスで参照するcommandのため、
`/work/ShellGeiData`からread-only root上の`/ShellGeiData`へのsymlinkも提供します。

任意の通常ファイルを書き込める場所は、上記4つのtmpfsに限定します。
tmpfsの容量合計は1コンテナあたり260 MiBで、使用量は512 MiBのmemory cgroupにも計上されます。
容量またはinode上限へ達した書き込みは、コンテナ内で`ENOSPC`になります。

次の制御は設定していません。

- 独自のseccomp policy
- 独自のAppArmor policy
- 独自のSELinux policy

rootless Dockerはcontainer escape時の影響を軽減しますが、
escapeを防ぐ保証にはなりません。

## 実行時間と同時実行数

| 制限（runner プロセスごと） | 上限到達時の動作 |
| --- | --- |
| 実行時間は既定 10 秒 | 出力がなくても独立した watchdog がコンテナを停止 |
| 同時実行は最大 3 件 | キューに積まず busy を返す。タイムアウト後も実際のワーカー終了まで枠を保持 |
| 開始は平均 1 件/秒、瞬間最大 3 件 | ロック付きトークンバケットで制御し、枯渇時は DB・Docker 操作前に busy を返す |

複数プロセスやレプリカで枠を共有しないため、増設すると全体の上限も増えます。

## stdout、stderr、画像

stdoutとstderrはDocker execの分離streamとして読み、終了後に同じexec IDから
終了codeを取得します。runnerメモリに保持する両streamの合計量は、UTF-8の
最大byte数を考慮してAPIが返す最大文字数の4倍までです。UTF-8 decode後も
両stream合計1,000文字へ制限し、invalid UTF-8 byteは表示・判定対象から除外します。

上限超過時は次の処理を行います。

- コンテナを停止する
- byteまたは文字数上限以降の出力を保持しない
- 画像を保持しない

runner内部では正常完了、timeout、出力上限、Docker等の基盤errorをstatusで区別し、
stdout、stderr、終了code、timeout、切り詰め、所要時間を別fieldでbackendへ渡します。
既存public APIの表示時だけstdoutとstderrを結合し、timeoutや切り詰めのsuffixを付けます。

判定用画像はproblem schemaのartifact pathとbyte上限を使用し、最大750,000 bytesです。
画像問題では指定pathだけをread-only root filesystem上の`/usr/bin/head`で読み取ります。
text問題は判定用画像を回収しません。

これとは別に、全問題で表示用GIF候補を固定path `/media/output.gif`から回収します。
通常の出力先`media/output.gif`は`/work/media`の初期symlinkを通してこのpathへ書き込みます。
回収は書き換え可能な`/work/media`を辿らず、`/usr/bin/dd`の`nofollow,nonblock,count_bytes`
指定で最終pathのsymlinkを拒否し、FIFOでもwriterを待ちません。探索や任意pathの指定は行いません。
判定画像を優先し、2画像のBase64合計が従来の1,000,000文字以内となる残り枠だけをGIFに割り当てます。
encode前の合計も750,000 bytes以下です。paddingのため数bytes余る場合があります。

runnerは各読取上限+1 bytesのbufferへbinaryのまま読み込み、超過した画像を破棄します。
画像回収も実行watchdogの期限内で行い、timeout・出力超過・基盤error時は両画像を破棄します。
runner protocolへ変換するときだけBase64 encodeします。backendは判定画像のBase64、
schemaのpath・MIME、JPEG/GIF形式を検証し、寸法・frame数・RGBA画素を正解画像と比較します。
表示用GIFにも形式と全frameのdecode検証を適用します。1画像あたりの総画素数は
全frame合計4,000,000以下です。decoderにも同じ画素上限を設定し、後続frameでcanvasが
拡大するGIFを拒否します。GIFの元bytesを返し、delay・loopを維持します。

画像をwritable root layerへ退避せず、Docker archive APIも使用しません。
上限超過・読取失敗・不正GIFは表示なしとして扱い、採点結果を変えません。
公開画像の選択規則は[Public API](./docs/API.md)を参照してください。

## リクエストごとのデータ分離

runner はスクリプトと入力ファイルをリクエストごとにメモリ上の tar にまとめ、Base64 で Docker exec の一時環境変数に渡します。
sandbox 内では読み取り専用の `base64` と `tar` を使う固定コマンドで `/work` に展開します。入力をコマンドに連結せず、ホストの一時ファイルも共有しません。

- 問題 ID は [形式制限](problems/README.md#ディレクトリ) を提出・詳細取得・入力配置・判定データ読込で検証します。未登録なら sandbox 取得や DB 照会前に 404 を返します。
- [提出コマンド](docs/API.md#v3-submission-api) は CR を除き、改行・空白・記号・Unicode を許可します。長さ違反、NUL、不正な UTF-8、未知のフィールドは拒否します。

## コンテナの終了処理

`SandboxExecutor` は正常終了・時間切れ・出力超過・準備失敗のいずれでも停止と削除に進みます。
`ContainerManager` が作成・貸出・破棄・補充を担当します。

終了時は新規取得を止め、管理中のコンテナを強制停止し、実行スレッドの終了を待ってからコンテナを削除し、Docker クライアントを閉じます。
各コンテナには一意な名前と sandbox・環境（owner）・起動単位（instance）のラベルを付けます。

runner起動時は、同じowner labelを持つ既存sandboxをpool作成前に削除します。
一覧取得または削除に失敗した場合は、新しいpoolを作らずrunnerの起動に失敗します。
`SANDBOX_OWNER_ID`は、同じDocker daemonを使う環境ごとに異なる値を設定し、
1つのownerにつきrunnerは1 instanceだけ起動してください。

containerはcreateとstartを分け、create前に一意な名前を管理対象へ登録します。
create応答が失われた場合は名前からcontainerを再取得して削除します。
startまたはcgroup検証に失敗したcontainerも、poolへ追加せず削除します。
削除結果が確認できない名前またはcontainerは管理上限へ含め続けます。
初期poolが完成していない場合、containerの削除または補充が失敗した場合、
shutdown中はreadinessを503とします。実行中のcontainerも管理済みcapacityに
含むため、全slotが利用中であることだけで非readyにはしません。
一度検知したpool劣化は自動でreadyへ戻さず、runnerの再起動と起動時回収・
初期化の成功を必要とします。

### 回収に失敗する場合

ホストやカーネルの障害、Docker の停止・応答不能、kill・remove の失敗、runner の再起動失敗でコンテナが残る場合があります。

Composeのrunnerは`restart: always`で再起動し、起動時回収を実行します。
ただし、Docker daemon側だけで強制するsandboxの有効期限はありません。
runner再起動、残存sandbox数、起動時回収失敗をホスト側で監視してください。
読み取り専用のホスト監視CLIと終了codeの扱いは
[本番のsandbox監視手順](./docs/PRODUCTION.md#runnerとは独立したsandbox監視)を参照してください。

Docker clientのHTTP timeoutは15秒です。
これはdaemon障害時の長時間blockを軽減しますが、
すべてのDocker操作が必ず15秒以内に終了する保証ではありません。

実行スレッド数はワーカー数と実行枠で制限します。

thread上のDocker実行、内部runner通信、
実行ログ保存の完了は、event loopのexecutor完了通知だけに依存せず、
上限付きの短い間隔でthread futureの状態を確認します。
requestのcancelや外側timeout後も、実際のworker終了までは実行slotを解放しません。

## 実行ログとDockerログ

sandbox の Docker ログは `none`、PID 1 の標準入出力と標準エラーは `/dev/null` です。
提出の出力は Docker exec のストリームからだけ取得し、上限を適用します。

DB は次の **両方** を満たす実行ログだけを保持します。設定は正の整数に限り、不正値なら backend は起動しません。

| 基準 | 既定 | 設定 |
| --- | --- | --- |
| 作成からの期間 | 365 日以内 | `EXECUTION_LOG_RETENTION_DAYS` |
| 新しい順の件数 | 10,000 件以内 | `EXECUTION_LOG_MAX_ROWS` |

実行ログは、投稿IDの発行、障害調査、security incidentと不正利用の調査だけに
使用します。公開、利用者profiling、広告、分析、機械学習には使用しません。
保存するfieldは、problem ID、利用者command、上限付きstdout・stderr、判定、
実行状態、終了code、timeout・切り詰めflag、実行時間、作成日時に限定します。

次の情報は実行ログへ保存しません。

- request ID
- IP address
- `Forwarded`、`X-Forwarded-*`、`X-Real-IP`を含むHTTP header
- User-Agent、cookie、認証情報
- 生成画像などのbinary artifact
- sandboxやbackendの内部error詳細

同じ方針をrequest単位のservice logにも適用します。Compose内frontend nginxの
access logとrequest error log、backend・runner Uvicornのaccess logは無効です。
application logへclient address、request header、query、body、command、出力を
追加しないでください。生のIP addressだけでなく、hash化・仮名化したIP addressも
永続化しません。

提出requestには、backendがrequestごとに生成する128-bitのランダムIDを付与します。
clientから受け取った`X-Request-ID`は使用しません。このIDは単一request内で
backend、runner、DB保存eventを紐付けるためだけに使い、利用者やclientを
request間で識別する値にはしません。DBの実行ログには保存しません。

request単位のapplication eventはJSONとし、固定のevent・component・endpoint名、
request ID、HTTP・実行・提出・保存status、所要時間だけをallowlist型で
記録します。problem ID、command、stdout、stderr、例外文、secret、IP address、
HTTP headerをrequest単位eventのfieldに持てないschemaとしています。

commandや出力には利用者が自ら入力した機密情報が含まれる可能性があります。
運用者だけがDBへアクセスできるようにし、application logへcommandや出力を
複製しないでください。

古いログは、backend起動時と新しい実行ログの保存時に削除します。
新しいログの保存と件数による削除は、同じDB transaction内で処理します。

実行ログへ保存できないNUL文字は、保存時だけUnicode置換文字`U+FFFD`へ
置き換えます。利用者へ返す実行結果は変更しません。
実行ログの追加、retention、commit、rollback、closeはrequestのevent loop外の
worker threadで処理し、commitを含む処理に失敗した場合はrollbackしてsessionを閉じます。
未完了の保存はbackendプロセス当たり最大4件です。worker開始前の仕事も含めて
submit前に非待機で受付枠を確保し、満杯なら仕事や待機taskを追加せず保存不能にします。
requestの切断・cancelでは受け付けた保存をcancelせず、rollback・closeを含む実処理が
終了するまで枠を保持します。終了時は新規受付を閉じてからworkerの終了を待ちます。
executorへの投入自体が例外になった場合は、キュー投入後のthread生成失敗もあり得るため、
そのプロセスの保存受付を閉じます。既存処理の終了・回収後、backendの再起動が必要です。
満杯時の実行ログは保存せず、自動再試行もしません。worker・replicaを増やすと
合計上限も増えます。この制限は保存の滞留件数を抑えるものであり、保存全体の
終了期限やshutdownの終了時間、サービス全体の資源使用量を保証しません。
保存に失敗しても実行・判定結果は返します。保存不能時のID・statusの表現は、
v3とlegacyで異なるため[Public API](./docs/API.md)を参照してください。

schemaは`soj_schema_migrations`でversion管理し、独立した管理処理がheadまでmigrationします。
backendはrequest受付前にrevisionを読み取り検証し、DDLを実行しません。
既存のversionなし実行ログ表は管理処理がlegacy baselineとして認識し、
構造化列を追加して旧outputとjudgeを保持します。未知revision、不連続revision、
部分的な構造化schemaはfail-closedで起動を中止します。

実行ログを含むbackupは、暗号化・アクセス制限した障害復旧とmigration rollback用途に
限定します。primary DBの実行ログ保持期間を超えて残さず、期限に達したbackupと不要になった
migration前backupを削除してください。backupから復元した場合も、backend起動時のretentionを
適用してから公開requestを受け付けます。

PostgreSQLの接続待ち、connection pool待ち、statement、lockには、
`DATABASE_OPERATION_TIMEOUT_SECONDS`の上限を適用します。既定値は5秒で、
1以上の整数が必要です。この値は各処理の上限であり、保存処理全体に対する
単一のdeadlineではありません。

Composeで起動するDB、runner、backend、frontendのDockerログには、
すべて`local` logging driverを使用します。
各serviceのログは10 MiB、3ファイルまでにrotationします。

これらは、ExecutionLogとDocker container logの無期限な累積を防ぐ制御です。
PostgreSQL volume全体のfilesystem quotaにはなりません。
DB volumeは専用filesystemまたはquotaで制限し、容量を監視してください。

## rootless Dockerの強制

開発・本番とも [Compose ラッパー](deploy/rootless-compose.sh) で rootful 接続と TCP 接続を拒否します。
runner も `SecurityOptions` に `name=rootless` がない場合は起動しません。

同時にcgroup v2とsystemd cgroup driverを必須とし、作成した各sandbox内で
メモリ512 MiB、PID数50、CPU 0.5 coreの実値を検査します。
いずれかの制限が反映されていないsandboxは直ちに破棄し、
初期poolを満たせない場合はrunnerの起動に失敗します。

ビルド対象から `.env`、TLS 証明書と秘密鍵、Git 履歴、Python・Node.js のキャッシュと生成物を除外します。
frontend に渡す `VITE_*` は公開情報に限ります。

## frontendのbrowser境界

frontendはGoogle Analytics等の第三者JavaScriptや外部web fontを読み込みません。
nginxのContent Security Policyはscript、style、font、API通信を同一originだけに限定し、
実行結果のJPEG/GIF表示に必要な`data:`画像だけを追加で許可します。object埋め込みと
他siteからのframe埋め込みも拒否します。

このため、本番buildの`VITE_SOJ_URL`はfrontendと同一originにしてください。
異なるoriginを指定してもbrowserがAPI通信を拒否します。利用者が明示的に操作する
外部linkはこの制約の対象外です。

## backend・runnerの実行権限

backendとrunnerは別の本番imageを使用し、いずれもcontainer内のUID/GID
`10001:10001`で起動します。コード・依存・問題dataはroot所有とし、Composeは
両serviceへread-only root、`cap_drop: ALL`、`no-new-privileges`、容量制限付きの
`/tmp` tmpfsを適用します。build toolとtest・開発依存はruntime imageに含めません。
収録内容と依存境界は[backend文書](./backend/README.md#本番runtime-image)を参照してください。

runnerには、rootless namespace内で実測したDocker socketのGIDだけを補助groupとして
追加します。backendへは追加しません。GIDを未設定ならCompose設定検査で拒否し、
誤ったGIDでsocketへ接続できなければrunnerはpoolを初期化できず起動に失敗します。
socketの所有者やpermissionを変更して接続を許可する方式ではありません。
設定手順は[開発文書](./docs/DEVELOPMENT.md#runner用socket-groupの設定)を参照してください。

この非root化はbackend・runner processのOS権限に対する制限です。
sandbox内の実行userとrunnerのDocker API操作権限は変えていません。
DBの権限は次の境界で別途制限します。

### DBの管理用資格情報と通常実行role

ComposeのDBは内部`backend_db` networkだけに接続し、loopbackを含むhost portには
公開しません。管理は同networkの一時serviceまたはDBコンテナ内clientから行います。
backendのDB URLにはfallbackを設けず、明示設定を要求します。設定条件と管理手順は
[開発文書](./docs/DEVELOPMENT.md#dbへの管理アクセス)を参照してください。
これはhost port経由の到達経路を減らす対策であり、rootless daemonを操作できる
ユーザーやhost管理者からDBを隔離する保証ではありません。

常時稼働backendには通常用の`DATABASE_URL`だけを渡します。管理用の
`MIGRATION_DATABASE_URL`はmaintenance profileの一時的な`migrate` serviceだけに渡し、
DB networkに限定して実行後に削除します。通常のCompose upでは起動しません。

通常用roleは非superuser・NOINHERITとし、CREATEDB・CREATEROLE・REPLICATION・BYPASSRLS、
他roleへの所属と所有物を拒否します。管理対象DBで許可する権限は以下です。

| 対象 | 通常実行roleの権限 |
| --- | --- |
| DB / public schema | CONNECT / USAGE。CREATEとTEMPは不可 |
| execution_logs | SELECT・INSERT・DELETE。UPDATE・TRUNCATE・DDLは不可 |
| 採番sequence | USAGE。setvalによる採番変更は不可 |
| soj_schema_migrations | SELECTだけ |

表・列のgrant optionも拒否し、PostgreSQL接続のsearch_pathはpublicに固定します。
既存のDB・表の所有者は管理者のまま維持します。通常roleは保存・参照・retentionに必要な
権限を持つため、backend侵害時の実行ログ流出・削除まで防ぐものではありません。
任意に追加されたDB objectや管理者による事後の権限変更は別途運用管理が必要です。
設定と移行手順は[backend文書](./backend/README.md#実行ログとdb-migration)と
[本番更新](./docs/PRODUCTION.md#更新デプロイ)を参照してください。

rootless daemonやホストへの侵害から管理資格情報を保護する保証は追加していません。

## runnerとDocker socketの権限

rootless Docker socketは、外部HTTP requestを処理しないrunnerだけにmountします。
runnerのDocker SDKはCLI contextの自動選択を無効にし、`DOCKER_CONTEXT`や
CLI設定の`currentContext`で接続先を切り替えません。Composeでは`DOCKER_HOST`を
mount先のUnix socketへ固定し、Compose外でもlocal rootless Unix socketを明示します。
接続後のrootless・cgroup確認に失敗した場合はclientを閉じ、sandboxを作成しません。
backendとrunnerは専用の内部Docker networkで接続し、runnerのportはホスト、
frontend、DBへ公開しません。
backendのrunner HTTP clientはproxyを明示的に無効化し、
`HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY`等の環境変数を使用しません。

runner APIの共有secretは32文字以上の安全なランダム値を使用します。
runnerは実行requestのbodyを読む前に共有secretを定数時間比較し、
未認証requestのbodyは読み込みません。認証済みの内部実行requestも
8 KiB以下に制限します。その後、version付き入力schema、problem revision、
登録済みproblem ID、開始頻度、同時実行数を検査してからsandbox処理を
開始します。backendはrunner responseのversion、problem revision、schema、
byte上限を検証し、不一致、未知version、追加fieldをfail-closedで拒否します。
backendが生成したrequest IDも内部request/responseで一致を検証します。

`GET /internal/health`はprocessのliveness、`GET /internal/ready`はprotocol version、
problem revision、sandbox pool状態を含むreadinessです。Compose healthcheckは
readinessを使用し、backendはrunnerがreadyになるまで起動を待ちます。

runnerの実行権限が意図しない形で利用された場合、
rootless daemonの権限で次のリソースを操作できる状態になります。

- daemonが管理する全コンテナ
- Dockerイメージ
- Docker volumeとDBデータ
- Docker network
- daemonユーザーが読み書きできるホストファイル

同じdaemonで動作するDB、backend、frontendも同じ影響範囲に含まれます。
rootless socketはホストroot相当のrootful socketより権限が限定されます。
Web backendが意図しない動作をした場合でも、任意のDocker APIを直接操作できず、
version付き固定schemaのrunner APIを通じた制限付きsandbox実行だけが可能です。

Compose構成より影響範囲を小さくする場合は、runnerを専用Docker hostまたは
使い捨てVMへ配置します。

```text
Web API（Docker socketなし）
    -> 認証され、version付き固定schemaだけを受け付けるrunner API
        -> 専用Dockerホストまたは使い捨てVM
```

現在のrunner APIは、Web APIから次の値を受け付けません。

- イメージ名
- mount
- capability
- device
- privileged mode
- その他の任意のDocker option

汎用Docker socket proxyは独立したsandbox境界として扱いません。

## ネットワークとHTTPの制約

frontend nginxは、すべてのrequest bodyを16 KiB以下に制限します。
FastAPIへ転送する前にrequest body全体をbufferingします。

Compose内のfrontend nginxは、IP addressをkeyとするrate limitと
connection limitを適用しません。
rootless Dockerのport forwardingやホスト側reverse proxyを経由すると、
frontend nginxから見た送信元が中間componentへ集約されるためです。
ここでIP単位の共有枠を適用すると、不正JSONや未登録problemなどの
sandboxを起動しないrequestも、正常requestと同じ枠を消費します。

Docker開始頻度の正本はrunnerのtoken bucketです。
runnerは認証、JSON schema、problem ID、登録済みproblemを検証した後に、
平均1件/秒、burst 3の開始制限を適用します。
同時sandbox実行数は3件のままです。

接続とproxyには次のtimeoutを適用します。

- client request header受信: 10秒
- client request body受信: 10秒
- keep-alive: 15秒、1接続あたり100 requests
- clientへの送信間隔: 30秒
- backendへの接続: 5秒
- backendへのrequest送信間隔: 5秒
- backendからのresponse受信間隔: 30秒

FastAPIは、JSONをparseした後のshell commandとproblem IDを検証します。
nginxの16 KiB制限は、その前段でrequest bodyを拒否します。

frontend nginxは、受信した`Forwarded`、`X-Forwarded-For`、`X-Forwarded-Host`、
`X-Forwarded-Port`、`X-Forwarded-Proto`、`X-Real-IP`をbackendへ転送せず、
backend向けのHostもclient指定値ではなく内部upstream名へ置き換えます。
backendのUvicornはproxy headerを解釈せず、FastAPIはHostを
`backend`、`localhost`、`127.0.0.1`に限定します。
API pathの末尾slashが一致しないrequestはredirectせず404で拒否します。

問題一覧はbackend起動時にYAMLを1回だけ読み込み、
検証・JSON化した不変のsnapshotから応答します。
問題データがない場合、YAMLが不正な場合、または一覧に必要な
ID・タイトルが不正な場合はbackendを起動しません。
`/api/problems`にはETagと`Cache-Control: public, max-age=300`を付与します。

提出APIのrequestとresponseには利用者のcommand・出力が含まれます。
`/api/shellgei`と`/api/v3/submissions`の成功・処理済みerror・validation responseには、
`Cache-Control: no-store`と`X-Content-Type-Options: nosniff`を付与します。
v3の型付き提出結果には内部Docker error文字列とartifact取得pathを含めず、HTTP 200の
response全体を1,025,000 bytes以下に制限します。field、HTTP status、未処理例外・前段proxyの応答に
関する制約の正本は[Public API](./docs/API.md)を参照してください。

実際のclient単位のrequest頻度、burst、同時接続数は、
接続元を確認できるホスト側reverse proxy、load balancer、
またはWAFで制限します。
外側の受付制御は、インターネット公開時の必須構成です。

アプリケーションの実行slotだけでは、次の対象を十分に保護できません。

- frontend
- backend
- DB
- Docker daemon
- ホストOS

インターネット公開時は、外側の層で受付制御を行ってください。

- load balancer
- reverse proxy
- WAF
- firewall

proxy配下のクライアントIPを利用する場合は、
接続を許可するproxyと`X-Forwarded-For`の扱いを明示します。
client IPはrate・connection制限のための揮発性memory stateにだけ使用し、raw値、
hash、header、query、bodyをaccess log、error log、WAF event、分析基盤へ保存しません。
外側serviceで保存を無効化できない場合、そのserviceをこの構成の公開入口に使用しないでください。

## 依存関係とイメージの制約

sandbox、Python、Node.js、nginx、PostgreSQL・Goのbase imageは、可読なtagと
SHA-256 digestを併記して同一artifactへ固定します。sandbox managerはdigestのない
image referenceを拒否し、固定imageがlocalにない場合だけ同じdigestをpullします。
imageの更新方法は[本番運用の「image digestの更新」](./docs/PRODUCTION.md#image-digestの更新)を
正本とします。

DBは固定PostgreSQL baseからOpenSSL・gosuを是正してbuildする派生imageです。
Composeの`soj-db:local`はローカル生成物の名前であり、第三者registryからpullするtagではありません。
更新・既存volume互換性の扱いは[PostgreSQL派生image](./docs/PRODUCTION.md#postgresql派生image)を参照してください。

[CI](docs/CI.md) で秘密情報・依存・イメージを検査し、SBOM を生成します。
main の検査に成功した配備物に署名し、[自動配備](docs/AUTODEPLOY.md) では署名を照合して同じイメージを使います。自動で DB をバックアップしません。
CI 成功後も残存リスクがあります。[過去の例外](docs/security/README.md#soj-022の一時許容と撤去条件) は失効済みです。

SSM接続用のAWSロールはGitHub OIDCで取得し、専用SSH鍵で本番ユーザーへ認証します。
SSM経由のSSH内容はSession Managerのセッションログには記録されません。
専用SSH鍵は本番ユーザーの操作権限を持つため、production Environmentとmainのreview保護が
信頼境界です。第三者image自体の供給元署名検証は未導入です。

イメージや依存関係を更新する場合は、次のテストが必要です。

- rootless Docker統合テスト
- 全問題回帰テスト

## 必要な追加対策

- sandbox内の非rootユーザー化
- rootless環境で利用可能なseccomp・LSMによる追加制約
- 外側proxyで実際のclient単位に共有するrate・connection制限
- 複数frontend replica・複数hostで共有する受付制御
- runnerとは独立したsandbox期限強制の必要性評価
- 検出された依存/image脆弱性の評価・更新、第三者imageの供給元署名検証
- runnerを別hostまたは使い捨てVMへ配置する追加隔離
