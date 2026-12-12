# Frontend

React と TypeScript で画面を作り、nginx で静的ファイルの配信と API への転送を行います。

## 開発とテスト

[ローカル検査](../docs/DEVELOPMENT.md#frontendをホストで検査する場合) · [全体起動](../docs/DEVELOPMENT.md#目的別の入口) · [ブラウザ検査](../backend/tests/integration/README.md#composeとブラウザのe2e)

`yarn start` は Vite 単体です。API プロキシはなく、`VITE_SOJ_URL` 未設定時は自分自身に送信します。
API との連携確認には Compose を使います。[公開される設定値](../SECURITY.md#frontendのbrowser境界) に秘密情報を入れないでください。

## 主な構成

`index.html` から `src/` のアプリを読み込みます。静的ファイルは `public/`、配信設定は `nginx/`、ビルド設定は `vite.config.ts` と `Dockerfile` にあります。

- `src/images/BlueTreeIcon.jpg`: ヘッダーアイコン（[提供元](https://github.com/YusukeKato/YusukeKatoBlog/blob/main/static/images/BlueTreeIcon.jpg)から取得し、サイト内で配信）

## 変更箇所の案内

| 変更したい内容              | 最初に読む実装                                                                         |
| --------------------------- | -------------------------------------------------------------------------------------- |
| 画面構成・スタイル          | `src/tsx/`、`src/css/design.css`                                                       |
| APIの型・受信検証・通信     | `src/api/types.ts`、`src/api/client.ts`。公開契約は[API仕様](../docs/API.md)           |
| 提出状態・結果表示          | `src/functions/submit.tsx`、`src/functions/judge_result.tsx`、`src/tsx/playground.tsx` |
| 問題選択・共有URL・詳細取得 | `src/tsx/playground.tsx`、`src/functions/update_problem.tsx`                           |
| 日英表示・外部リンク        | `src/language.tsx`、`src/links.ts`                                                     |
| 配信・API proxy・build設定  | `nginx/default.conf`、`Dockerfile`、`vite.config.ts`                                   |

## 画面と通信の契約

### 言語とレイアウト

ヘッダーの「日本語 / English」で、問題名・問題文・操作文言を切り替えます。
初期値は日本語で、選択はlocalStorageの`soj-language`へ保存し、`html lang`も同期します。
storageを使えない環境でも切替可能です。言語変更では問題を再取得せず、入力・選択・提出・結果を保持します。
コマンドと入出力データは翻訳しません。通信・入力検証・実行失敗・判定エラーの説明は英語です。

PCでは問題選択・問題文と入力・結果を2列、1,024px未満では1列に配置します。
問題一覧は問題文と同じ幅の折りたたみから選択でき、入出力の長い行はコード枠内で横スクロールします。
結果には提出時の問題ID・実行時間・提出IDを示し、artifactがない場合は画像枠を表示しません。
生成GIFは`media/output.gif`へ保存すると表示できます。判定用画像との優先順位・制限は[API仕様](../docs/API.md)を参照してください。

案内と提出情報の折りたたみ欄は、末尾の「閉じる / Close」からも閉じられます。
閉じるとその欄の見出しへフォーカスを戻し、他の欄の開閉状態や入力・提出結果を保持します。

### 外部client向けの提出・問題取得例

入力欄の下に curl と Python 3 の例を表示します。接続先は `VITE_SOJ_URL`（既定は現在のオリジン）です。

- **提出**　選択中の問題と入力（空ならサンプル）を使います。curl は JSON をエスケープして引用付きヒアドキュメントで送り、Python は標準ライブラリで応答を読み、判定と出力を表示します。
- **[問題の取得](../docs/API.md#problem-api)**　一覧と詳細を GET し、`input`・`expected_output`・`answer` を確認します。提出や回答例の実行はありません。
- **コピー**　全文をコピーします。Clipboard API が使えない場合はコードを選択し、手動コピーを案内します。

### 外部リンク

「使い方・情報 / About」と共通フッターからGoogleフォームを別タブで開けます。
リンク先は[`links.ts`](./src/links.ts)で管理します。

### API受信と判定表示

[API](../docs/API.md) の応答を `unknown` として受け、判定・実行状態・画像の種類を検証します。
問題取得の `timeoutMs` はヘッダー待ちから JSON 解析までが対象です。呼び出し側の中断と区別し、終了時はタイマーとリスナーを解除します。

[判定表示](src/functions/judge_result.tsx) は `verdict` に従います。正誤は選択言語、実行失敗と判定エラーは固定英文です。
終了コードから再判定せず、未知の理由には汎用メッセージを使います。内部例外は表示しません。

### 提出状態と通信の中断

提出画面は`idle`、`running`、`succeeded`、`failed`、`validation_error`を区別する
単一stateを使用します。`succeeded`は検証済み提出responseの受信成功であり、実行成功や
正解を意味しません。同じ問題・commandの実行中の再送は無視し、内容が異なる新しい
提出では以前の提出通信を中断します。提出timeoutやcomponent破棄でも
`AbortController`で提出通信を停止し、最新の提出responseだけを画面へ反映します。
問題詳細の取得は独立して管理し、選択変更時に以前の詳細取得を中断して最新の選択だけを
反映します。選択変更だけでは進行中の提出を中断せず、結果には提出時のproblem IDを保持します。

## 問題を指定する共有URL

`/?problem=STANDARD-00000052`のように`problem`へ問題IDを指定すると、その問題を選択して開きます。
`PRACTICE-...`・`IMAGE-...`・`REGEX-...`も同じ形式で、問題一覧のカテゴリを選択問題へ合わせます。
パラメータなしでは通常問題1（`STANDARD-00000001`）を表示します。

画面で問題を選ぶとURLを更新し、ブラウザの戻る・進むでも選択を復元します。
問題以外のqueryとfragmentは保持します。入力・提出中の通信・結果は問題選択だけではリセットしません。
URLにコマンドは保存せず、共有URLを開いただけで提出を実行することもありません。

空・形式不正・64文字超・複数の`problem`指定、存在しない問題（詳細APIの404）は、
固定英文で案内して通常問題1へ戻し、URLを履歴追加なしで置き換えます。
通信障害や500等は取得エラーとして表示し、問題IDの誤りと扱いません。
通常問題1自体が取得できない場合も取得エラーを表示し、再帰的に切り替えません。

## 依存更新時の注意

開発serverとproduction buildにはVite、component testにはVitestとjsdom、型検査にはTypeScript、
lintにはESLint flat configを使用します。TypeScriptは`typescript-eslint`の対応範囲に合わせて
6.0系を使用し、`tsconfig.json`の`paths`は設定ファイルからの相対pathで指定します。
TypeScriptを更新する場合はlint側のpeer dependencyも確認してください。
DOM matcherは、`setupTests.js`でjest-domのVitest用エントリーポイントを読み込んで登録します。
同期・非同期の戻り値の型と、一致・不一致時の動作は`matchers.test.ts`で確認します。
jest-domの連携方法を更新するときも、型検査を省略せずこの契約を維持してください。

minimatchは開発検査用の間接依存です。修正版への限定overrideを
[`package.json`](./package.json)の`resolutions`で管理し、
`minimatch.test.js`でCJS/ESMの照合・探索と小さい展開上限を検査します。
親packageが修正版を通常依存に採用したらoverrideの撤去を評価してください。
上限や照合仕様の変更時は、lintの対象fileが欠落しないことも確認します。

runtime imageのbase digestとOS packageの固定値は[`Dockerfile`](./Dockerfile)を正本とします。
本番imageでは使わないcurl/libcurlを削除しています。利用者の端末向けcurl例は引き続き表示します。
固定packageが配布元から消えた場合は、同じAlpine branchで配布中の候補を確認し、
[image更新の検証手順](../docs/PRODUCTION.md#image-digestの更新)を通して固定値を更新してください。

製品versionの管理とv3移行の概要は[リリース手順](../docs/RELEASE.md)を参照してください。
