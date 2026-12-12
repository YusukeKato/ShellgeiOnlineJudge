# main からの自動配備

**更新中は一時停止します。** DB の移行を含み、通常は既存ボリュームを維持します。
DB・ロール・設定の自動バックアップはありません。データ消失を許容できない場合は [手動のバックアップと復旧](PRODUCTION.md#バックアップと監視) を先に確認してください。

[初回構築](PRODUCTION.md) → [サーバの準備](#1-本番サーバを準備する) → [GitHub 設定](#2-githubに設定する) → [配備確認](#3-pushして確認する) ／ [失敗時の対応](#4-失敗した場合)

[CI](CI.md) を通過した 5 イメージを SSM 経由の SSH で転送し、`runtime.tar` の署名とハッシュを検証して rootless Docker に読み込みます。
rsync は前回成功分を基準に差分を転送します。転送量と再利用量は `--stats` の `Literal data` と `Matched data` で確認できます。

## 1. 本番サーバを準備する

手動配備後に公開 URL で実行と保存を確認してから設定します。
**独自の `docker-compose.override.yml` を使っている場合は開始しないでください。**
自動配備がこのファイルで各サービスのイメージ ID と runner の `SANDBOX_IMAGE_ID` を固定します。Compose は `.env` よりこちらを優先し、`.env` は変更しません。

1. Linux amd64 に Git、Python 3.9 以上、rsync、user systemd、[rootless Docker・Compose、cgroup v2、linger](PRODUCTION_HOST.md) を用意します。
   専用ユーザーで `command -v rsync` と `systemd-run --user --wait docker version` を確認します。更新処理は `DOCKER_HOST` のローカルソケット（既定 `/run/user/<UID>/docker.sock`）で rootless と cgroup v2 を確認します。
2. 自動配備対応版を取得し、作業ツリーに変更がなく main へ早送りできること、`.env`・TLS・DB 資格情報・`SERVER_URL` が有効なことを確認します。
3. 専用ユーザーで管理ディレクトリを作ります。パスは実環境に合わせます。

```sh
cd /home/soj/ShellgeiOnlineJudge && mkdir -m 700 .soj-deploy
```

4. 管理端末で Actions 専用 SSH 鍵を作り、本番ユーザーの `~/.ssh/authorized_keys` に `restrict` 付きで登録します。PTY と転送は禁止です。管理用鍵と共用せず、`ssm-user` を介さずに認証できることを確認します。
5. EC2 に `AmazonSSMManagedInstanceCore` 付きロールを割り当て、SSM Agent と SSH サーバを起動します。Session Manager の接続を確認します。SSM へ HTTPS で接続し、`AWS-StartSSHSession` を使うため SSH の受信許可は追加しません。
6. 本番コンソールでホスト鍵の指紋を照合します。`known_hosts` のホスト名はインスタンス ID（標準外ポートは `[i-...]:port`）です。未検証の `ssh-keyscan` は使いません。

## 2. GitHubに設定する

Settings → Environmentsに`production`を作り、Deployment branchesを`main`だけに制限します。
毎回の承認なしで更新する場合はrequired reviewersを設定しません。
mainとworkflow変更はbranch protection/rulesetとコードレビューで保護してください。

先にAWS IAMでGitHub OIDC provider（URL `https://token.actions.githubusercontent.com`、
audience `sts.amazonaws.com`）と、Actions専用ロールを作成します。
信頼ポリシーの`sub`は通常のsubject形式なら
`repo:YusukeKato/ShellgeiOnlineJudge:environment:production`へ完全一致で限定します。
immutable subjectへ移行済みの場合は実際のsubject形式に合わせます。
権限は対象EC2と`AWS-StartSSHSession` documentへの`ssm:StartSession`、
自身のsessionへの`ssmmessages:OpenDataChannel`に限定します。
[公式のSSH用ポリシー](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-getting-started-enable-ssh-connections.html)
を基に、account・region・instanceを実環境に限定してください。
AWSアクセスキーをGitHubへ登録する必要はありません。

**production Environment secrets:**

| 名前 | 設定値 |
| --- | --- |
| `DEPLOY_SSH_KEY` | Actions専用のSSH秘密鍵全文。非対話接続用の鍵 |
| `DEPLOY_KNOWN_HOSTS` | 照合済み本番SSH host鍵のknown_hosts行 |

**production Environment variables:**

| 名前 | 設定値 |
| --- | --- |
| `DEPLOY_AWS_ROLE_ARN` | GitHub OIDC用ロールのARN。EC2のIAMロールとは別 |
| `DEPLOY_AWS_REGION` | EC2のリージョン。例 `ap-northeast-1` |
| `DEPLOY_INSTANCE_ID` | 接続先EC2のinstance ID。`i-...` |
| `DEPLOY_PORT` | SSH port。省略時22 |
| `DEPLOY_USER` | rootless Dockerを所有する専用ユーザー |
| `DEPLOY_REPOSITORY` | 本番checkoutの絶対path。例 `/home/soj/ShellgeiOnlineJudge` |

pathには空白や`..`を含めず、symlinkを経由しない実pathを指定します。
DB URL、`.env`、TLS秘密鍵はGitHubへ登録・転送しません。
以前の`DEPLOY_BACKUP_ROOT`は使用しません。GitHubの変数は削除して構いません。
既存のバックアップdirectoryや保存済みfileを自動削除することはありません。

**Repository variables:**

- `PRODUCTION_DEPLOY_ENABLED`: 準備完了後に`true`。未設定なら自動更新しない。
- `VITE_X_URL`、`VITE_GITHUB_REPO_URL`、`VITE_GITHUB_AUTHOR_URL`、`VITE_BLOG_URL`、
  `VITE_MIXI2_URL`: 任意の公開リンク。省略時の値はSupply Chain CIのbuild stepを正本とする。

frontendは同一originのAPIへ接続する設定でCI buildします。
表示更新日（`VITE_UPDATE_DATE`）はCIでfrontendをbuildする際の日本時間の日付を
`YYYY-MM-DD`形式で自動設定します。GitHubへの変数登録は不要で、同名のRepository variableが
残っていても使用しません。配備待ちや再試行で日付をまたいだ場合も、検証済みimageのbuild日を表示します。
本番で再buildしないため、**本番`.env`の`VITE_*`変更は自動更新imageには反映されません**。
公開リンクを変える場合はRepository variablesを変更し、その後のmain pushでbuildします。
backendの`SERVER_URL`は本番`.env`に設定した公開HTTPS originを使用します。

## 3. pushして確認する

**完了の目印**　`Production deploy` が成功し、`.soj-deploy/current.json` のコミットとイメージ ID が対象に一致します。
公開 API で `printf smoke-ok` を実行し、ログを 1 件以上保存します。`wrong_answer` でも正常です。
[配備不要の文書変更](CI.md#文書だけの変更) や古い候補の取り下げとは区別してください。

<details>
<summary>Actions と本番ホストが行う処理</summary>

1. Python・React・Supply Chainの**同じcommitのmain push run**がすべて成功するまで待つ。
   本番更新を確認できた最新commitとの差分が文書だけなら、ここで配備を省略する
   （条件は[CI文書](./CI.md#文書だけの変更)）。
   [検査済みPRのイメージを再利用](./CI.md#prで検査したイメージの再利用)した場合も、mainの再スキャンと署名の成功を確認する。
2. 成功したSupply Chain runのarchiveとbuild recordを取得し、署名者・source SHA・main refを検証する。
3. OIDCでAWSの一時資格情報を取得し、SSM経由のSSHで転送し、本番のuser systemd serviceとして更新する。
4. rootless、clean checkout、既存DB volume、image ID・version・architectureを検証する。
   PostgreSQLのmajor versionまたはPGDATA変更は拒否する。
5. checkoutをfast-forwardし、frontend/backendを停止する。
6. DB imageを更新、接続待ち、migration、残りのserviceを起動する。
7. 公開HTTPS APIで`printf smoke-ok`の実行とDB保存を確認する。
8. 本番の`.soj-deploy/current.json`を読み戻し、対象commitへ更新されていれば
   `Record completed production update` stepを実行する。次回以降の文書だけの変更の判定基準になる。

</details>

CI失敗・署名不一致では本番へ接続しません。待機中や転送後にmainが進んでいた場合は古い候補を
取り下げます。実行中の更新を新しいpushでキャンセルせず、host側のlockでも同時更新を拒否します。
CI rerunで復旧した場合は、同じ最新mainに対する`Production deploy`のRe-run all jobsで再試行できます。
ただし停止後の障害は、先に下記の手動復旧が必要です。

SSH切断やActions timeoutだけでは、本番側の更新は止まりません。
本番側は最大40分、停止時の猶予は120秒です。Actions側から安易に再試行せず、
本番のunit・成功記録・障害記録を確認してください。

## 4. 失敗した場合

まずRepository variable `PRODUCTION_DEPLOY_ENABLED`を`false`にし、進行中のsystemd unitを確認します。
この変更だけでは既に始まった更新を停止しません。

```sh
systemctl --user list-units 'soj-deploy-*' --all
# 数字はActions run IDとrun attemptへ置き換える。
journalctl --user -u soj-deploy-123456789-1 --no-pager
cat .soj-deploy/FAILED
./deploy/rootless-compose.sh ps -a
```

| 失敗した時点 | 対処 |
| --- | --- |
| 停止前 | サービスは停止しません。イメージの読み込みと Git の早送りがどこまで済んだか確認します |
| 停止後 | frontend と backend の停止を試み、`FAILED` で後続の配備を止めます。ディスクや Docker の異常時は記録の有無に頼らず、実際の受付状態も確認します |

DB のスキーマや権限が途中まで変わるため、自動で旧版には戻しません。journal と `FAILED` を照合し、設定や移行処理を修正します。
**DB の再作成はデータを失います。** 自動配備はボリュームを削除・初期化しません。既存 DB で復旧できない場合のみ、停止中に対象を特定し、手動復旧を判断します。

復旧と公開経路のテストに成功し、実行中の unit がないことを確認してから `FAILED` を作業記録に移し、自動配備を有効に戻します。記録だけを消して再試行しないでください。

### 転送ファイルと容量

新旧イメージ・転送中のファイル・前回成功分が同時に収まる容量を確保します。
`.soj-deploy/basis/runtime.tar` は成功した直近 1 世代だけを保持します。安全に保存できなければ今回分を削除し、次回は全量転送します。毎回、署名済みの SHA-256 と照合します。
失敗分は `incoming-*` に残ります。旧イメージとともに復旧に必要な世代を確認し、保管期間を管理してください。

## 検証と保証範囲

ローカルでは`pytest backend/tests/test_deployment.py backend/tests/test_ci_policy.py`と
actionlintで配備条件・停止順序・失敗分岐・権限を検査します。
`backend/tests/integration/test_production_deploy.py`は[Compose E2Eの設定](../backend/tests/integration/README.md)で
実DBの保持・migration・TLS経由の実行/保存と、migration失敗時の受付停止を確認します。
Git取得とarchive loadは省略し、指定された検証用local imageを使います。
実際のGitHub attestation、OIDC・SSM・SSH経路、systemdは、導入時に検証用サーバで
確認してください。ローカルのprocess代替テストは実サーバでの受入検証を代替しません。

公式資料: [attestationの検証条件](https://cli.github.com/manual/gh_attestation_verify)、
[deployment environment](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)。
