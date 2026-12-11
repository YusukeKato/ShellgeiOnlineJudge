# シェル芸オンラインジャッジ用sandbox

公式 **Ubuntu 24.04** をベースに、コマンド実行用のツール・データ・設定を追加します。
ベースイメージのdigestとパッケージ一覧は[Dockerfile](./Dockerfile)を参照してください。

## 収録するもの

| 用途 | 追加・設定内容 |
| --- | --- |
| シェル・基本操作 | Bash、GNU coreutils、tar |
| テキスト・ファイル処理 | GNU awk、grep、sed、find、xargs |
| 計算・整形 | bc、rs |
| 画像生成 | ImageMagick 6、[textimg](https://github.com/jiro4989/textimg) |
| 日本語対応 | ja_JP.UTF-8ロケール、Noto CJKフォント |
| 公開データ | [ShellGeiData](https://github.com/ryuichiueda/ShellGeiData)全体を`/ShellGeiData`へ配置（`.git`を除く） |

ShellGeiDataはビルドごとにdefault branchの最新commitを確認・取得し、
commit IDを`/usr/local/share/soj/shellgeidata-revision`へ記録します。

textimgは専用のGoビルドstageで静的ビルドし、実行ファイルとライセンスを収録します。
依存バージョンは[textimg/go.mod](./textimg/go.mod)・[go.sum](./textimg/go.sum)で固定します。

### ImageMagickの更新とUbuntuパッケージへの復帰

Ubuntu 24.04の通常アーカイブに対象のセキュリティ修正が揃うまでは、
[ImageMagick 6の公式リリース](https://github.com/ImageMagick/ImageMagick6/releases)からQ16版をビルドします。
更新時は公式リリースのソースtarballを取得し、
`gh attestation verify <tarball> --repo ImageMagick/ImageMagick6`で出所を確認します。
[Dockerfile](./Dockerfile)の取得先・SHA-256と
[SBOMの上流版・識別子](./imagemagick.cdx.json)を一緒に更新してください。
CIは実際のコマンドの版と量子深度を検査し、sandboxのSBOMに上流版が含まれることを確認します。

通常アーカイブに修正が公開されたら、Ubuntuのセキュリティ告知とNobleの配布版を照合します。
バックポートも対象です。通常パッケージに戻すPRで一時的なビルドstageと上流版のSBOM宣言を外し、
パッケージ版の検査に切り替えてください。[画像を含む全問題回帰](../../backend/tests/integration/README.md)、
安全制限、実イメージのスキャンを通してから配備します。

## イメージ内の設定

- Ubuntuパッケージの更新を適用し、推奨パッケージを省いてインストール。
- 通常ファイルのsetuid/setgid属性を除去。
- ImageMagickの外部処理・画像形式・資源使用量を[policy.xml](./policy.xml)で制限。
- 作業ディレクトリを`/work`、`SHELL`を`/bin/bash`に設定。

ビルドにはBuildKit対応のDockerを使用します。Ubuntuパッケージの更新を再取得する場合は
`--no-cache`を指定します。ビルド・検証・更新手順は[本番運用](../../docs/PRODUCTION.md#sandbox専用image)、
runnerが適用するネットワーク隔離・資源制限は[SECURITY.md](../../SECURITY.md#sandboxコンテナの設定)を参照してください。
