# 更新履歴

[現行の手順](README.md) · [依存更新の検証記録](docs/security/dependency-remediation-history.md)

## バージョン別の変更

### 3.0.4

- 公開問題は 125 問から 175 問になりました。問題一覧と詳細の取得例を curl と Python の案内に追加しました。
- 提出環境から ImageMagick を外しました。画像問題の閲覧・提出と JPEG 判定は継続しますが、`convert` を使う回答例は実行できません。文字画像には `textimg` が使えます。
- 依存パッケージと本番イメージを更新しました。条件を満たす場合は PR で検査したイメージを main で再利用し、再スキャンと署名を行います。
- 開発・運用・作問の手順と過去の検証記録を整理しました。

### 3.0.3（2026-10-18）

通常問題と練習問題を9問追加し、公開問題は125問になりました。
練習問題のタイトルをコマンドと番号に統一し、APIのcurl・Python実行例を整備しました。
実行ログ保存の同時処理数を制限し、問題追加時の検証とCIの重複を削減しました。
Python・frontend依存と、Pillow・Expat・Goなどの修正済みソフトウェアを更新しました。
製品表記、package情報、本番5 imageのversionを3.0.3へ揃えました。
現在の残存リスクと対応状況は[セキュリティ課題](./docs/security/README.md)を参照してください。

### 3.0.2（2026-10-10）

通常問題61〜63とod・Base64の練習問題を追加し、公開問題は116問になりました。
Python runtime・対象OS library・依存ライブラリ・検証ツールを更新し、
SQLAlchemy更新後のDB URL互換性と、配備テストのHTTPS起動待ちを改善しました。
製品表記、package情報、本番5 imageのversionを3.0.2へ揃えました。
現在の残存リスクと対応状況は[セキュリティ課題](./docs/security/README.md)を参照してください。

### 3.0.1（2026-09-21）

