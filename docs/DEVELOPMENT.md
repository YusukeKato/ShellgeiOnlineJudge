# 開発とテスト

## 目的別の入口

[前提環境](#前提環境) と [リポジトリの取得](#リポジトリの取得) を確認して、必要な手順だけを実行します。

| 目的 | 手順 |
| --- | --- |
| 手元で検査する | [Python](#python環境の準備) または [frontend](#frontendをホストで検査する場合)。Docker・DB・TLS は不要 |
| 全体を起動する | [rootless Docker](#rootless-dockerの設定) → [環境変数](#開発用の環境変数) → [TLS](#開発用tls証明書) → [Compose](#composeでの起動) |
| 変更を確認する | [変更の反映](#変更を反映する) → [検査の選択](#変更内容に応じた検査) → 必要なら [Docker 統合テスト](#docker統合テスト) |
| 起動できない | [よくある問題](#よくある問題) · [停止と再起動](#停止再起動) |

Compose・sandboxを実行する場合はrootless Dockerが必須です。通常ユーザーを`docker`グループへ追加せず、
提出コマンドをホストやbackendのshellで実行しないでください。
任意のシェルコマンドを扱うため、日常利用のデータや重要な資格情報を置かない専用の開発環境を推奨します。
rootless Docker自体も完全なsandboxではありません。[保証範囲と限界](../SECURITY.md)を確認してください。

<a id="1-前提環境"></a>

## 前提環境

以下は用途ごとの要件です。実行するコマンドの作業directoryは、特記がなければリポジトリのルートです。
Compose・rootlessの手順はLinuxのshellで実行します。

| 用途 | 必要な環境 |
| --- | --- |
| 共通 | Git |
| ホストでPythonを検査 | Python 3.12・3.13・3.14のいずれか、Poetry |
| ホストでfrontendを検査 | Node.js 22系（22.23.5以上）、Yarn 1.22.22 |
| Compose起動・Docker統合検査 | Linux（systemd・cgroup v2）、Docker Engine・Compose plugin・rootless Docker、OpenSSL |

Composeでbuildするだけなら、ホストへのPython開発環境・Poetry・Node.js・Yarnの導入は不要です。
production containerのPythonは3.12です。

<details>
<summary>Ubuntu でツールを準備する例</summary>

Ubuntu系で必要な基本ツールを導入する例です。検査だけなら利用しないツールの導入は不要です。

```sh
sudo apt-get update
sudo apt-get install -y ca-certificates git curl python3 python3-venv pipx openssl uidmap
pipx ensurepath
pipx install poetry
```

`pipx ensurepath`の後は、新しいshellを開いてください。ディストリビューション既定の`python3`が
対応versionとは限りません。`python3 --version`で確認し、対応版を用意してから
[Poetryで使用するPythonを選択](#python環境の準備)します。

Node.jsの導入は[公式ダウンロードページ](https://nodejs.org/en/download/)を参照してください。
Yarnの固定と確認は[frontendの検査](#frontendをホストで検査する場合)で行います。

Docker EngineとCompose pluginは[Docker公式のUbuntu向け手順](https://docs.docker.com/engine/install/ubuntu/)で導入してください。
rootless用スクリプトがない場合は、Docker公式リポジトリから次も導入します。

```sh
sudo apt-get install -y docker-ce-rootless-extras
```

</details>

## リポジトリの取得

```sh
git clone https://github.com/YusukeKato/ShellgeiOnlineJudge.git
cd ShellgeiOnlineJudge
```

既に取得済みなら、その作業treeを使います。既存の未コミット差分を保持し、無関係な変更を破棄しないでください。

<a id="6-テスト"></a>

## ホストでの検査

Docker・起動用.env・DB・TLSの準備は不要です。

<a id="3-リポジトリとpython依存関係"></a>

### Python環境の準備

依存取得前に[OS CAとPython同梱CAの更新](./PRODUCTION_HOST.md#外部tls接続のca更新)を済ませます。
OSの更新だけでは、既存venvやpipx内のpip・certifiは更新されません。
利用するPython環境のpipを初期更新する場合は、repository rootで
`python ci/bootstrap_pip.py`を実行できます。公式hashを確認したwheelだけをoffline installし、
不一致や取得失敗では停止します。その後に同じ環境のcertifiとPoetry側のCAも更新してください。
初期更新の詳細と推奨版は[Python公式案内](https://discuss.python.org/t/information-for-python-users-regarding-emudhra-emsign-ca-certificate-security-incident/109576)
を参照します。system Pythonへ強制installせず、自分のvenvまたは管理しているpipx環境を対象にします。

対応するPythonを明示して依存を導入します。次はPython 3.12の例です。
3.13・3.14を使う場合は実際の実行file名へ読み替えてください。

```sh
python3.12 --version
poetry env use python3.12
poetry install --with e2e
```

Pythonの実行環境を確認します。

```sh
poetry run python --version
poetry run pytest --version
```

依存は共有・backend・runner・開発のgroupに分けています。
全体のmypy検査がbrowser scriptも読むため、上記では任意の`e2e` groupを明示して導入します。
PlaywrightのPython packageだけを追加し、ブラウザ本体はホストへinstallしません。
このgroupは型検査用です。lockされたwheelの同梱Nodeをホストで実行せず、
実browser検査には修正版Nodeへ置換した専用imageを使用します（[統合検査](../backend/tests/integration/README.md#composeとブラウザのe2e)）。
本番imageの収録対象は[backend文書](../backend/README.md#本番runtime-image)を参照してください。

### Pythonの静的検査と単体テスト

Dockerを使用しない検査は、リポジトリのルートで実行します。

```sh
poetry run ruff check .
poetry run ruff format --check .
poetry run mypy .
poetry run pytest -m "not docker"
```

CI の検査範囲は [CI 手順](CI.md)、Ruff の対象は [pyproject.toml](../pyproject.toml) の `lint.select` に従います。
pytest は収集時にテスト用 SQLite を使い、実 PostgreSQL は専用の環境で検査します。

問題追加のみの場合のローカル検証とCIの分担は、[問題作成ガイド](./problem-authoring.md#作成・検証の進め方)を参照してください。
WSL検証のために作業treeの改行を一時変換する場合は、復元処理とDocker検査を並列実行しないでください。
LFの検証用checkoutを使うか、変換・検査・復元を直列化し、既存差分を保護します。

### frontendをホストで検査する場合

Node.js 22系（22.23.5以上）とYarn 1.22.22が利用できる環境で実行します。
Corepackが利用できる環境では、CIと同じ方法でYarnを固定できます。
Corepackが見つからない場合は、利用中のNode.js環境の導入方法を確認してから進め、version確認を省略しないでください。

```sh
cd frontend
node --version
corepack --version
corepack enable
corepack prepare yarn@1.22.22 --activate
yarn --version
yarn install --frozen-lockfile
yarn format:check
yarn lint
yarn typecheck
yarn test
yarn build
cd ..
```

Composeのfrontendイメージをビルドすることでも、本番用の`yarn build`を確認できます。

UIの起動・API接続の案内は[frontend文書](../frontend/README.md#開発とテスト)を参照してください。

<a id="2-rootless-dockerの設定"></a>

## rootless Dockerの設定

<details>
<summary>初回のみ　専用ホストに rootless Docker を導入する</summary>

rootless Dockerの詳細とディストリビューション別の前提条件は、
[Docker公式rootless mode手順](https://docs.docker.com/engine/security/rootless/)を参照してください。

まず、現在のユーザーにsubordinate UID/GIDが割り当てられていることを確認します。

```sh
command -v newuidmap
command -v newgidmap
grep "^$(whoami):" /etc/subuid
grep "^$(whoami):" /etc/subgid
```

rootful Docker daemonをこのホストで使用しない場合は、誤接続を防ぐため停止・無効化します。

```sh
sudo systemctl disable --now docker.service docker.socket
```

rootless daemonを通常ユーザーとしてセットアップします。`sudo`を付けないでください。

```sh
dockerd-rootless-setuptool.sh check
dockerd-rootless-setuptool.sh install
systemctl --user enable --now docker
sudo loginctl enable-linger "$(whoami)"
```

</details>

### 接続先の確認

通常ユーザーのシェルで実行します。`Security Options` に `rootless` がなければ停止します。

```sh
export DOCKER_HOST="unix://${XDG_RUNTIME_DIR}/docker.sock"
docker context use rootless
docker info
```

### cgroupによる制限の確認

sandboxのCPU、メモリ、PID数を制限するには、rootless Dockerからcgroup v2の各controllerを利用できる必要があります。

```sh
docker info --format 'CgroupDriver={{.CgroupDriver}} CgroupVersion={{.CgroupVersion}}'
cat "/sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers"
```

次の条件を確認してください。

- Dockerがcgroup v2を使用している
- cgroup driverがsystemdである
- controller一覧に`cpu`、`memory`、`pids`が含まれる

<details>
<summary>コントローラーが不足するときの設定</summary>

controllerが不足する場合は、
[Docker公式rootless modeのTips](https://docs.docker.com/engine/security/rootless/tips/#limiting-resources)に従い、
systemd側のdelegationを設定します。

```sh
sudo install -d -m 755 /etc/systemd/system/user@.service.d
sudoedit /etc/systemd/system/user@.service.d/delegate.conf
```

`delegate.conf`を次の内容にします。

```ini
[Service]
Delegate=cpu cpuset io memory pids
```

設定後はsystemdを再読み込みし、ログインし直してからrootless daemonとcontrollerを再確認します。

```sh
sudo systemctl daemon-reload
systemctl --user restart docker
```

</details>

runnerは起動時にcgroup v2とsystemd driverを確認し、
各sandboxへCPU、メモリ、PID数の上限が実際に反映されたことも検査します。
条件を満たさない場合はsandboxを破棄して起動に失敗するため、
起動エラーが発生した場合は上記のdaemon設定とcontroller delegationを確認してください。

<a id="4-開発用の環境変数"></a>

## 開発用の環境変数

設定名・例・既定値は[`.env.example`](../.env.example)を正本とします。
初回だけサンプルをコピーします。既存の`.env`は上書きせず必要な項目だけ編集します。`.env`はGit管理対象外であり、
Docker build contextからも除外されます。

```sh
(
  set -eu
  test ! -e .env
  test ! -L .env
  umask 077
  cp .env.example .env
)
id -u
printf '%s\n' "${XDG_RUNTIME_DIR}/docker.sock"
```

`.env`では、少なくとも次の値を開発環境に合わせます。
`1000`は実際のUIDへ置き換えてください。

```dotenv
POSTGRES_PASSWORD=管理専用のパスワード
MIGRATION_DATABASE_URL=postgresql://soj_user:管理専用のパスワード@db:5432/soj_db
DATABASE_URL=postgresql://soj_app:通常実行専用の別パスワード@db:5432/soj_db

DOCKER_SOCKET_PATH=/run/user/1000/docker.sock
SANDBOX_OWNER_ID=shellgei-online-judge-development
RUNNER_SHARED_SECRET=64文字のランダム16進数
SERVER_URL=https://localhost:8443
VITE_SOJ_URL=https://localhost:8443
```

### runner用socket groupの設定

`DOCKER_SOCKET_GID`には、rootless container内から見たsocketのGIDを設定します。
ホストでの`stat`のGIDとは一致しない場合があるため、Compose起動前に次の手順で確認します。
先にbuildするrunner imageは検査にも使用します。下記ではsocketの属性だけを読み、
runner serverやsandboxは起動しません。

```sh
export DOCKER_HOST="unix://${XDG_RUNTIME_DIR:?}/docker.sock"
case "$(docker info --format '{{json .SecurityOptions}}')" in
    *name=rootless*) ;;
    *) echo 'rootless Docker is required' >&2; exit 1 ;;
esac
docker build --file backend/Dockerfile --target runner --tag soj-runner:socket-check .
docker run --rm --network none --user 0:0 --read-only \
  --cap-drop ALL --security-opt no-new-privileges \
  --mount "type=bind,src=${DOCKER_HOST#unix://},dst=/run/docker.sock,readonly" \
  soj-runner:socket-check python -c 'import os; print(os.stat("/run/docker.sock").st_gid)'
```

出力された整数を`.env`の`DOCKER_SOCKET_GID`へ設定してください。
`DOCKER_SOCKET_PATH`も同じsocket pathに合わせます。上の`--user 0:0`は属性読取り用の
一時containerだけに適用し、実際のrunnerはimage既定の非root userで動かします。
daemon移設やUID/GID mappingを変更した場合は再確認します。値が空ならComposeは拒否します。

### 共通する環境変数の条件

開発・本番共通です。[本番固有の設定](PRODUCTION.md#本番用の設定) も確認してください。

| 設定 | 条件 |
| --- | --- |
| 管理用 DB | `MIGRATION_DATABASE_URL` は `POSTGRES_USER`・`POSTGRES_PASSWORD` と一致。管理 CLI は `postgresql` または `postgresql+psycopg2` でクエリ指定不可 |
| 通常用 DB | `DATABASE_URL` は同じホスト・ポート・DB で、ユーザーとパスワードは管理用と分離。未設定・空白は起動不可。両 URL の予約文字はパーセントエンコード |
| 通常ロール | 先頭は英小文字か `_`、以降は英小文字・数字・`_`。63 文字以内で `pg_` 始まりは禁止 |
| タイムアウト | `DATABASE_OPERATION_TIMEOUT_SECONDS` は 1 以上の整数 |
| 内部認証 | `openssl rand -hex 32` で作成した `RUNNER_SHARED_SECRET` を backend と runner で共有 |
| 実行環境 | [ビルドした ID](#composeでの起動) を `SANDBOX_IMAGE_ID` に設定。`SANDBOX_OWNER_ID` は同じ daemon 内で一意にし、`DOCKER_SOCKET_GID` はコンテナ内の実測値を使用 |
| TLS | 配置先を変えたら `TLS_CERTIFICATE_PATH` と `TLS_PRIVATE_KEY_PATH` を合わせる |

backend は起動時にスキーマと権限を検証し、自動移行は行いません。DB は内部ネットワーク専用で、ループバックにも公開しません。
[管理 CLI と権限](../backend/README.md#実行ログとdb-migration) · [保持期限](../SECURITY.md#実行ログとdockerログ) · [既存 DB の移行](PRODUCTION.md#更新デプロイ)

### DBへの管理アクセス

<details>
<summary>移行・SQL 調査・別の開発 DB を使う場合</summary>

ComposeのDB管理は、起動済みDBに対して一時的な管理serviceを実行します。
backend/frontendを停止してからmigrationとrole設定を行い、成功時だけ再開します。
初回起動を含む順序は後述の[Compose起動](#7-composeでの起動)を参照してください。

```sh
./deploy/rootless-compose.sh run --rm --no-deps migrate
```

SQLによる調査にはDBコンテナ内のclientを使用します。hostへのport公開は不要です。

```sh
./deploy/rootless-compose.sh exec db sh -c 'exec psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

Composeと別に用意した開発DBへホストのPythonから接続する場合は、そのDBへ到達できる
明示URLを環境変数へ設定します。`.env`はPythonから自動読込されません。
通常backendには通常用`DATABASE_URL`、管理CLIには両URLが必要です。

```sh
PYTHONPATH=backend poetry run python -m soj_backend.database_admin head
```

</details>

<a id="5-開発用tls証明書"></a>

## 開発用TLS証明書

自己署名証明書を、Git管理対象外の`deploy/tls`へ生成します。

```sh
install -d -m 700 deploy/tls
openssl req -x509 -newkey rsa:2048 -sha256 -nodes -days 30 \
  -keyout deploy/tls/privkey.pem \
  -out deploy/tls/fullchain.pem \
  -subj "/CN=localhost" \
  -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
chmod 600 deploy/tls/privkey.pem
```

ブラウザでは自己署名証明書の警告が出ます。ローカル開発以外には使用しないでください。

<a id="7-composeでの起動"></a>

## Composeでの起動

rootless daemonで独自sandboxをbuildし、immutable IDを指定して起動します。
各手順が成功したことを確認してから次へ進みます。収録内容は[sandbox文書](../deploy/sandbox/README.md)を参照してください。

### sandbox imageのbuildとID保存

```sh
(
  set -eu
  export DOCKER_HOST="unix://${XDG_RUNTIME_DIR}/docker.sock"
  docker build --file deploy/sandbox/Dockerfile --tag soj-sandbox:local .
  docker image inspect soj-sandbox:local --format '{{.Id}}'
)
```

表示された`sha256:...`を`.env`の`SANDBOX_IMAGE_ID`へ保存してください。exportだけでは新しいshellに残りません。
過去のexport値は`.env`より優先されるため、このshellの値を解除して保存した設定を使います。

```sh
unset SANDBOX_IMAGE_ID
```

### DBとサービスの起動

設定を確認し、DBの準備が完了してからmigrationと起動へ進みます。

```sh
(
  set -eu
  ./deploy/rootless-compose.sh config --quiet
  ./deploy/rootless-compose.sh --profile maintenance build
  ./deploy/rootless-compose.sh up -d db
  ./deploy/rootless-compose.sh exec db sh -c 'pg_isready -h 127.0.0.1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
  ./deploy/rootless-compose.sh run --rm --no-deps migrate
  ./deploy/rootless-compose.sh up -d
  ./deploy/rootless-compose.sh ps
)
```

DBがまだ準備中なら`pg_isready`で処理が止まります。`accepting connections`（終了0）になるまで
同じ確認コマンドで待ち、成功後にmigration以降を実行してください。

起動ログを確認します。

```sh
./deploy/rootless-compose.sh logs --tail=100 db runner backend frontend
./deploy/rootless-compose.sh logs -f runner backend
```

APIの疎通を確認します。

```sh
curl --fail --show-error --insecure https://localhost:8443/api
```

frontend nginxの設定を検査します。

```sh
./deploy/rootless-compose.sh exec frontend nginx -t
```

frontend nginxの現在のHTTP制約とDockerログの上限は、
[SECURITY.mdの「ネットワークとHTTPの制約」](../SECURITY.md#ネットワークとhttpの制約)と
[「実行ログとDockerログ」](../SECURITY.md#実行ログとdockerログ)を参照してください。

ブラウザでは`https://localhost:8443`を開きます。

## 変更を反映する

| 変更対象 | 起動済み環境への反映で必要なこと |
| --- | --- |
| イメージに含まれない文書 | 再起動不要。[配備を省略できる条件](CI.md#文書だけの変更) を確認 |
| `problems/README.md` | frontend に同梱されるため、配信内容を変えるには frontend を再ビルド・再作成 |
| frontendのコード・nginx・`VITE_*` | frontendを再buildし、コンテナを再作成。`VITE_*`はbuild時に埋め込まれる公開値 |
| backendのコード | backendとmigrateの両serviceを再build。DB更新がある場合は管理手順に従い、backendを再作成 |
| runnerのコード | runnerを再build・再作成し、readinessを確認 |
| `soj_shared`・問題YAML・画像・manifest・内部protocol | backendとrunnerへ同じ更新を反映。内部protocolの混在とproblem revision不一致を許容しない |
| sandboxのDockerfile・収録ツール・参照data | 検証したsandboxをbuildし、immutable IDを`.env`へ保存してrunnerを再作成 |
| 依存・Compose・環境変数 | 影響するimageを再buildし、設定を反映してコンテナを再作成。DB管理・隔離条件も再確認 |

ComposeはコードをimageへCOPYし、ソースをbind mountしていません。
Git更新・build・`restart`だけでは稼働コンテナが新しいimageへ置き換わりません。

初回起動済みでDBが稼働している開発環境では、次の共通手順でコード・設定を反映できます。
sandboxを変更した場合は先に[buildとID保存](#sandbox-imageのbuildとid保存)を済ませます。
各コマンドが成功したことを確認してから次へ進み、migration失敗時は起動へ進まないでください。

```sh
(
  set -eu
  ./deploy/rootless-compose.sh config --quiet
  ./deploy/rootless-compose.sh --profile maintenance build
  ./deploy/rootless-compose.sh stop frontend backend runner
  ./deploy/rootless-compose.sh run --rm --no-deps migrate
  ./deploy/rootless-compose.sh up -d
  ./deploy/rootless-compose.sh ps
)
```

既存DBのrole・schema変更の注意は[DB管理](../backend/README.md#実行ログとdb-migration)を参照してください。
この手順はDB volumeを削除しません。反映後は[起動時と同じ疎通確認](#composeでの起動)に加え、変更箇所の動作を確認します。

## 変更内容に応じた検査

| 変更対象 | ローカルで確認する範囲 |
| --- | --- |
| Python | [静的検査と非Dockerテスト](#pythonの静的検査と単体テスト)を一式実行 |
| frontend | [format・lint・typecheck・test・build](#frontendをホストで検査する場合)を一式実行 |
| 問題data | [作問ガイドの検証分担](./problem-authoring.md#作成・検証の進め方)に従い、独立期待値・参照解・別解・誤答・境界条件を確認 |
| Docker実行・sandbox・画像回収 | 基本検査に加え、[統合テストの選択表](../backend/tests/integration/README.md)から変更に対応する検査を選択 |
| DB管理・保存 | 関連非Dockerテストと、専用PostgreSQLを使うDocker統合検査 |
| Compose | rootless daemonを明示し、`./deploy/rootless-compose.sh config --quiet`。必要に応じCompose/browser E2E |
| 文書のみ | コードとの整合、相対リンク・見出し、コマンドの作業directory・前提・失敗時の停止条件を確認 |

実施した検査、skip・未実施の理由と未確認範囲を報告し、関連する文書とdiffをレビューに残します。
CI・公開前確認は[CI文書](./CI.md)・[リリース手順](./RELEASE.md)を参照してください。

### 保守コマンド

[Python 環境](#python環境の準備)を用意し、リポジトリ直下から `poetry run python tools/soj.py` に次の引数を付けます。

| 引数 | 用途 |
| --- | --- |
| `check` | Python と [frontend](#frontendをホストで検査する場合) の基本検査。Yarn が必要。最初の失敗で停止 |
| `check --changed` | 取得済みの origin/main との分岐点から未追跡分まで確認。画面だけなら frontend、問題データ・ケースだけなら Python。API・混在・不明は両方 |
| `problems check` | 問題・画像・manifest を照合し件数と revision を表示。生成は [問題の追加・改訂](../problems/README.md#問題の追加・改訂) を参照 |
| `problems find uniq` | ID・日英題名・回答例・設計記録を検索。正確な ID で検索すると該当記録も表示 |
| `dependencies check` | OS パッケージの明示固定を表示し、frontend と DB の Alpine 共通指定を照合。任意の `--alpine` で公式の x86_64 配布一覧にも照合 |
| `version` | 製品バージョンの正本を表示 |
| `status` / `status --pr 番号` | 認証済みの GitHub CLI で main・配備または指定 PR の最新 SHA と各 CI の run・試行・結論を一度確認 |

基本検査は Docker を起動しません。上表の統合検査と文書の確認を別途行います。
Alpine の配布一覧にない固定版や取得失敗は非ゼロです。Debian・Ubuntu は固定値の表示のみです。これは更新候補の確認用で、脆弱性判定やインストールは行いません。
CI 確認は未完了・失敗・配備記録なしで非ゼロです。表示された run で [省略条件](CI.md#文書だけの変更) を確認してください。
この照会だけではレビュー・個別ジョブ・公開サイトの確認は完了しません。

### Docker統合テスト

[選択表](../backend/tests/integration/README.md) で必要なイメージ・有効化フラグ・スキップ条件を確認します。
実コンテナを作成・削除するため専用の rootless 環境を使います。
fork bomb、ディスク枯渇、daemon 停止、大量コンテナ生成などの耐性試験は開発 PC や本番で禁止です。
ホスト側 watchdog と復元手段を備えた使い捨て VM に限定してください。

<a id="8-停止・再起動"></a>

## 停止・再起動

restartは同じimage・設定のサービスを再起動する操作です。変更の反映には[再buildと再作成](#変更を反映する)を行います。

```sh
./deploy/rootless-compose.sh restart backend
./deploy/rootless-compose.sh restart runner
./deploy/rootless-compose.sh stop
./deploy/rootless-compose.sh start
./deploy/rootless-compose.sh down
```

通常の停止では`down -v`を実行しないでください。
`-v`を付けるとPostgreSQLの名前付きvolumeも削除され、DBデータを失います。

<a id="9-よくある問題"></a>

## よくある問題

### rootful daemonへの接続エラー

<details>
<summary>原因と確認方法</summary>

`DOCKER_HOST`と`.env`の`DOCKER_SOCKET_PATH`を確認します。

```sh
printf '%s\n' "${DOCKER_HOST:-未設定}"
printf '%s\n' "${XDG_RUNTIME_DIR}/docker.sock"
docker info --format '{{json .SecurityOptions}}'
```

</details>

### runnerがsandboxイメージを見つけられない

<details>
<summary>原因と確認方法</summary>

rootfulとrootlessのイメージは共有されません。rootless socketを指定した同じshellでbuildし、設定したIDが存在することを確認してください。

```sh
docker build --file deploy/sandbox/Dockerfile --tag soj-sandbox:local .
export SANDBOX_IMAGE_ID="$(docker image inspect soj-sandbox:local --format '{{.Id}}')"
docker image inspect "$SANDBOX_IMAGE_ID"
```

表示IDを`.env`へ保存し、[変更の反映](#変更を反映する)の手順でrunnerを再作成してください。

</details>

### TLSファイルのmountに失敗する

<details>
<summary>原因と確認方法</summary>

`.env`のパスとファイル権限を確認します。

```sh
ls -l deploy/tls/fullchain.pem deploy/tls/privkey.pem
./deploy/rootless-compose.sh config --quiet
```

</details>

### Docker統合テストだけ失敗する

<details>
<summary>原因と確認方法</summary>

rootless判定とcgroup controllerを再確認してください。

Unix socket接続が制限される環境では、rootless Dockerがホストで動作していても
Docker統合テストを実行できないことがあります。
Permission denied等でsocketに接続できない場合は、実行環境のアクセス制限を確認し、未実施の統合検査として報告します。
rootful接続やsandbox制限の緩和で回避しないでください。

</details>