依存ライブラリ・検証ツール・ベースイメージを更新し、自動デプロイを復旧しました。
当時のPython未修正脆弱性は期限付きで一時許容しました。現在の扱いは
[セキュリティ課題](./docs/security/README.md#soj-022の一時許容と撤去条件)を参照してください。
これらの対応を含む`aabdd58`の本番更新は依頼者が確認しました。
製品表記3.0.1も2026-10-10の本番配備・公開画面で確認済みです。

### 3.0.0（本番反映済み）

v3系の主な変更は[次の概要](#v3系の変更概要)、移行・公開手順は[リリース手順](./docs/RELEASE.md)を参照してください。

## v3系の変更概要

- public backendと認証付きprivate runnerを分離し、Docker操作をrunnerへ集約。
- 実行状態と判定を分離し、正解・不正解・実行失敗・判定エラーをAPIと画面で区別。
- 問題schema v3と問題revision検証、画像の画素比較、非0終了・stderrの判定規則を導入。
- 提出の二重送信・キャンセル・古い応答の表示を制御。
- 表示用GIFを採点用画像と分けて回収し、アニメーションを維持して表示。
- PC・スマートフォン向けの画面構成と日英の表示切替を整備。エラー説明は英語で表示。
- DB migrationを専用処理へ分離し、通常接続の最小権限と実行ログの保持制限を導入。
- rootless Dockerの隔離・資源制限、独自Ubuntu sandbox、供給網検査とCompose/browser E2Eを整備。

APIの移行契約は[API仕様](./docs/API.md)、問題データの移行は[問題データ文書](./problems/README.md)、
sandboxの収録コマンドは[sandbox README](./deploy/sandbox/README.md)を参照してください。

## 日付別の記録

<details>
<summary>2026 年 11 月</summary>

## 2026-11-24 frontendのnginx更新

frontendのnginxをTLS 1.3早期データに関する不具合の修正版へ更新しました。
[対象と検査](./docs/security/dependency-remediation-history.md#2026-11-24のnginx更新)

## 2026-11-22 練習問題「wc 4」を追加

タブを含む駅の案内から、表示に必要な横幅を求める問題を追加しました。

## 2026-11-22 backend・runnerのglibc更新

backend・runnerの共通ランタイムでglibcをDebianの修正版に更新しました。
[対象パッケージと検査](./docs/security/dependency-remediation-history.md#2026-11-22のdebian-glibc更新)

## 2026-11-21 問題2問とlibxml2の更新

練習問題「cat 5」と通常問題「印刷するページを順に並べる」を追加しました。
frontend・DBのlibxml2を[配備済みの修正版](./docs/security/dependency-remediation-history.md#2026-11-21のlibxml2更新)に固定し、実イメージの検査に追加しました。

## 2026-11-21 依存更新PR 9件の統合

提出結果のDB保存に使うSQLAlchemyを2.1.9へ更新しました。
開発・検査用のPlaywright、Ruff、PyYAML型定義、jsdom、ESLint関連3件、Prettierも更新しました。

## 2026-11-19 nginxとOpenSSLのセキュリティ更新

frontendのnginxと、frontend・DBのOpenSSLライブラリを更新しました。
[対象のイメージと修正内容](./docs/security/dependency-remediation-history.md#2026-11-19のnginxopenssl更新)

## 2026-11-18 FastAPIのセキュリティ更新

公開APIと内部runnerが使うFastAPIを0.163.2に更新しました。
対象となる処理とSOJでの利用状況は[是正記録](./docs/security/dependency-remediation-history.md#2026-11-18のfastapi更新)を参照してください。

## 2026-11-16 unexpand練習問題の追加

練習問題「unexpand 1」を追加しました。行頭のスペースを幅4のタブに変換し、本文の空白を保ったままタブを可視化します。

## 2026-11-15 ln練習問題の追加

練習問題「ln 1」を追加しました。ハードリンクを通した追記とリンク数を観察し、
file名と実体の違いを扱います。

## 2026-11-15 依存更新PRの統合

FastAPI・Pydantic/coreと、Ruff・Playwright・frontendのbuild/検査依存、rootless Docker setup Actionを更新しました。
jsdomのmajor更新と共通のTypeScript ESLint依存を含むため、統合したlockで単体・型・実ブラウザの互換性を検査します。
公開API・DB schema・問題データ・TLS/CAとsandbox制限は維持します。

## 2026-11-14 chmod練習問題の追加

練習問題「chmod 1」を追加しました。所有者・グループ・その他の権限を順に変更し、
追加・削除・置換の違いと、8進数での表示を扱います。

## 2026-11-14 PostgreSQL・Go・sandbox glibcの更新

PostgreSQLを同じmajorの修正版へ更新し、gosu・textimgのGo build版とUbuntu sandboxのglibcを更新します。
旧DBからの更新・復帰、実binary inventoryとpackage下限、日本語locale・画像と既存問題の検査を同期します。
API・DB schema・TLS/CA・sandbox制限を維持し、host packageやkernelの更新・再起動は含みません。

## 2026-11-12 問題追加とNode.js更新

練習問題「join 1」「factor 1」を追加しました。キーによる表の結合と、整数ごとの素因数分解を扱います。
独立期待値・参照解・別解・誤答・境界条件と、画像・manifest・設計記録を同期しました。
frontendのbuild/CI用NodeとPlaywright private Nodeを修正版へ更新し、実version・CA・通常動作を検査します。
公開API・DB schema・sandbox制限とTLS検証は維持します。

## 2026-11-11 XSLT・Kerberos・開発依存の限定更新

frontend・DBのlibxslt、DBのkrb5-libs、開発/build用Vite・minimatchを修正版へ限定更新しました。
実package下限、DB互換性、通常のglob・escape・build検査と関連文書を同期します。
API・DB schema・TLS/CA・sandbox制限は維持し、host packageは変更しません。

## 2026-11-09 Debian zlibの限定更新

backend・runnerとCI用browserに、Debianのzlib修正版を適用しました。
共通Python baseで更新し、実package下限・通常のgzip/CRC処理と既存API・DB・画面の検査を同期します。
TLS/CA・sandbox・scanの停止条件は維持し、host packageは変更しません。

## 2026-11-09 問題追加

練習問題「cmp 1」を追加しました。2つのfileをbyte単位で比較し、異なる位置を取得します。
UTF-8とLFを含む独立期待値・回答例・別解・誤答・境界条件と、追加fixtureの説明・画像・manifest・設計記録を同期しました。

## 2026-11-08 依存更新10件の統合

Pydantic・SQLAlchemy、型検査・stub、frontend開発toolのDependabot更新を統合しました。
入力validationとDB保存・migration・復旧、frontendのbuild・表示を検証し、
API・問題data・sandbox・TLS/CAの制約と既存の修正版overrideを維持します。

## 2026-11-08 frontend・DBのzlib更新

frontendとPostgreSQL imageのzlibを、追加のmemory安全性修正を含むAlpine版へ限定更新しました。
実imageのpackage下限検査と、既存DB・HTTP/TLSの検証手順を同期し、sandbox・CA・APIとDBの制約は維持します。

## 2026-11-08 問題追加

通常問題「各メモの最初の見出し」を追加しました。fileごとに最初の一致を取り出し、出所を付けて入力順に並べます。
独立期待値・回答例・別解・誤答・境界条件と、日英のfixture説明・画像・manifest・設計記録を同期しました。

## 2026-11-06 依存の修正更新

APTの初回取得を保護し、APT/libapt・OpenTelemetry API・開発検査用Undiciを修正版へ限定更新しました。
実package下限・traceparent境界・通常取得とredirectの検査を追加し、API・sandbox・TLS/CAの制限は維持します。

## 2026-11-06 問題追加

練習問題「stat 1」を追加しました。複数fileの属性からbyteサイズを取得し、文字数・行数との違いを扱います。
独立期待値・回答例・別解・誤答・境界条件と、公開fixtureの説明・画像・manifest・設計記録を同期しました。

## 2026-11-05 問題追加

練習問題「split 1」と「printf 2」を追加しました。
行を3fileへ巡回配分する機能と、文字列をBashの1引数として記述する形式への変換を扱います。
独立期待値・参照解・別解・誤答・境界条件と、画像・manifest・設計記録を同期しました。

## 2026-11-04 開発検査用依存の修正更新

frontendのminimatchを修正版へ限定overrideしました。
小さい入力の展開上限と通常の照合・探索の回帰検査を追加し、lint対象の欠落も確認します。
API・表示・問題dataとsandbox/TLS制限は維持します。

## 2026-11-03 問題追加

練習問題「tee 1」を追加しました。コメントを除いた内容を表示しながら保存し、保存結果の行数を確認します。
練習問題「sort 4」を追加しました。K・M・G付きサイズを解釈し、小さい順に並べ替える基礎を扱います。
独立期待値・参照解・別解・誤答・境界条件に加え、保存内容とrequest間のfile分離を検査します。
問題data・白JPEG・manifest・設計記録と個別検査を同期しました。

## 2026-11-03 frontend Expat更新

frontendに収録するExpatをAlpineの修正版へ限定更新しました。
実frontend imageのpackage下限検査を追加し、TLS・表示・API経路の既存検査と併せて確認します。
Python内蔵版・sandbox・hostの更新とは区別し、問題dataと既存の隔離・判定は維持します。

## 2026-11-01 問題追加

通常問題「同じ内容のファイルをまとめる」と練習問題「dirname 1」を追加しました。
file内容の同一性による分類と、pathから親directoryを取り出す基礎を扱います。
通常問題は末尾の次番71を使用し、改番前の同番号との違いと過去ログの扱いを文書へ反映しました。
独立期待値・参照解・自然な別解・誤答・境界条件と、設計記録・画像・manifestを同期しました。

## 2026-11-01 依存更新

Dependabotの9件を統合し、Python・frontendと検査用toolの依存を更新しました。
certifiの追加CA削除とPlaywright driverのCA対策を反映し、build・CIの固定版も同期しています。
API・判定・sandbox/TLS制限と問題dataは維持します。

</details>

<details>
<summary>2026 年 10 月</summary>

## 2026-10-30 問題追加

練習問題「csplit 1」と「fmt 1」を追加しました。
見出しを境界にする可変長のファイル分割と、段落内の途中改行・空白の整形を扱います。
独立期待値、参照解・自然な別解・誤答・境界条件と、設計記録・画像・manifestを同期しました。

## 2026-10-29 API利用案内

curl・Pythonの利用案内に、問題一覧と選択中の問題詳細を取得する例を日英で追加しました。
入力・想定出力・回答例のfieldを案内し、提出用と取得用のコードを個別にコピーできます。
案内と提出情報の折りたたみ欄の末尾に「閉じる」を追加し、閉じた後は見出しへフォーカスを戻します。

## 2026-10-28 問題追加

練習問題`rs 1`と通常問題「バイト数で本文を取り出す」を追加しました。
表の純粋な転置と、先頭行の長さを使うUTF-8 byte単位の本文抽出を扱います。
通常問題は整理後の次番70を使用し、旧提案番号の欠番を復活させません。
独立期待値・参照解・別解・誤答・境界条件と関連する設計記録・manifestを同期しました。

## 2026-10-28 通常問題のID整理

通常問題の欠番64〜67を埋め、1から69までの連番にしました。
公開済みの68・69は維持し、4問のID・YAML/画像名・参照・manifestを同期しました。
問題の内容・判定は変えません。旧IDのURL/APIと保存済みログへの影響は
[改番対応表](./problems/README.md#通常問題のid)を参照してください。

## 2026-10-28 保守

Python・内蔵Expat、sandboxのBrotli、DBのOpenSSL、frontend/DBのmusl-utilsと、
共有依存のOpenTelemetry APIを修正版へ限定更新しました。
CIの全Python setupで対応minor版の最新patchを取得し、古いcacheの優先利用を防ぎます。
API、DB schema・既存data、問題data、TLS/CA検証とsandboxの制限は維持します。
問題一覧・詳細取得にも呼出側のtimeout指定を反映し、成功時と中断時の既存動作を維持します。

## 2026-10-26 保守

FastAPIを0.159.1、SQLAlchemyを2.1.6へ更新しました。
公開JSON API・内部runner API・DB保存と保持処理の互換性を維持します。

## 2026-10-25 保守

GitHub Actions、FastAPI・SQLAlchemy・Ruff、Reactとfrontendの検査用依存を更新しました。
FastAPIのJSON nullに関する変更に対し、body全体と必須fieldのnullを422で拒否し、
実行処理へ渡さない既存契約の回帰検査を追加しました。
直前のBrotli・Zod・Undiciの修正、TLS検証、API・保存・sandboxの制限を維持します。

## 2026-10-19 保守

frontendのnginxとlibx11・libxpmを公開修正版へ更新しました。
本番imageの実version検査を追加し、nginx単体testも本番の固定baseへ追従させました。
対象と検証範囲は[依存是正記録](./docs/security/dependency-remediation-history.md)を参照してください。

## 2026-10-18 問題追加

先頭と末尾からの範囲指定を組み合わせる通常問題「レポート本文の取り出し」を追加しました。公開問題は125問です。

## 2026-10-18 保守

backendの画像検証に使用するPillowを13.0.0へ更新しました。
JPEG/GIFの判定・表示仕様を維持し、コメント付きGIFのアニメーションと原本保持を検査します。

## 2026-10-17 問題追加

各行の文字を逆順にする練習問題「rev 1」を追加しました。公開問題は124問です。

## 2026-10-17 保守

問題追加時のローカル検証とCIの分担を整理し、詳細画面検査を共通化しました。
作業branchの二重CIを解消し、配備の転送・更新時間の記録を追加しました。
FastAPI・Pydantic・SQLAlchemyと、Python・frontendの検証用依存を更新しました。

</details>

<details>
<summary>旧形式の記録 2026 年</summary>

## 2026
### 10
- 17: 通常問題74「未完了の作業リスト」を追加。公開問題は123問。
- 16: fold練習「8文字ずつに折り返す」を追加。公開問題は122問。練習問題の日英タイトルをコマンド名と番号に統一。
- 15: paste練習「空欄を保って1行にまとめる」を追加。公開問題は121問。
- 14: 通常問題71「サービス一覧の変更点」を追加。公開問題は120問。
- 13: SHA-256練習「ファイルのSHA-256」を追加。公開問題は119問。
- 12: 通常問題69「カテゴリ別の売上首位」を追加。公開問題は118問。
- 11: 通常問題68「ページ別の訪問者数」を追加。公開問題は117問。 CIの停止対象に対応し、gosu・textimgをGo 1.26.9で再build。
### 08
- 25:
    - セキュリティ対策とテストを強化
    - 本番環境をrootless Docker構成へ更新
    - 開発・本番運用ドキュメントを整備
- 16:
    - サーバメンテナンス
### 07
- 18:
    - サーバメンテナンス
### 06
- 11:
    - サーバメンテナンス
    - 謝辞を追加

### 05
- 10: 2.7.3
    - awkの練習問題7,8を追加
- 09:
    - サーバメンテナンス

### 04
- 14:
    - サーバメンテナンス
### 03
- 02: 2.7.2
    - 説明ページを分離
    - 問題STANDARD51を追加
- 01
    - 2.7.1
        - cssを修正してデザインを改善
    - 2.7.0
        - 問題表示を改善
        - 問題一覧をAPI経由で取得
    - 2.6.1
        - ドキュメントを更新
        - 更新履歴をmarkdown形式に変更
    - 2.6.0
        - ソースコード内のパラメータを.envへ移動
### 02
- 28
    - 2.5.1
        - 情報更新
    - 2.5.0
        - 問題データをYAMLで管理
        - 問題データをAPI経由で取得
    - 2.4.0
        - データベース追加
        - サーバメンテナンス
- 01: 2.3.3
    - フロントエンドとバックエンド
    - nginxをdockerコンテナ内で起動
    - コンテナをプールして応答の高速化
    - Ctrl+Enterで実行する機能追加

### 01
- 31
    - コンテナのリソース制限を設定
- 04
    - サーバ更新
    - Dockerイメージの更新

</details>

<details>
<summary>旧形式の記録 2025 年</summary>

## 2025
### 11
- 06
    - サーバ更新
    - Dockerイメージの更新

### 09
- 06
    - バックエンドをFastAPIで書き換えた

### 08
- 15
    - フロントエンドをReactで書き換え
    - そのほかも軽く修正
- 09
    - サーバ更新

### 07
- 27
    - サーバ更新
    - Dockerイメージの更新

### 06
- 21
    - サーバ更新
    - Dockerイメージの更新

### 05
- 18
    - サーバ更新
    - Dockerイメージの更新

### 04
- 05
    - サーバ更新
    - Dockerイメージの更新

### 03
- 08
    - サーバメンテナンス
    - 問題選択ボタンをアップデート

### 02
- 23
    - コマンド入力ボタンを追加
    - ボタンのサイズ調整
    - 通常問題50を追加
- 22
    - 問題選択ボタンを追加
    - 通常問題49を追加
- 16
    - サーバメンテナンス

### 01
- 04
    - GENERAL-48追加
- 02
    - サーバメンテナンス
    - 問題追加

</details>

<details>
<summary>旧形式の記録 2024 年</summary>

## 2024
### 12
- 27
    - 安定版1.1.0リリース
- 26
    - 全問題のテスト作成
    - answerフォルダ作成
- 22
    - サーバメンテナンス

### 11
- 29
    - GIF画像に対応
- 28
    - news追加
- 27
    - GENERALの回答例を追加
    - 正誤判定を修正
- 24
    - concatとcowsayを削除
- 23
    - ドキュメントのメンテナンス
- 22
    - ドキュメントのメンテナンス
- 21
    - リポジトリを一つにまとめる
    - ローカル環境でテスト可能に
- 04
    - テスト追加、HTTPS更新、問題数表示
- 02
    - 正誤判定の処理をサーバ側へ移動（完了）

### 10
- 28
    - 正誤判定の処理をサーバ側へ移動
- 22
    - 問題選択にバグがあったので修正
- 20
    - コマンドを入力するボタンを設置
- 16
    - Ctrl+Enterでシェル芸を実行できる機能追加
- 14
    - ジャッジ修正（正誤判定で必ず正解になる問題の解決）
- 01
    - メンテナンス、HTTPS更新

### 09
- 07
    - テキスト修正
- 06
    - 画像生成問題追加
- 04
    - メンテナンス一旦完了
    - システム全体を見直し
- 03
    - ブラウザ側のアプリを整理
- 01
    - JavaScript側でもボタンの連打防止

### 08
- 31
    - 全体を整理
    - 連続実行の予防
- 27
    - 問題集データを整理
- 26
    - 問題集データのリンクを追加
- 25
    - 日本語と英語を分ける
    - SSL証明書更新
    - 問題追加
- 11
    - 微修正
- 07
    - SSL証明書更新

### 07
- 18
    - SSL証明書更新

### 06
- 14
    - 練習問題wc,uniqを追加
    - SSL証明書更新

### 05
- 27
    - 練習問題sortを追加
- 25
    - 練習問題sortを追加
- 23
    - 練習問題awkを追加
- 17
    - 練習問題awkを追加
- 15
    - 誤字脱字を修正
    - 練習問題awkを追加
- 13
    - 練習問題awkを追加
    - 等幅フォント指定
- 12
    - 練習問題grepを追加
- 11
    - 練習問題findを追加
- 06
    - 練習問題sedを追加
- 05
    - デザイン微修正
    - SSL証明書更新
    - 練習問題catを追加
- 04
    - お知らせのレイアウトを更新
    - シェル芸IDを追加
- 03
    - 一周年
    - お知らせを追加
- 02
    - 問題タイトル修正
    - 問41と問42を追加
- 01
    - デザイン修正

### 04
- 30
    - 拡大表示不可
    - その他微修正
- 29
    - システム修正
    - レイアウト修正
- 28
    - 説明文を微修正
- 27
    - レイアウト調整
- 26
    - フォント指定
- 25
    - 練習問題echo
    - 実行環境
    - シェル芸の例を追加
- 24
    - 練習問題の項目を追加
- 23
    - レイアウト修正
- 22
    - レイアウト修正
- 21
    - 問39問40を追加
    - デザイン修正
- 20
    - システムを修正
    - 英語対応（？）
- 17
    - サーバ側の処理を修正
    - タイムアウト機能修正
- 13
    - 更新履歴作成
    - 画像のリンク修正

### 03
- 05
    - SSL証明書更新

</details>

<details>
<summary>旧形式の記録 2023 年</summary>

## 2023
### 11
- 10
    - 問題追加

### 10
- 01
    - 問題追加

### 09
- 02
    - 問題追加

### 08
- 06
    - 問題追加

### 07
- 01
    - 問題追加

### 06
- 03
    - 問題追加

### 05
- 20
    - 問題追加
- 13
    - 問題追加
    - レイアウト修正
- 07
    - 問題追加
    - HTMLタグに対応
- 03
    - サービス開始

</details>
