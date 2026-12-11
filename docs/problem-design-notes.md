# 問題の設計記録

作成・修正した問題の学習意図を記録します。設計方針と記録方法は
[問題作成ガイド](problem-authoring.md)を参照してください。
問題文・入出力・参照解答は、各問題のYAMLを正本とします。

## ID索引

記録のある問題をカテゴリ別・ID順に探すための索引です。本文は追加順を保っています。
ここにない問題の学習意図は推測で補わず、必要な変更時に確認して記録します。
索引の更新方法は[記録方法](problem-authoring.md#作成後に残す短い記録)に従います。

### STANDARD

| 問題ID | 記録 |
| --- | --- |
| [STANDARD-00000003](#note-standard-00000003) | 連番の生成 |
| [STANDARD-00000005](#note-standard-00000005) | 入出庫と在庫 |
| [STANDARD-00000006](#note-standard-00000006) | 円周率10桁 |
| [STANDARD-00000007](#note-standard-00000007) | 長い計算結果の復元 |
| [STANDARD-00000008](#note-standard-00000008) | 鶴亀算 |
| [STANDARD-00000009](#note-standard-00000009) | 日記の並べ替え |
| [STANDARD-00000010](#note-standard-00000010) | 日記テンプレートの復元 |
| [STANDARD-00000011](#note-standard-00000011) | 行列の回転 |
| [STANDARD-00000012](#note-standard-00000012) | ビットの反転 |
| [STANDARD-00000013](#note-standard-00000013) | 使われていないアルファベット |
| [STANDARD-00000014](#note-standard-00000014) | グループ分け |
| [STANDARD-00000015](#note-standard-00000015) | 素数判定 |
| [STANDARD-00000016](#note-standard-00000016) | HTMLのコードを掲載する |
| [STANDARD-00000017](#note-standard-00000017) | 遅いリクエストを探す |
| [STANDARD-00000018](#note-standard-00000018) | 条件を満たす整数 |
| [STANDARD-00000019](#note-standard-00000019) | 元の文字列 |
| [STANDARD-00000020](#note-standard-00000020) | 素因数の出現回数 |
| [STANDARD-00000021](#note-standard-00000021) | 回文判定 |
| [STANDARD-00000022](#note-standard-00000022) | 大きな整数の桁数 |
| [STANDARD-00000023](#note-standard-00000023) | スコア計算 |
| [STANDARD-00000024](#note-standard-00000024) | 在庫と注文の照合 |
| [STANDARD-00000025](#note-standard-00000025) | 重複のない並べ方 |
| [STANDARD-00000026](#note-standard-00000026) | 迷路の最短距離 |
| [STANDARD-00000027](#note-standard-00000027) | 電車の乗り換え |
| [STANDARD-00000028](#note-standard-00000028) | 同心の数字模様 |
| [STANDARD-00000029](#note-standard-00000029) | 番号一覧を表にする |
| [STANDARD-00000030](#note-standard-00000030) | シーザー暗号 |
| [STANDARD-00000031](#note-standard-00000031) | 最大公約数 |
| [STANDARD-00000032](#note-standard-00000032) | 最小公倍数 |
| [STANDARD-00000033](#note-standard-00000033) | 同じ文字の行を数える |
| [STANDARD-00000034](#note-standard-00000034) | 5乗する前の整数 |
| [STANDARD-00000035](#note-standard-00000035) | 行の複製 |
| [STANDARD-00000036](#note-standard-00000036) | NをN回出力 |
| [STANDARD-00000037](#note-standard-00000037) | 数字のまとまりを抽出 |
| [STANDARD-00000038](#note-standard-00000038) | 割り算判定 |
| [STANDARD-00000039](#note-standard-00000039) | 一度だけ現れる文字 |
| [STANDARD-00000040](#note-standard-00000040) | 文字の出現回数 |
| [STANDARD-00000041](#note-standard-00000041) | 魔方陣の空欄 |
| [STANDARD-00000042](#note-standard-00000042) | 桁を揃えた表 |
| [STANDARD-00000043](#note-standard-00000043) | 拡張子を付けた名前 |
| [STANDARD-00000044](#note-standard-00000044) | 文字列を含むファイル |
| [STANDARD-00000045](#note-standard-00000045) | 模様を3倍に拡大 |
| [STANDARD-00000046](#note-standard-00000046) | 単位行列の生成 |
| [STANDARD-00000047](#note-standard-00000047) | IPアドレスの抽出 |
| [STANDARD-00000048](#note-standard-00000048) | 連続する文字の圧縮 |
| [STANDARD-00000049](#note-standard-00000049) | 最長の回文部分文字列 |
| [STANDARD-00000050](#note-standard-00000050) | 数式の結果を添える |
| [STANDARD-00000051](#note-standard-00000051) | 打率ランキング |
| [STANDARD-00000052](#note-standard-00000052) | 未受付の予約者 |
| [STANDARD-00000053](#note-standard-00000053) | 機器の最新状態 |
| [STANDARD-00000054](#note-standard-00000054) | 測定値の変化 |
| [STANDARD-00000055](#note-standard-00000055) | 公開区間の取り出し |
| [STANDARD-00000056](#note-standard-00000056) | 空欄のある連絡先 |
| [STANDARD-00000057](#note-standard-00000057) | 拡張子別のファイル数 |
| [STANDARD-00000058](#note-standard-00000058) | 担当者への配布一覧 |
| [STANDARD-00000059](#note-standard-00000059) | タブの可視化 |
| [STANDARD-00000060](#note-standard-00000060) | 同時利用数の変化 |
| [STANDARD-00000061](#note-standard-00000061) | エラーの前後を取り出す |
| [STANDARD-00000062](#note-standard-00000062) | バージョン番号順に並べる |
| [STANDARD-00000063](#note-standard-00000063) | 作業の実行順を復元する |
| [STANDARD-00000064](#note-standard-00000064) | サービス一覧の変更点 |
| [STANDARD-00000065](#note-standard-00000065) | 未完了の作業リスト |
| [STANDARD-00000066](#note-standard-00000066) | レポート本文の取り出し |
| [STANDARD-00000067](#note-standard-00000067) | ログを3行ずつに分割する |
| [STANDARD-00000068](#note-standard-00000068) | ページ別の訪問者数 |
| [STANDARD-00000069](#note-standard-00000069) | カテゴリ別の売上首位 |
| [STANDARD-00000070](#note-standard-00000070) | バイト数で本文を取り出す |
| [STANDARD-00000071](#note-standard-00000071) | 同じ内容のファイルをまとめる |
| [STANDARD-00000072](#note-standard-00000072) | 各メモの最初の見出し |
| [STANDARD-00000073](#note-standard-00000073) | 16進ダンプから警告を取り出す |
| [STANDARD-00000074](#note-standard-00000074) | 番組台本の索引 |
| [STANDARD-00000075](#note-standard-00000075) | 印刷するページを順に並べる |
| [STANDARD-00000076](#note-standard-00000076) | 両面スキャンの読み順を戻す |
| [STANDARD-00000077](#note-standard-00000077) | 舞台のキューシートを復元する |
| [STANDARD-00000078](#note-standard-00000078) | 案内図を鏡に映す |
| [STANDARD-00000079](#note-standard-00000079) | 窓あきカードのメッセージ |
| [STANDARD-00000080](#note-standard-00000080) | 電光掲示板の表示を復元する |
| [STANDARD-00000081](#note-standard-00000081) | 録音テープの一部を録り直す |
| [STANDARD-00000082](#note-standard-00000082) | 画像IDをURL用に変換する |
| [STANDARD-00000083](#note-standard-00000083) | 照明のフェードを復元する |
| [STANDARD-00000084](#note-standard-00000084) | 消去キーのある入力を復元する |

### PRACTICE

| 問題ID | 記録 |
| --- | --- |
| [PRACTICE-awk-01](#note-practice-awk-01) | awk 1 |
| [PRACTICE-awk-02](#note-practice-awk-02) | awk 2 |
| [PRACTICE-awk-03](#note-practice-awk-03) | awk 3 |
| [PRACTICE-awk-04](#note-practice-awk-04) | awk 4 |
| [PRACTICE-awk-05](#note-practice-awk-05) | awk 5 |
| [PRACTICE-awk-06](#note-practice-awk-06) | awk 6 |
| [PRACTICE-awk-07](#note-practice-awk-07) | awk 7 |
| [PRACTICE-awk-08](#note-practice-awk-08) | awk 8 |
| [PRACTICE-base64-01](#note-practice-base64-01) | base64 1 |
| [PRACTICE-basename-01](#note-practice-basename-01) | basename 1 |
| [PRACTICE-cat-01](#note-practice-cat-01) | cat 1 |
| [PRACTICE-cat-02](#note-practice-cat-02) | cat 2 |
| [PRACTICE-cat-03](#note-practice-cat-03) | cat 3 |
| [PRACTICE-cat-04](#note-practice-cat-04) | cat 4 |
| [PRACTICE-cat-05](#note-practice-cat-05) | cat 5 |
| [PRACTICE-chmod-01](#note-practice-chmod-01) | chmod 1 |
| [PRACTICE-cmp-01](#note-practice-cmp-01) | cmp 1 |
| [PRACTICE-comm-01](#note-practice-comm-01) | comm 1 |
| [PRACTICE-csplit-01](#note-practice-csplit-01) | csplit 1 |
| [PRACTICE-cut-01](#note-practice-cut-01) | cut 1 |
| [PRACTICE-date-01](#note-practice-date-01) | date 1 |
| [PRACTICE-diff-01](#note-practice-diff-01) | diff 1 |
| [PRACTICE-dirname-01](#note-practice-dirname-01) | dirname 1 |
| [PRACTICE-echo-01](#note-practice-echo-01) | echo 1 |
| [PRACTICE-echo-02](#note-practice-echo-02) | echo 2 |
| [PRACTICE-echo-03](#note-practice-echo-03) | echo 3 |
| [PRACTICE-factor-01](#note-practice-factor-01) | factor 1 |
| [PRACTICE-find-01](#note-practice-find-01) | find 1 |
| [PRACTICE-find-02](#note-practice-find-02) | find 2 |
| [PRACTICE-find-03](#note-practice-find-03) | find 3 |
| [PRACTICE-fmt-01](#note-practice-fmt-01) | fmt 1 |
| [PRACTICE-fold-01](#note-practice-fold-01) | fold 1 |
| [PRACTICE-grep-01](#note-practice-grep-01) | grep 1 |
| [PRACTICE-grep-02](#note-practice-grep-02) | grep 2 |
| [PRACTICE-grep-03](#note-practice-grep-03) | grep 3 |
| [PRACTICE-grep-04](#note-practice-grep-04) | grep 4 |
| [PRACTICE-grep-05](#note-practice-grep-05) | grep 5 |
| [PRACTICE-join-01](#note-practice-join-01) | join 1 |
| [PRACTICE-ln-01](#note-practice-ln-01) | ln 1 |
| [PRACTICE-numfmt-01](#note-practice-numfmt-01) | numfmt 1 |
| [PRACTICE-od-01](#note-practice-od-01) | od 1 |
| [PRACTICE-paste-01](#note-practice-paste-01) | paste 1 |
| [PRACTICE-pr-01](#note-practice-pr-01) | pr 1 |
| [PRACTICE-printf-01](#note-practice-printf-01) | printf 1 |
| [PRACTICE-printf-02](#note-practice-printf-02) | printf 2 |
| [PRACTICE-realpath-01](#note-practice-realpath-01) | realpath 1 |
| [PRACTICE-realpath-02](#note-practice-realpath-02) | realpath 2 |
| [PRACTICE-rev-01](#note-practice-rev-01) | rev 1 |
| [PRACTICE-rs-01](#note-practice-rs-01) | rs 1 |
| [PRACTICE-sed-01](#note-practice-sed-01) | sed 1 |
| [PRACTICE-sed-02](#note-practice-sed-02) | sed 2 |
| [PRACTICE-sed-03](#note-practice-sed-03) | sed 3 |
| [PRACTICE-sed-04](#note-practice-sed-04) | sed 4 |
| [PRACTICE-sed-05](#note-practice-sed-05) | sed 5 |
| [PRACTICE-sed-06](#note-practice-sed-06) | sed 6 |
| [PRACTICE-sha256sum-01](#note-practice-sha256sum-01) | sha256sum 1 |
| [PRACTICE-sort-01](#note-practice-sort-01) | sort 1 |
| [PRACTICE-sort-02](#note-practice-sort-02) | sort 2 |
| [PRACTICE-sort-03](#note-practice-sort-03) | sort 3 |
| [PRACTICE-sort-04](#note-practice-sort-04) | sort 4 |
| [PRACTICE-split-01](#note-practice-split-01) | split 1 |
| [PRACTICE-stat-01](#note-practice-stat-01) | stat 1 |
| [PRACTICE-tac-01](#note-practice-tac-01) | tac 1 |
| [PRACTICE-tee-01](#note-practice-tee-01) | tee 1 |
| [PRACTICE-test-01](#note-practice-test-01) | test 1 |
| [PRACTICE-truncate-01](#note-practice-truncate-01) | truncate 1 |
| [PRACTICE-umask-01](#note-practice-umask-01) | umask 1 |
| [PRACTICE-unexpand-01](#note-practice-unexpand-01) | unexpand 1 |
| [PRACTICE-uniq-01](#note-practice-uniq-01) | uniq 1 |
| [PRACTICE-uniq-02](#note-practice-uniq-02) | uniq 2 |
| [PRACTICE-uniq-03](#note-practice-uniq-03) | uniq 3 |
| [PRACTICE-wc-01](#note-practice-wc-01) | wc 1 |
| [PRACTICE-wc-02](#note-practice-wc-02) | wc 2 |
| [PRACTICE-wc-03](#note-practice-wc-03) | wc 3 |
| [PRACTICE-wc-04](#note-practice-wc-04) | wc 4 |
| [PRACTICE-xargs-01](#note-practice-xargs-01) | xargs 1 |

### IMAGE

| 問題ID | 記録 |
| --- | --- |
| [IMAGE-00000001](#note-image-00000001) | 画像テスト |
| [IMAGE-00000002](#note-image-00000002) | 横線 |
| [IMAGE-00000003](#note-image-00000003) | 円 |
| [IMAGE-00000004](#note-image-00000004) | 市松模様 |
| [IMAGE-00000005](#note-image-00000005) | 四角の並び |

### REGEX

| 問題ID | 記録 |
| --- | --- |
| [REGEX-00000001](#note-regex-00000001) | 例題：正規表現で行を選ぶ |
| [REGEX-00000002〜04](#note-regex-00000002-04) | 正規表現パズル |
| [REGEX-00000005〜10](#note-regex-00000005-10) | 境界・抽出・置換のパズル |

<a id="note-standard-00000052"></a>

## STANDARD-00000052：未受付の予約者

- 問題データ：[STANDARD-00000052.yaml](../problems/v3/STANDARD-00000052.yaml)
- 狙い・発見：予約と受付の集合差を、名前を先頭にした整列と各名前の初出判定で求める。
- 解法の核：catからawkへ渡して「名前 種類」に入れ替え、sort -uで整列・重複除去する。
  同じ名前ではarrivedがreservedより先になるため、awkで初出の行がreservedの名前だけ出力する。
  検証した別解はcomm -23による2集合の差、awkの連想配列による集合差とsort、
  およびgrep -Fxvによる名前の完全一致での除外。
- 入力の意図：予約・受付の重複、予約なしの来場、時系列でない記録を含め、回数や出現順への依存を防ぐ。
  akiとakikoで名前の完全一致を、未受付のharuの重複で出力の一意性を確認する。
- 難易度・既存との差：中級の入口。列の入れ替え・ソートを前提に、整列順と初出判定を組み合わせる。
  PRACTICE-sort-03・PRACTICE-uniq-01の重複除去、STANDARD-00000040の頻度集計から、2集合の差へ進む。

<a id="note-standard-00000003"></a>

## STANDARD-00000003：連番の生成

- 問題データ：[STANDARD-00000003.yaml](../problems/v3/STANDARD-00000003.yaml)
- 狙い・発見：数を手入力せず、seqで連続する数の列を生成できることを知る導入問題。
- 解法の核：seqによる列生成。確認した別解はBashのbrace expansionとprintf。
- 入力の意図：fixtureなしで1〜10を指定し、始点・終点と1行1個の出力を確認する。入出力と参照解答は維持し、題名と説明を明確化した。
- 難易度・既存との差：入門。PRACTICE-awk-05と生成結果は重なるが、ループを書く前に専用コマンドを知る役割を持たせる。

<a id="note-standard-00000005"></a>

## STANDARD-00000005：入出庫と在庫

- 問題データ：[STANDARD-00000005.yaml](../problems/v3/STANDARD-00000005.yaml)
- 狙い・発見：記録を順に読む処理で、前の行までの状態を保持すれば、その時点の在庫を簡潔に求められる。
- 解法の核：awkの変数で増減を累積し、時刻と組み合わせて出力する。確認した別解はBashのreadループと整数演算。
- 入力の意図：入庫・出庫の混在、在庫が0になる記録、0からの再入庫を含める。入力順が必要で、各行だけの計算では解けない。
- 難易度・既存との差：初級。STANDARD-00000004の行ごとに独立した合計から、行をまたぐ状態保持へ進む。
  フィボナッチ数列から題材と入出力を変更し、今回この学習意図を設定した。

<a id="note-standard-00000006"></a>

## STANDARD-00000006：円周率10桁

- 問題データ：[STANDARD-00000006.yaml](../problems/v3/STANDARD-00000006.yaml)
- 狙い・発見：計算に使う精度と、結果として表示する桁数を分けて考える。
- 解法の核：bcで余分な桁まで計算し、cutで必要な範囲を取り出す。確認した別解はsedによる同じ桁数の抽出。
- 入力の意図：fixtureは設けず、計算式をヒントとして示し、逆正接の公式の暗記を要求しない。四捨五入と切り捨ての結果が異なる桁数を維持する。
- 難易度・既存との差：初級。STANDARD-00000050の数式処理に対し、計算結果の精度と表示形式を扱う。期待出力は維持した。

<a id="note-standard-00000007"></a>

## STANDARD-00000007：長い計算結果の復元

- 問題データ：[STANDARD-00000007.yaml](../problems/v3/STANDARD-00000007.yaml)
- 狙い・発見：見た目の1行と、意味の上で1つの数値は一致しない。継続改行と記録の終わりを区別する。
- 解法の核：sedで行末の継続記号がある間だけ次の行を連結する。確認した別解はawkによる改行あり・なしの出力の使い分け。
- 入力の意図：4行にまたがる数値、折り返しなしの数値、2行の数値を混在させ、改行の全削除や継続記号だけの削除を区別する。
  全桁は2の累乗と20の階乗でも独立確認するが、提出者に再計算は求めない。
- 難易度・既存との差：初級〜中級。STANDARD-00000006の桁数違いから、データの継続を読む問題へ変更した。
  STANDARD-00000009の空行区切りの記録とは異なり、行末の継続記号で境界が決まる。

<a id="note-standard-00000008"></a>

## STANDARD-00000008：鶴亀算

- 問題データ：[STANDARD-00000008.yaml](../problems/v3/STANDARD-00000008.yaml)
- 狙い・発見：各行の2つのフィールドの関係から必要な値を求め、行単位の変換として表現する。
- 解法の核：すべて鶴とした場合からの足の差を2で割り、亀の匹数を求めるawkの計算。確認した別解は入力の合計匹数まで探索する総当たり。
- 入力の意図：既存4例を残し、鶴だけ・亀だけ・両方10匹以上を追加する。合計匹数から計算する解答にし、0〜9匹という旧解答の暗黙の制限を取り除く。
- 難易度・既存との差：初級。算数の発想を含む問題として残す。STANDARD-00000004の可変個数の集計とは異なり、固定2列から別の2列を導く。

<a id="note-standard-00000009"></a>

## STANDARD-00000009：日記の並べ替え

- 問題データ：[STANDARD-00000009.yaml](../problems/v3/STANDARD-00000009.yaml)
- 狙い・発見：複数行の本文を1つのレコードとして扱えば、内部の改行を残したまま並べ替えられる。
- 解法の核：awkの空行区切りで日記を読み、NUL区切りにしてsort -zへ渡し、空行区切りに戻す。
  日付は固定幅で重複がないため、レコード先頭の文字列順が日付順になる。確認した別解はGNU awkの連想配列を日付キーの降順に列挙する方法。
- 入力の意図：本文の行数の違い、半角スペース、二重スペース、本文内の日付らしい文字列を含む。
  行単位のsort、空白の圧縮、昇順を誤答として区別する。元の期待出力の方向に合わせ「新しい日付から」と明記した。
- 難易度・既存との差：中級。STANDARD-00000014の行単位のグループ分けから、sortへ渡すレコード自体を作る発想へ進む。
  本文を壊さず並べ替えることを、今回の改訂で明確な学習意図とした。

<a id="note-standard-00000010"></a>

## STANDARD-00000010：日記テンプレートの復元

- 問題データ：[STANDARD-00000010.yaml](../problems/v3/STANDARD-00000010.yaml)
- 狙い・発見：置換を1箇所ずつ書かず、置換表を処理規則へ変換して本文へ適用できる。
- 解法の核：sedで表から置換scriptを生成し、プロセス置換とsed -fで本文へ適用する。
  確認した別解はawkの連想配列とgsub。表と本文を1つのinput.txtに収め、画面で全入力を確認できるようにする。
- 入力の意図：表と穴の登場順を変え、同じ行の穴の反復、通常の英単語、本文の二重スペースを含める。
  値を日本語の文字だけに限定し、置換scriptの特殊文字のescapeを難しさの中心にしない。
- 難易度・既存との差：中級の入口。PRACTICE-sedの固定置換から、規則をデータとして渡す処理へ進む。
  虫食い日記の固定箇所の置換から、題名・入力・出力を変更してこの意図を設定した。

<a id="note-standard-00000011"></a>

## STANDARD-00000011：行列の回転

- 問題データ：[STANDARD-00000011.yaml](../problems/v3/STANDARD-00000011.yaml)
- 狙い・発見：回転を一から実装せず、行順の反転と転置という既存の操作へ分解する。
- 解法の核：tacで行順を反転し、rs -Tで転置する。awkは出力のフィールド間隔を整える。
  別解はawkの配列に要素を保存し、回転後の座標順に出力する方法。
- 入力の意図：4行3列の長方形、複数桁、負数を含み、転置だけ・固定3要素の反転・文字単位の反転と区別する。
- 難易度・既存との差：中級の入口。STANDARD-00000009のレコードの並べ替えとは異なり、行と列の役割を交換する。
  元の回転という題材を維持し、今回の改訂で分解の学びを明確化した。

<a id="note-standard-00000012"></a>

## STANDARD-00000012：ビットの反転

- 問題データ：[STANDARD-00000012.yaml](../problems/v3/STANDARD-00000012.yaml)
- 狙い・発見：文字の対応を一度に指定すれば、逐次置換で変換済みの文字まで再変換する問題を避けられる。
- 解法の核：trによる0と1の対応付け。別解はsedのyによる文字変換。
- 入力の意図：短い複数行と0だけ・1だけの行を含め、改行保持、順序反転、逐次置換との違いを確認する。
- 難易度・既存との差：初級。PRACTICE-sed-02の独立した文字列置換に対し、変換元と変換先が重なる文字の交換を学ぶ。
  変換内容は維持し、入力を読みやすくして英題を順序反転と混同しない表現にした。

<a id="note-standard-00000013"></a>

## STANDARD-00000013：使われていないアルファベット

- 問題データ：[STANDARD-00000013.yaml](../problems/v3/STANDARD-00000013.yaml)
- 狙い・発見：登場回数ではなく文字集合として捉え、a〜zから登場済みの文字を除く。
- 解法の核：Bashの展開とprintfで全集合を作り、trで入力中の文字を削除し、foldで1文字1行にする。
  別解は文字を行にしてsort -uした後、commで集合差を取る方法。
- 入力の意図：欠けた文字を3つにし、入力に複数行・重複・アルファベット順でない並びを含める。
- 難易度・既存との差：初級〜中級。STANDARD-00000052の名前どうしの集合差に対し、文字集合と文字・行の変換を扱う。
  旧解答の「欠落は1文字」という暗黙の前提を取り除いた。

<a id="note-standard-00000014"></a>

## STANDARD-00000014：グループ分け

- 問題データ：[STANDARD-00000014.yaml](../problems/v3/STANDARD-00000014.yaml)
- 狙い・発見：同じキーの行をまとめるとき、元の順序を残すことにも意味がある。
- 解法の核：sortの数値キーと安定ソートで並べ、awkでチームの切り替わりを検出して1行へまとめる。
  別解はawkで入力順に名前を蓄積してから、チーム番号で数値ソートする方法。
- 入力の意図：チーム番号2・5・10・20を使い、1始まり・連番・文字列順という仮定を区別する。
  同じチームの名前の登場順は、名前順とは異なる。
- 難易度・既存との差：中級。PRACTICE-sortの並べ替えから、安定性とキーごとの出力整形へ進む。
  題材を維持し、今回の改訂で番号順とチーム内の順序を日英とも明記した。

<a id="note-standard-00000015"></a>

## STANDARD-00000015：素数判定

- 問題データ：[STANDARD-00000015.yaml](../problems/v3/STANDARD-00000015.yaml)
- 狙い・発見：数値処理を専用コマンドへ任せ、その結果を必要なYES/NOへ変換する。
- 解法の核：factorの出力で、元の数の見出しと因数の数をawkで判定する。
  別解は平方根までの試し割り。汎用的なループと専用コマンドの役割を比較できる。
- 入力の意図：1・素数・平方数・その他の合成数を含め、1の扱いと平方根ちょうどの約数を確認する。
  素数の定義を説明し、小さな値の入力で巨大な値の計算速度を難しさにしない。
- 難易度・既存との差：初級。STANDARD-00000038の単一の割り算判定とは異なり、専用コマンドの構造化された出力を利用する。
  旧問題の題材とfactorを使う構成を維持した。

<a id="note-standard-00000016"></a>

## STANDARD-00000016：HTMLのコードを掲載する

- 問題データ：[STANDARD-00000016.yaml](../problems/v3/STANDARD-00000016.yaml)
- 狙い・発見：置換結果に次の置換対象が含まれる場合、適用順序が結果を変える。
- 解法の核：sedでアンパサンドを先に変換し、その後に不等号を変換する。
  別解はawkで元の入力を1文字ずつ読み、対応する文字列を出力する方法。
- 入力の意図：タグ、アンパサンドの連続、既存の文字参照、引用符、二重スペースを含める。
  変換するのは元の入力にある3種類の文字だけで、その他の文字は保持する。
- 難易度・既存との差：初級〜中級。STANDARD-00000002と重なるcatだけの問題から再設計した。
  STANDARD-00000012の文字交換に対し、複数文字への展開と置換順序を扱う。任意HTMLの解析や安全化の問題ではない。

<a id="note-standard-00000017"></a>

## STANDARD-00000017：遅いリクエストを探す

- 問題データ：[STANDARD-00000017.yaml](../problems/v3/STANDARD-00000017.yaml)
- 狙い・発見：調査したい上位の記録だけを、数値による並べ替えと範囲の切り出しで取得できる。
- 解法の核：sortで応答時間の数値降順に安定ソートし、headで先頭3行を取り出す。
  別解は並べ替え後の行の抽出にsedを使う方法。
- 入力の意図：応答時間の桁数を変え、同率3件を採用・不採用の境界に置く。
  リクエストIDの文字列順は入力順と異なり、安定性を省略した誤答を区別する。
- 難易度・既存との差：初級〜中級。sort禁止を撤廃して題材を変更した。
  STANDARD-00000051の計算・丸め・名前による同率処理に対し、既存の数値キー、入力順、上位件数を扱う。

<a id="note-standard-00000018"></a>

## STANDARD-00000018：条件を満たす整数

- 問題データ：[STANDARD-00000018.yaml](../problems/v3/STANDARD-00000018.yaml)
- 狙い・発見：条件を順に推測するのでなく、すべての下限・上限を一つの区間へ集約できる。
- 解法の核：awkで上下限を更新し、xargsでseqの引数へ渡して候補を列挙する。
  別解は1〜100の各候補へ全条件を直接適用する方法。
- 入力の意図：条件の重複と強弱、順序の違い、範囲外の比較値、範囲端100を含む複数解を用いる。
  厳密な不等号と1〜100の閉区間を区別し、等号を含めたり100を除外したりする誤答を確認する。
- 難易度・既存との差：初級〜中級。STANDARD-00000003の固定した連番から、入力で生成範囲を決める処理へ進む。
  対話的な探索を行わない実際の課題に合わせ、「二分探索」という題名と説明を変更した。

<a id="note-standard-00000019"></a>

## STANDARD-00000019：元の文字列

- 問題データ：[STANDARD-00000019.yaml](../problems/v3/STANDARD-00000019.yaml)
- 狙い・発見：同じ文字列を3回連結したという前提から、取り出す部分の長さを決められる。
- 解法の核：awkの文字列長と部分文字列。別解はsedの後方参照で3つの同じ部分を捉える方法。
- 入力の意図：入力と期待出力は維持し、GGGGGGからGGを返す例で最短周期を求める問題と区別する。
  文字数とbyte数の違いが核を曖昧にしないよう、対象を大文字英字と明記した。
- 難易度・既存との差：初級。STANDARD-00000021の回文判定に対し、連結の構造から元の部分を取り出す。
  今回の改訂は、元の処理の意図を明確にする説明と参照解答の整理に限定した。

<a id="note-standard-00000020"></a>

## STANDARD-00000020：素因数の出現回数

- 問題データ：[STANDARD-00000020.yaml](../problems/v3/STANDARD-00000020.yaml)
- 狙い・発見：計算結果を1要素1行へ変換すれば、通常の集計用コマンドをそのまま利用できる。
- 解法の核：factorの見出しをcutで除き、trで因数を行へ展開し、sort・uniq -cで集計して整形する。
  別解はfactorの各因数をawkの連想配列で集計し、数値順に並べる方法。
- 入力の意図：重複した整数、1つの整数内で繰り返す因数、素数の入力、2桁の因数を含める。
  入力の重複除去、見出しの混入、文字列順の出力を誤答として区別する。
- 難易度・既存との差：中級の入口。factor禁止を撤廃して再設計した。
  STANDARD-00000015の真偽判定と異なり因数を数え、STANDARD-00000040の文字集計と異なり計算結果から集計単位を作る。

## 残りの既存問題の改訂について

以下は、既存の作者の意図を推測した記録ではなく、今回の改訂で採用した学習意図です。
通常問題では小さな道具の組み合わせを増やし、探索や数値アルゴリズムは補助的な枠として残します。
練習問題は指定コマンドの基礎を学ぶ枠です。使用コマンドを判定で強制するものではありません。
画像問題は同じ描画条件での画素完全一致を維持します。描画方式やJPEG品質が異なる任意の別解を
許容する問題にはしていません。途中のJPEG再圧縮をなくし、MIFF中間画像の別解が正解になることを検証しています。

<a id="note-standard-00000021"></a>

## STANDARD-00000021：回文判定

- 問題データ：[STANDARD-00000021.yaml](../problems/v3/STANDARD-00000021.yaml)
- 狙い・入力・既存との差：revで反転した結果と元の行をpasteで対応付ける。奇数長・偶数長・1文字を含める。19番の部分抽出とは異なり、2つの列を比較する。
- 解法の核：revとpasteによる元の行と逆順の行の比較。
- 難易度：初級。

<a id="note-standard-00000022"></a>

## STANDARD-00000022：大きな整数の桁数

- 問題データ：[STANDARD-00000022.yaml](../problems/v3/STANDARD-00000022.yaml)
- 狙い・入力・既存との差：bcへ大整数計算を任せ、折り返しを除去してwcで桁数を数える。7番の復元から、整形した結果を次の道具へ渡す処理に進む。
- 解法の核：bcの大整数をtrで整え、wcへ流す。
- 難易度：初級〜中級。

<a id="note-standard-00000023"></a>

## STANDARD-00000023：スコア計算

- 問題データ：[STANDARD-00000023.yaml](../problems/v3/STANDARD-00000023.yaml)
- 狙い・入力・既存との差：trで文字を点数に変換し、数式に組み立ててbcへ渡す。12番の文字変換と4番の合計を接続する。1文字・反復・異なる点数の混在を維持する。
- 解法の核：trで点数へ写像し、sedで式にしてbcで合計する。
- 難易度：初級〜中級。

<a id="note-standard-00000024"></a>

## STANDARD-00000024：在庫と注文の照合

- 問題データ：[STANDARD-00000024.yaml](../problems/v3/STANDARD-00000024.yaml)
- 狙い・入力・既存との差：joinでキーを照合し、数値の差を取る。未登録在庫・余剰・一致・注文のない在庫を含む。52番の集合差と異なり対応する数量を使う。ナップサックから再設計した。
- 解法の核：抽出・整列した在庫と注文をjoinし、不足数を計算する。
- 難易度：中級。

<a id="note-standard-00000025"></a>

## STANDARD-00000025：重複のない並べ方

- 問題データ：[STANDARD-00000025.yaml](../problems/v3/STANDARD-00000025.yaml)
- 狙い・入力・既存との差：展開で候補を作り、重複を含む候補を除く。3番の単一の連番から複数集合の候補生成へ進む。辞書順を明示した。
- 解法の核：brace expansionで候補を生成し、grepの後方参照で重複文字を除く。
- 難易度：初級〜中級。

<a id="note-standard-00000026"></a>

## STANDARD-00000026：迷路の最短距離

- 問題データ：[STANDARD-00000026.yaml](../problems/v3/STANDARD-00000026.yaml)
- 狙い・入力・既存との差：配列とFIFO順の探索で最短距離を求める。S/Gの固定位置と右下移動の仮定を除去し、上下左右を使う迷路にした。Unix専用コマンドを学ぶ主軸とは分けて位置付ける。
- 解法の核：awkの配列をFIFOとして使い、4方向の幅優先探索を行う。
- 難易度：中級（アルゴリズム枠）。

<a id="note-standard-00000027"></a>

## STANDARD-00000027：電車の乗り換え

- 問題データ：[STANDARD-00000027.yaml](../problems/v3/STANDARD-00000027.yaml)
- 狙い・入力・既存との差：時刻を分へ変換して出発順にsortし、到達時刻を更新する。順不同・乗れない便・到着と同時刻の乗り換えを含む。17番の順位抽出と異なり、整列が後段の計算を成立させる。
- 解法の核：時刻を数値化してsortし、到着可能時刻を更新する。
- 難易度：中級。

<a id="note-standard-00000028"></a>

## STANDARD-00000028：同心の数字模様

- 問題データ：[STANDARD-00000028.yaml](../problems/v3/STANDARD-00000028.yaml)
- 狙い・入力・既存との差：中心からの距離と対称性を数値化する生成問題。固定模様の直書きから入力Nへ一般化。45番の既存パターンの拡大とは区別する。
- 解法の核：中心からの距離に基づく数字の生成。
- 難易度：初級〜中級。

<a id="note-standard-00000029"></a>

## STANDARD-00000029：番号一覧を表にする

- 問題データ：[STANDARD-00000029.yaml](../problems/v3/STANDARD-00000029.yaml)
- 狙い・入力・既存との差：pasteの複数の標準入力を使い、連続する行を列へ組み替える。11番の転置と異なり、1本の列を一定幅で折り返す。渦巻き生成から再設計した。
- 解法の核：pasteの複数の標準入力による行から列への変換。
- 難易度：初級。

<a id="note-standard-00000030"></a>

## STANDARD-00000030：シーザー暗号

- 問題データ：[STANDARD-00000030.yaml](../problems/v3/STANDARD-00000030.yaml)
- 狙い・入力・既存との差：文字集合を回転して対応付けるtrの使い方。12番の2文字交換から26文字の対応へ進む。ずらす数・折り返し・空白保持を明示する。
- 解法の核：trの2つの文字集合で循環する文字対応を表す。
- 難易度：初級。

<a id="note-standard-00000031"></a>

## STANDARD-00000031：最大公約数

- 問題データ：[STANDARD-00000031.yaml](../problems/v3/STANDARD-00000031.yaml)
- 狙い・入力・既存との差：ユークリッドの互除法を各行へ畳み込む。入力の最小値が答えにならない組を使い、固定3個・探索上限を除去。5番の状態保持を数値計算へ広げる。
- 解法の核：awkで最大公約数を各行へ畳み込む。
- 難易度：初級〜中級（数値処理枠）。

<a id="note-standard-00000032"></a>

## STANDARD-00000032：最小公倍数

- 問題データ：[STANDARD-00000032.yaml](../problems/v3/STANDARD-00000032.yaml)
- 狙い・入力・既存との差：31番の最大公約数を利用して最小公倍数を順次更新し、倍率の総当たりを避ける。入力の最大値では解けない組を使う。
- 解法の核：最大公約数を利用し、最小公倍数を順次計算する。別解ではfactorの素因数ごとの最大指数を使う。
- 難易度：初級〜中級（数値処理枠）。

<a id="note-standard-00000033"></a>

## STANDARD-00000033：同じ文字の行を数える

- 問題データ：[STANDARD-00000033.yaml](../problems/v3/STANDARD-00000033.yaml)
- 狙い・入力・既存との差：行ごとの文字列長を調べる。40番の全体頻度や48番の行内の連続区間と違い、行が集計単位。出力の文字と個数を明記した。
- 解法の核：行の先頭文字と文字列長を取り出す。
- 難易度：初級。

<a id="note-standard-00000034"></a>

## STANDARD-00000034：5乗する前の整数

- 問題データ：[STANDARD-00000034.yaml](../problems/v3/STANDARD-00000034.yaml)
- 狙い・入力・既存との差：素因数の指数を5で割る発想。20番の頻度集計を数の復元へ利用する。異なる素因数を含む6の5乗を加え、先頭の因数だけ取る旧解答を区別する。
- 解法の核：factorによる素因数分解と指数からの整数復元。
- 難易度：中級。

<a id="note-standard-00000035"></a>

## STANDARD-00000035：行の複製

- 問題データ：[STANDARD-00000035.yaml](../problems/v3/STANDARD-00000035.yaml)
- 狙い・入力・既存との差：sedの標準出力とpを使う行単位の複製。空白を含む行を追加し、単語単位の処理と区別する。43番の接尾辞による派生名生成とは役割が異なる。
- 解法の核：sedの明示出力と自動出力を使った行の複製。
- 難易度：初級。

<a id="note-standard-00000036"></a>

## STANDARD-00000036：NをN回出力

- 問題データ：[STANDARD-00000036.yaml](../problems/v3/STANDARD-00000036.yaml)
- 狙い・入力・既存との差：入力値で反復回数を決める。2桁を加え、旧解答の文字列連結による比較を修正する。3番の連番と異なり、同じ値の反復を扱う。
- 解法の核：read・seq・sed、またはawkで整数を単位として反復する。
- 難易度：初級。

<a id="note-standard-00000037"></a>

## STANDARD-00000037：数字のまとまりを抽出

- 問題データ：[STANDARD-00000037.yaml](../problems/v3/STANDARD-00000037.yaml)
- 狙い・入力・既存との差：grep -oで一致部分だけを取り出す。練習grepの行抽出から部分抽出へ進み、桁ごとに分割しないことを明示する。
- 解法の核：grep -oによる数字の連続区間の抽出。
- 難易度：初級。

<a id="note-standard-00000038"></a>

## STANDARD-00000038：割り算判定

- 問題データ：[STANDARD-00000038.yaml](../problems/v3/STANDARD-00000038.yaml)
- 狙い・入力・既存との差：剰余による判定を学ぶ基礎問題。除数0を除き、出力の大小文字を明示する。15番の素数判定より小さな数値条件を扱う。
- 解法の核：awkの剰余と条件式。
- 難易度：初級。

<a id="note-standard-00000039"></a>

## STANDARD-00000039：一度だけ現れる文字

- 問題データ：[STANDARD-00000039.yaml](../problems/v3/STANDARD-00000039.yaml)
- 狙い・入力・既存との差：全体の頻度を調べてから元の順序で抽出する。離れた重複と辞書順でない一意文字を含み、48番の連続区間と区別する。
- 解法の核：全体の文字頻度を求め、元の登場順を保持して抽出する。
- 難易度：初級〜中級。

<a id="note-standard-00000040"></a>

## STANDARD-00000040：文字の出現回数

- 問題データ：[STANDARD-00000040.yaml](../problems/v3/STANDARD-00000040.yaml)
- 狙い・入力・既存との差：文字を1行ずつにして集計する。改行をまたぐ頻度と0件を含め、33番の行単位集計と区別する。
- 解法の核：文字を行へ変換し、sortとuniq -cで集計する。
- 難易度：初級〜中級。

<a id="note-standard-00000041"></a>

## STANDARD-00000041：魔方陣の空欄

- 問題データ：[STANDARD-00000041.yaml](../problems/v3/STANDARD-00000041.yaml)
- 狙い・入力・既存との差：完全な行の合計を他の行の復元に使う。固定位置を外し、規則を問題文内で説明する。8番の数値関係を表の処理へ広げる。
- 解法の核：欠損のない行の合計から空欄を復元する。
- 難易度：初級〜中級。

<a id="note-standard-00000042"></a>

## STANDARD-00000042：桁を揃えた表

- 問題データ：[STANDARD-00000042.yaml](../problems/v3/STANDARD-00000042.yaml)
- 狙い・入力・既存との差：printfの幅と左右揃えを使い、手で空白を調整しない。41番の大きさ違いだった魔方陣から表の整形へ再設計。数値の桁数と名前の長さを変える。
- 解法の核：printfの書式指定による左右揃え。
- 難易度：初級。

<a id="note-standard-00000043"></a>

## STANDARD-00000043：拡張子を付けた名前

- 問題データ：[STANDARD-00000043.yaml](../problems/v3/STANDARD-00000043.yaml)
- 狙い・入力・既存との差：1つの入力から接尾辞の違う2つの名前を作る。35番の行複製と違い、置換の一致部分を再利用する。
- 解法の核：sedの一致部分を接尾辞を変えて再利用する。
- 難易度：初級。

<a id="note-standard-00000044"></a>

## STANDARD-00000044：文字列を含むファイル

- 問題データ：[STANDARD-00000044.yaml](../problems/v3/STANDARD-00000044.yaml)
- 狙い・入力・既存との差：findで列挙したファイルをgrepへ渡し、名前を抽出する。練習findの名前検索と違い内容を調べる。外部データの版は回帰で確認し、複数結果の順序を明示する。
- 解法の核：findからgrepへファイルを渡し、内容に一致する名前を得る。
- 難易度：初級〜中級。

<a id="note-standard-00000045"></a>

## STANDARD-00000045：模様を3倍に拡大

- 問題データ：[STANDARD-00000045.yaml](../problems/v3/STANDARD-00000045.yaml)
- 狙い・入力・既存との差：文字の複製と行の複製を組み合わせて2次元の拡大を表す。35番を発展させ、28番の座標からの生成と区別する。元の期待模様は維持した。
- 解法の核：sedで文字と行をそれぞれ複製する。
- 難易度：初級。

<a id="note-standard-00000046"></a>

## STANDARD-00000046：単位行列の生成

- 問題データ：[STANDARD-00000046.yaml](../problems/v3/STANDARD-00000046.yaml)
- 狙い・入力・既存との差：行番号と列番号の一致を出力へ変換する生成問題。28番の距離による模様と区別し、複数の行列の区切りを明示した。
- 解法の核：行と列の座標が等しいかを数字へ変換する。
- 難易度：初級。

<a id="note-standard-00000047"></a>

## STANDARD-00000047：IPアドレスの抽出

- 問題データ：[STANDARD-00000047.yaml](../problems/v3/STANDARD-00000047.yaml)
- 狙い・入力・既存との差：項目全体の形式一致を使う。37番の部分抽出とは違い、接頭辞・接尾辞を含む項目を除外する。公開入力には数値範囲だけが不正なアドレスを含めず、巨大な正規表現を要求しない。
- 解法の核：trで空白区切りの項目を行にし、grepで項目全体を判定する。
- 難易度：初級〜中級。

<a id="note-standard-00000048"></a>

## STANDARD-00000048：連続する文字の圧縮

- 問題データ：[STANDARD-00000048.yaml](../problems/v3/STANDARD-00000048.yaml)
- 狙い・入力・既存との差：uniqを全体頻度ではなく連続区間の長さに使う。離れて再登場するaを含め、40番の全体集計とsortの要否を比較できる。
- 解法の核：文字を行へ変換し、sortせずにuniq -cで連続区間を数える。
- 難易度：初級〜中級。

<a id="note-standard-00000049"></a>

## STANDARD-00000049：最長の回文部分文字列

- 問題データ：[STANDARD-00000049.yaml](../problems/v3/STANDARD-00000049.yaml)
- 狙い・入力・既存との差：中心から広げる探索を奇数長・偶数長の両方へ適用する。21番の文字列全体の判定とは異なる。末尾・同長・1文字を含む短い入力にした。
- 解法の核：awkによる奇数・偶数両方の回文の中心探索。
- 難易度：中級（アルゴリズム枠）。

<a id="note-standard-00000050"></a>

## STANDARD-00000050：数式の結果を添える

- 問題データ：[STANDARD-00000050.yaml](../problems/v3/STANDARD-00000050.yaml)
- 狙い・入力・既存との差：式をbcで計算し、pasteで元の行と結果を横に結合する。29番の折り返しと異なり、同じ行に由来する2つのデータを対応付ける。shellの動的組み立てを省く。
- 解法の核：bcへ数式を渡し、pasteで元の式に結果を添える。
- 難易度：初級〜中級。

<a id="note-standard-00000051"></a>

## STANDARD-00000051：打率ランキング

- 問題データ：[STANDARD-00000051.yaml](../problems/v3/STANDARD-00000051.yaml)
- 狙い・入力・既存との差：計算・丸めを済ませてから数値順と名前順でsortする。丸めて初めて同率になる組と、ちょうど0.0625となる組を追加。17番の入力順による同率処理との違いを明確にした。
- 解法の核：整数演算で丸め、数値降順・名前昇順のsortへ渡す。
- 難易度：中級の入口。

<a id="note-practice-awk-01"></a>

## PRACTICE-awk-01：awk 1

- 問題データ：[PRACTICE-awk-01.yaml](../problems/v3/PRACTICE-awk-01.yaml)
- 狙い・入力・既存との差：BEGINで入力なしの処理を始める。echoの文字列出力と比較する。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-awk-02"></a>

## PRACTICE-awk-02：awk 2

- 問題データ：[PRACTICE-awk-02.yaml](../problems/v3/PRACTICE-awk-02.yaml)
- 狙い・入力・既存との差：行によって列数が違ってもフィールド番号で取り出せる。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-awk-03"></a>

## PRACTICE-awk-03：awk 3

- 問題データ：[PRACTICE-awk-03.yaml](../problems/v3/PRACTICE-awk-03.yaml)
- 狙い・入力・既存との差：フィールドの並べ直し。7番の行の入れ替えと対比する。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-awk-04"></a>

## PRACTICE-awk-04：awk 4

- 問題データ：[PRACTICE-awk-04.yaml](../problems/v3/PRACTICE-awk-04.yaml)
- 狙い・入力・既存との差：NRとENDで入力全体を数える。wcとの別解比較に適する。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-awk-05"></a>

## PRACTICE-awk-05：awk 5

- 問題データ：[PRACTICE-awk-05.yaml](../problems/v3/PRACTICE-awk-05.yaml)
- 狙い・入力・既存との差：BEGINと反復。通常3番のseqと比較できるが、通常問題の中心にはしない。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-awk-06"></a>

## PRACTICE-awk-06：awk 6

- 問題データ：[PRACTICE-awk-06.yaml](../problems/v3/PRACTICE-awk-06.yaml)
- 狙い・入力・既存との差：剰余と条件分岐。0も含め、出力語を明示する。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-awk-07"></a>

## PRACTICE-awk-07：awk 7

- 問題データ：[PRACTICE-awk-07.yaml](../problems/v3/PRACTICE-awk-07.yaml)
- 狙い・入力・既存との差：1行を保持して後で出力する。3番の列交換とは異なる。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：初級。

<a id="note-practice-awk-08"></a>

## PRACTICE-awk-08：awk 8

- 問題データ：[PRACTICE-awk-08.yaml](../problems/v3/PRACTICE-awk-08.yaml)
- 狙い・入力・既存との差：値の偶奇ではなく行番号の偶奇を条件に使う。
- 解法の核：awkの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-cat-01"></a>

## PRACTICE-cat-01：cat 1

- 問題データ：[PRACTICE-cat-01.yaml](../problems/v3/PRACTICE-cat-01.yaml)
- 狙い・入力・既存との差：ファイルを標準出力へ流す最初の練習として維持する。
- 解法の核：catの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-cat-02"></a>

## PRACTICE-cat-02：cat 2

- 問題データ：[PRACTICE-cat-02.yaml](../problems/v3/PRACTICE-cat-02.yaml)
- 狙い・入力・既存との差：空行も数える-nと空行を数えない-bの違いを入力で確かめる。
- 解法の核：catの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-cat-03"></a>

## PRACTICE-cat-03：cat 3

- 問題データ：[PRACTICE-cat-03.yaml](../problems/v3/PRACTICE-cat-03.yaml)
- 狙い・入力・既存との差：見えにくい行末や空行を可視化する用途を持たせる。
- 解法の核：catの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-cat-04"></a>

## PRACTICE-cat-04：cat 4

- 問題データ：[PRACTICE-cat-04.yaml](../problems/v3/PRACTICE-cat-04.yaml)
- 狙い・入力・既存との差：複数ファイルを1つのストリームにする。連結順を明示する。
- 解法の核：catの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-echo-01"></a>

## PRACTICE-echo-01：echo 1

- 問題データ：[PRACTICE-echo-01.yaml](../problems/v3/PRACTICE-echo-01.yaml)
- 狙い・入力・既存との差：文字列出力の最初の練習として維持する。
- 解法の核：echoの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-echo-02"></a>

## PRACTICE-echo-02：echo 2

- 問題データ：[PRACTICE-echo-02.yaml](../problems/v3/PRACTICE-echo-02.yaml)
- 狙い・入力・既存との差：Bashのechoによる改行の表現。1番の1行出力と区別する。
- 解法の核：echoの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-echo-03"></a>

## PRACTICE-echo-03：echo 3

- 問題データ：[PRACTICE-echo-03.yaml](../problems/v3/PRACTICE-echo-03.yaml)
- 狙い・入力・既存との差：環境変数の展開。現在実行中のプロセス名を調べる問題とは区別する。
- 解法の核：echoの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-find-01"></a>

## PRACTICE-find-01：find 1

- 問題データ：[PRACTICE-find-01.yaml](../problems/v3/PRACTICE-find-01.yaml)
- 狙い・入力・既存との差：再帰探索と探索開始点自身も出力される性質。
- 解法の核：findの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-find-02"></a>

## PRACTICE-find-02：find 2

- 問題データ：[PRACTICE-find-02.yaml](../problems/v3/PRACTICE-find-02.yaml)
- 狙い・入力・既存との差：ファイルとディレクトリを-typeで区別する。
- 解法の核：findの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-find-03"></a>

## PRACTICE-find-03：find 3

- 問題データ：[PRACTICE-find-03.yaml](../problems/v3/PRACTICE-find-03.yaml)
- 狙い・入力・既存との差：種類と名前の条件を組み合わせる。名前は完全一致ではなく前方一致。
- 解法の核：findの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：初級。

<a id="note-practice-grep-01"></a>

## PRACTICE-grep-01：grep 1

- 問題データ：[PRACTICE-grep-01.yaml](../problems/v3/PRACTICE-grep-01.yaml)
- 狙い・入力・既存との差：-Fによる文字列検索。4番の拡張子検索と、任意の1文字を表すドットとの違いを示す。
- 解法の核：grepの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-grep-02"></a>

## PRACTICE-grep-02：grep 2

- 問題データ：[PRACTICE-grep-02.yaml](../problems/v3/PRACTICE-grep-02.yaml)
- 狙い・入力・既存との差：選択と行末一致。似た拡張子とバックアップ名を除外する。
- 解法の核：grepの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：初級。

<a id="note-practice-grep-03"></a>

## PRACTICE-grep-03：grep 3

- 問題データ：[PRACTICE-grep-03.yaml](../problems/v3/PRACTICE-grep-03.yaml)
- 狙い・入力・既存との差：-vによる除外。途中の.txtや任意の1文字を誤って除外しない。
- 解法の核：grepの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-grep-04"></a>

## PRACTICE-grep-04：grep 4

- 問題データ：[PRACTICE-grep-04.yaml](../problems/v3/PRACTICE-grep-04.yaml)
- 狙い・入力・既存との差：1番の部分一致へ行末条件を加える。ドットのエスケープも必要なデータ。
- 解法の核：grepの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：初級。

<a id="note-practice-sed-01"></a>

## PRACTICE-sed-01：sed 1

- 問題データ：[PRACTICE-sed-01.yaml](../problems/v3/PRACTICE-sed-01.yaml)
- 狙い・入力・既存との差：1行に複数ある一致をgで全置換する。
- 解法の核：sedの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-sed-02"></a>

## PRACTICE-sed-02：sed 2

- 問題データ：[PRACTICE-sed-02.yaml](../problems/v3/PRACTICE-sed-02.yaml)
- 狙い・入力・既存との差：複数の置換を組み合わせる。各規則が全一致へ適用される入力にする。
- 解法の核：sedの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-sed-03"></a>

## PRACTICE-sed-03：sed 3

- 問題データ：[PRACTICE-sed-03.yaml](../problems/v3/PRACTICE-sed-03.yaml)
- 狙い・入力・既存との差：文字集合の置換。行自体の削除と対比する。
- 解法の核：sedの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-sed-04"></a>

## PRACTICE-sed-04：sed 4

- 問題データ：[PRACTICE-sed-04.yaml](../problems/v3/PRACTICE-sed-04.yaml)
- 狙い・入力・既存との差：行全体の条件とd。数字を含むだけのfile2を残し、5番と区別する。
- 解法の核：sedの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：初級。

<a id="note-practice-sed-05"></a>

## PRACTICE-sed-05：sed 5

- 問題データ：[PRACTICE-sed-05.yaml](../problems/v3/PRACTICE-sed-05.yaml)
- 狙い・入力・既存との差：自動出力を止め、条件に一致する行だけpで出す。4番と同じ「数字の行」という曖昧な表現をなくす。
- 解法の核：sedの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-sed-06"></a>

## PRACTICE-sed-06：sed 6

- 問題データ：[PRACTICE-sed-06.yaml](../problems/v3/PRACTICE-sed-06.yaml)
- 狙い・入力・既存との差：入力の名前の形を再記述せず、行末という位置へ追加する。複数桁と数字なしを含める。
- 解法の核：sedの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-sort-01"></a>

## PRACTICE-sort-01：sort 1

- 問題データ：[PRACTICE-sort-01.yaml](../problems/v3/PRACTICE-sort-01.yaml)
- 狙い・入力・既存との差：複数桁を含めて数値順と辞書順を区別する。昇順と降順の対になる練習。
- 解法の核：sortの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-sort-02"></a>

## PRACTICE-sort-02：sort 2

- 問題データ：[PRACTICE-sort-02.yaml](../problems/v3/PRACTICE-sort-02.yaml)
- 狙い・入力・既存との差：複数桁を含めて数値順と辞書順を区別する。昇順と降順の対になる練習。
- 解法の核：sortの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-sort-03"></a>

## PRACTICE-sort-03：sort 3

- 問題データ：[PRACTICE-sort-03.yaml](../problems/v3/PRACTICE-sort-03.yaml)
- 狙い・入力・既存との差：複数桁を含めて数値順と辞書順を区別する。離れた重複の除去も組み合わせる。
- 解法の核：sortの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-uniq-01"></a>

## PRACTICE-uniq-01：uniq 1

- 問題データ：[PRACTICE-uniq-01.yaml](../problems/v3/PRACTICE-uniq-01.yaml)
- 狙い・入力・既存との差：離れた重複をsortで隣接させてからuniqを使う。
- 解法の核：uniqの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-uniq-02"></a>

## PRACTICE-uniq-02：uniq 2

- 問題データ：[PRACTICE-uniq-02.yaml](../problems/v3/PRACTICE-uniq-02.yaml)
- 狙い・入力・既存との差：sortとuniq -cによる頻度集計の基礎。通常48番の連続区間とはsortの要否が違う。
- 解法の核：uniqの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：初級。

<a id="note-practice-uniq-03"></a>

## PRACTICE-uniq-03：uniq 3

[問題データ](../problems/v3/PRACTICE-uniq-03.yaml)

初級。uniq 1・2の全体の重複除去や集計から、観測順を保った状態変化の抽出へ進む。
uniq -f 1で時刻を比較から外し、区間の先頭行には時刻を残す。awkなら直前の状態を覚える。
通常48の文字の連続数と違い、区間が始まった時刻が必要になる。途中でIDLEに戻る例で、同じ状態の再登場を区別する。

<a id="note-practice-wc-01"></a>

## PRACTICE-wc-01：wc 1

- 問題データ：[PRACTICE-wc-01.yaml](../problems/v3/PRACTICE-wc-01.yaml)
- 狙い・入力・既存との差：ファイル名を付けず数だけ出すための標準入力。
- 解法の核：wcの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-wc-02"></a>

## PRACTICE-wc-02：wc 2

- 問題データ：[PRACTICE-wc-02.yaml](../problems/v3/PRACTICE-wc-02.yaml)
- 狙い・入力・既存との差：単語数とスペースの数は違う。連続スペースとタブを含める。
- 解法の核：wcの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-wc-03"></a>

## PRACTICE-wc-03：wc 3

- 問題データ：[PRACTICE-wc-03.yaml](../problems/v3/PRACTICE-wc-03.yaml)
- 狙い・入力・既存との差：日本語を含む入力でbyte数と文字数を区別する。
- 解法の核：wcの基礎操作。具体的なオプションと参照解答は問題データを参照。
- 難易度：入門。

<a id="note-practice-wc-04"></a>

## PRACTICE-wc-04：wc 4

[問題データ](../problems/v3/PRACTICE-wc-04.yaml)

駅の案内板に必要な横幅を求める入門問題。wc 3の文字数から、タブを含む行の表示幅へ進む。
wc -L は各行の表示幅の最大値を返す。別解は expand でタブを展開し、awk で最長行を求める。
公開例の各行は12・18・16・17桁。8桁の直後のタブは次の16桁まで進む。空ファイルの幅は0とする。

<a id="note-image-00000001"></a>

## IMAGE-00000001：画像テスト

- 問題データ：[IMAGE-00000001.yaml](../problems/v3/IMAGE-00000001.yaml)
- 狙い・入力・既存との差：画像の生成、寸法、色指定の基礎。
- 解法の核：convertで描画条件をまとめて指定し、JPEGへ最後に1回だけ保存する。
- 難易度：初級。

<a id="note-image-00000002"></a>

## IMAGE-00000002：横線

- 問題データ：[IMAGE-00000002.yaml](../problems/v3/IMAGE-00000002.yaml)
- 狙い・入力・既存との差：横帯の位置と高さを端点から定める。
- 解法の核：convertで描画条件をまとめて指定し、JPEGへ最後に1回だけ保存する。
- 難易度：初級。

<a id="note-image-00000003"></a>

## IMAGE-00000003：円

- 問題データ：[IMAGE-00000003.yaml](../problems/v3/IMAGE-00000003.yaml)
- 狙い・入力・既存との差：中心と半径による円の指定。参照解答の途中のJPEG保存をなくす。
- 解法の核：convertで描画条件をまとめて指定し、JPEGへ最後に1回だけ保存する。
- 難易度：初級。

<a id="note-image-00000004"></a>

## IMAGE-00000004：市松模様

- 問題データ：[IMAGE-00000004.yaml](../problems/v3/IMAGE-00000004.yaml)
- 狙い・入力・既存との差：座標の端点を揃え、4区画の大きさを等しくする。
- 解法の核：convertで描画条件をまとめて指定し、JPEGへ最後に1回だけ保存する。
- 難易度：初級。

<a id="note-image-00000005"></a>

## IMAGE-00000005：四角の並び

- 問題データ：[IMAGE-00000005.yaml](../problems/v3/IMAGE-00000005.yaml)
- 狙い・入力・既存との差：規則的な座標列を生成して描画命令に変える。何度もJPEGに保存せず1回の描画にまとめる。
- 解法の核：convertで描画条件をまとめて指定し、JPEGへ最後に1回だけ保存する。
- 難易度：中級。

<a id="note-standard-00000053"></a>

## STANDARD-00000053：機器の最新状態

- 問題データ：[STANDARD-00000053.yaml](../problems/v3/STANDARD-00000053.yaml)
- 狙い・発見：時系列を逆から読めば、機器ごとの最後の記録を最初の出現として選べる。
- 解法の核：tac、awkの初出判定、機器名でのsort。別解は機器をキーに行を上書きする配列。
- 入力の意図：機器の交互出現、状態の再登場、記録数の違いを含む。最初の記録を残す誤答はsensorで区別する。
- 難易度・既存との差：初級〜中級。行の反転・キーの保持・出力順の3段階を考える。
  STANDARD-00000005の単一の累積状態と異なり、複数キーの最新値を選ぶ。

<a id="note-standard-00000054"></a>

## STANDARD-00000054：測定値の変化

- 問題データ：[STANDARD-00000054.yaml](../problems/v3/STANDARD-00000054.yaml)
- 狙い・発見：行を1つずらした入力を横に並べると、前後の比較を行ごとの計算へ変換できる。
- 解法の核：tailで先頭を除いた入力と元入力をpasteし、awkで差を求める。末尾の対応がない行は除く。
  別解はawkで前回値を保持するストリーム処理。
- 入力の意図：差0、負の差、負の測定値、桁数の違いを含む。差の向きと、先頭・末尾の扱いを確認する。
- 難易度・既存との差：中級の入口。プロセス置換と列の対応を前提とする。
  STANDARD-00000050の元データと計算結果の併記に対し、同じ入力の隣接行を対応させる。

<a id="note-standard-00000055"></a>

## STANDARD-00000055：公開区間の取り出し

- 問題データ：[STANDARD-00000055.yaml](../problems/v3/STANDARD-00000055.yaml)
- 狙い・発見：固定行番号を列挙せず、境界のパターンで複数行の範囲を選択できる。
- 解法の核：sedの範囲アドレスで選択し、境界行だけ除外する。別解はawkの区間内フラグ。
- 入力の意図：複数区間、本文中の空行・二重スペース、BEGIN/ENDを含む通常の文章を使う。
  境界は行全体の一致であり、単語の部分一致では本文が欠落する。
- 難易度・既存との差：初級。正規表現の行頭・行末と範囲指定を学ぶ。
  STANDARD-00000009の空行で区切ったレコードの整列に対し、空行を含む本文をマーカーで抽出する。

<a id="note-standard-00000056"></a>

## STANDARD-00000056：空欄のある連絡先

- 問題データ：[STANDARD-00000056.yaml](../problems/v3/STANDARD-00000056.yaml)
- 狙い・発見：連続する区切りも空フィールドを表す。見た目の空白ではなく表の区切りを指定する。
- 解法の核：cutによるタブ区切りの列選択。別解はFSとOFSをタブに指定したawk。
- 入力の意図：表示名中の空白、途中・末尾の空フィールドを含む。example.testの架空アドレスを使用する。
  通常のawkの空白分割では列位置が崩れる。メール空欄の出力もタブを保持し、現行judgeでも区別する。
- 難易度・既存との差：初級。PRACTICE-awk-02の空白区切りの列選択から、空欄を持つTSVへ進む。
  タブは画面上で空白として見えるため、列の意味と空欄の扱いを日英とも説明する。

<a id="note-standard-00000057"></a>

## STANDARD-00000057：拡張子別のファイル数

- 問題データ：[STANDARD-00000057.yaml](../problems/v3/STANDARD-00000057.yaml)
- 狙い・発見：元の名前を数える前に、抽出と正規化で同じ分類のキーへ揃える。
- 解法の核：sedで最後のドットまで除去し、trで小文字化、sortとuniq -cで集計して整形する。
  別解はawkで最終フィールドを小文字化して連想配列で集計する。
- 入力の意図：複数ドット、ファイル名中の空白、英字大小、離れた同種を含む。
  期待値は最終ドットで分割したキーの件数から独立に確認する。
- 難易度・既存との差：初級〜中級。抽出・正規化・集計の順序を理解する。
  STANDARD-00000043の接尾辞追加、STANDARD-00000040の文字単位の頻度集計と異なり、名前から分類キーを作る。

<a id="note-standard-00000058"></a>

## STANDARD-00000058：担当者への配布一覧

- 問題データ：[STANDARD-00000058.yaml](../problems/v3/STANDARD-00000058.yaml)
- 狙い・発見：同じキーを持つ行が両側に複数あれば、結合は対応する全組合せを作る。
- 解法の核：種類別に抽出・整列した2入力をjoinし、3つのキー順に出力する。
  別解はawkの配列で担当者・資料の組を保持し、同じチームの組合せを列挙する。
- 入力の意図：2人×2資料と2人×3資料、片側だけのチーム、順不同の行を含む。
  チームキーで重複除去すると配布先が欠落する。期待値は同じチームの直積から独立に確認する。
- 難易度・既存との差：中級。プロセス置換、結合前の整列、多対多の意味を考える。
  STANDARD-00000024の在庫・注文数量の照合に対し、キーの反復を保持することが解法の核になる。

<a id="note-standard-00000059"></a>

## STANDARD-00000059：タブの可視化

- 問題データ：[STANDARD-00000059.yaml](../problems/v3/STANDARD-00000059.yaml)
- 狙い・発見：タブの移動幅は現在位置で変わる。幅と同じ個数の>を出して変換箇所を見えるようにする。
  問題文では4文字分の区画と、[TAB]から>列への変換例を使う。
- 解法の核：awkで左端のタブ位置を調べ、次の区画までの幅を剰余で求めて>へ置換する。
  別解は1文字ずつ列位置を数え、タブの箇所で必要数の>を出す。
- 入力の意図：行頭、連続タブ、4文字直後、既存の二重スペースを含む。
  固定4個の>への置換と、expand後の全スペースを>にする誤答を区別する。
- 難易度・既存との差：初級〜中級。文字列位置、剰余、前の置換結果が次の位置に及ぼす影響を考える。
  STANDARD-00000042のフィールドごとのprintf整形と異なり、元のスペースを保持しながらタブの幅を可視化する。

<a id="note-standard-00000060"></a>

## STANDARD-00000060：同時利用数の変化

- 問題データ：[STANDARD-00000060.yaml](../problems/v3/STANDARD-00000060.yaml)
- 狙い・発見：区間の重なりを、開始+1・終了−1のイベントの累積として捉え直す。
- 解法の核：awkで時刻を0時からの分数へ変換し、配列に開始+1・終了−1を加算する。
  分単位で増減を累積し、09:00〜11:00の10分刻みの値を出力する。
  別解と独立した期待値計算では、指定した13時刻について全区間の包含を直接判定する。
- 入力の意図：順不同の区間、同時開始、同時終了、開始と終了の一致、利用のない隙間を含む。
  終了時刻を含める誤答を区別する。開始・終了記録がない時刻も含めて出力し、11:00の終端も検査する。
- 難易度・既存との差：中級。時刻の数値化、区間からイベントへの変換、同時刻の集約、半開区間を考える。
  STANDARD-00000005の入力済み増減の累積から、増減そのものを元データから作る処理へ進む。

<a id="note-regex-00000002-04"></a>

## REGEX-00000002〜04：正規表現パズル

配置は新カテゴリ`REGEX`（正規表現 / Regex）。いずれも固定の公開`input.txt`から、
条件を満たす行を元の順序で抽出する。正規表現で解くことを学習上の案内とし、
使用コマンドは強制しない。判定とデータ構成は[問題データ仕様](../problems/README.md)に従う。

| ID・仮題 | 学習・発見／入力の捉え方 | 主要機能と想定解の役割 | 難易度・前提 |
| --- | --- | --- | --- |
| REGEX-00000002 宝箱の鍵 | 候補を1文字ずつ調べず、鍵全体の形を表現する | grep -E、文字集合、回数指定、行頭・行末。色1文字＋数字3文字＋感嘆符1〜2文字を照合 | 初級。grepの行抽出を前提に、行のまま1段で処理。部分一致と全体一致を区別する |
| REGEX-00000003 壊れた信号機 | 点灯1文字ではなく、RYGまたはRGを繰り返しの単位として見る | grep -E、任意要素、グループ反復。Yの有無を?で表し、まとまりを+で反復 | 初級〜中級。宝箱の鍵の全体一致を前提に、文字とグループの反復範囲を整理する |
| REGEX-00000004 鏡の間の合言葉 | 文字の種類だけでなく、離れた位置に同じ文字がある関係を表現する | GNU grepの基本正規表現、捕捉と後方参照。2文字を記憶して逆順に照合 | 中級。全体一致を前提に捕捉を導入。基本正規表現のグループはバックスラッシュ付きの括弧で表す |

素朴な方法では文字位置の条件分岐、点灯パターンの逐次消費、左右の文字比較が必要になる。
いずれも1行を1候補としてgrepへ任せることで、条件の形を短く表現できる。
背景は架空の鍵・信号・鏡の扉であり、追加のドメイン知識は不要。

最も近い既存問題はPRACTICE-grep-02・04。入力は同じ行単位、変換も順序を保つ抽出、
主要コマンドもgrepだが、既存のファイル名の末尾照合に対し、新問は全体の文字数、
まとまりの反復、文字同士の関係を段階的に学ぶ。単語を替えただけの末尾照合にはしない。

自然な別解は順にgrep -Exによる行全体一致、`(RYG|RG)+`による選択、sed -nの後方参照による抽出。
反例は、余計な接頭辞・接尾辞と文字数違い、未完了・過剰な点灯、4文字だが回文でない候補、
回文だが5文字または数字を含む候補。同じ文字4個は有効で、期待出力に残す。
期待値は正規表現を使わない文字位置の判定・パターンの逐次消費・文字列反転で独立に検証する。

schemaのカテゴリと選択UIにREGEXを追加し、既存のtext judge・実行・DB保存経路を使用する。
legacy移行baselineは変更せず、新しいYAML・表示用白JPEG・現行manifestを追加・更新する。
検証対象は独立期待値、catalogと詳細、日英カテゴリ選択と共有URL・提出、
rootless sandboxでの参照解答・別解・誤答、および全問題回帰。



<a id="note-regex-00000001"></a>

## REGEX-00000001：例題：正規表現で行を選ぶ

- 配置：ID順のカテゴリ一覧で既存3問の前に置く。例題を1番、パズルを2〜4番とする。
- 狙い：正規表現が選択条件、grepが行を選ぶ道具であることを、実行可能な解答例で体験する。
- 入出力：単語を1行ずつ置いたinput.txtから、英大文字Aで始まる行を入力順に出力する。
  素朴な方法の先頭文字の個別比較を、行頭の印`^`と文字Aの組み合わせへ任せる。
- 想定解：`grep '^A' input.txt`。日英の問題文にあらかじめ解答例の全文を載せる。
  問題文は課題と解答例だけにする。API・画面のfieldや描画方式は変更しない。
- 別解：`sed -n '/^A/p' input.txt`。条件に合う行だけを表示する。
- 反例：CATは途中にAを含むが対象外、appleも大文字ではないので対象外。
  AppleとApricotの2行が正解。期待値は正規表現を使わずstartswithで独立確認する。
- 難易度：入門。前提となる正規表現の知識は不要。行単位・1段の処理で、先頭と途中の違いだけを扱う。
- 既存との差：PRACTICE-grep-04と同じ行抽出・grepで、末尾ではなく先頭を照合する。
  機能の新規性ではなく、解答例を先に示すカテゴリ導入として位置付ける。
  REGEX-00000002の文字集合・回数・全体一致へ進む前に、条件とコマンドの関係を例示する。
- 検証範囲：白JPEG・manifestと日英の解答例の一致、カテゴリ先頭の配置、実sandboxでの解答・別解・誤答、
  全問題回帰、日英のPC・スマートフォン幅表示と実提出・DB保存。隔離設定とlegacy baselineは維持する。

REGEX1〜4番追加時の検証済み範囲：non-Docker 783テスト、ruff、mypy
（既存のGit管理外backend_data検証資源を除外）、rootless sandboxでの参照解答・別解・誤答と全105問回帰。
使用image IDは`sha256:e97a9136ccfd337540ee80af7992d520c8720d5fc531c9b53aba2a30b2cd5301`。
専用ComposeのAPI・browser 2テストで、日英・320/1440pxの4問表示、例題の先頭配置と解答例の表示、
実提出・DB保存を確認した。既存カテゴリを含む7画面幅の選択検査も実施。実機iOS/Androidは未検証。
カテゴリ追加時のfrontend 68テストとformat・lint・typecheck・buildも成功済み。

<a id="note-regex-00000005-10"></a>

## REGEX-00000005〜10：境界・抽出・置換のパズル

共通仕様：公開input.txtを処理し、出現順・行順を保持する。5・7番は行抽出、6番は
小箱単位の抽出、8〜10番は各行の置換。問題文は日英とも課題を短く示し、解説や使用コマンドの
強制は加えない。問題文・入力・出力・参照解答の正本は各IDのv3 YAML。
単一fixture、text judge、正常終了・stderrなしの実行policyと表示用白JPEGを使う。
既存1〜4番、legacy移行baseline、sandbox設定、API・DBの処理経路は変更しない。

| ID・題名 | 狙い・入力の見方／解法の核 | 難易度・前提／既存との差 |
| --- | --- | --- |
| REGEX-00000005 呪文の聞き分け | 行内の語の前後を、行端またはスペースという条件で捉える。grep -Eの選択と位置指定で独立したopenを選ぶ | 初級。行のまま1段で抽出。REGEX-00000001の行頭だけの照合から、行内の左右の境界へ進む。grep -wの語の定義との違いも入力に含む |
| REGEX-00000006 小箱の中の宝物 | 行全体でなく小箱1個を単位にする。grep -oEと否定文字集合で区切りを越えず拾い、trで囲みを外す | 初級〜中級。抽出と囲み除去の2段。PRACTICE-grep-02の行抽出から、1行の複数箇所を順に取り出す処理へ進む。空箱は出力しない |
| REGEX-00000007 隣り合わない宝石 | 禁止される隣接ペアを見つけて列全体を除く。grep -vと基本正規表現の後方参照を組み合わせる | 初級〜中級。REGEX-00000004の固定位置の一致から、長さの異なる列のどこにでもある隣接一致へ進む。色が離れて再登場することは許す |
| REGEX-00000008 数字を封じる魔法 | 数字1文字ずつではなく連続区間を1回の置換対象にする。sed -Eで数字の反復を#へ全置換 | 初級。行のまま1段。PRACTICE-sed-03の数字削除と同じ文字集合を使うが、区間の長さにかかわらず#を1個だけ残す |
| REGEX-00000009 転送装置の配線 | 矢印の両側を捕捉し、名前を壊さず順番だけ交換する。sed -Eの置換側で捕捉を逆順に再利用する | 初級〜中級。REGEX-00000004の比較用捕捉から、出力を組み立てる捕捉へ進む。1行の複数配線を全て入れ替える |
| REGEX-00000010 繰り返された合言葉 | 同じ文字列の反復を語単位で捉え、連続区間ごとに1個残す。GNU sedの語境界、捕捉と後方参照の反復を用いる | 中級。5番の境界、4番の後方参照、8〜9番の置換を組み合わせる。STANDARD-00000048は文字単位の連続数を出すが、こちらは単語単位で重複だけ除く。離れた再登場と改行境界を保持する |

素朴な解法では、語の位置確認、小箱の開始・終了位置の走査、隣接比較、数字区間の管理、
配線の分割・再結合、直前の語の記憶が必要になる。行や部分文字列をコマンドの処理単位に合わせ、
条件や繰り返しを正規表現へ任せることを発見とする。背景は架空の呪文・小箱・宝石・魔法・装置・合言葉で、
外部dataやドメイン知識は不要。難しさは長い式ではなく、どこを一致対象にするかの整理に置く。

別解は順に、sedの条件付き行表示、awkの区切り分割による小箱抽出、sedの条件付き行削除、
基本正規表現による数字区間の置換、基本正規表現による捕捉の交換、awkで直前の語と比較する方法。
参照解答と別解・誤答は同じ実sandboxを通す統合テストで確認する。

入力の反例と独立確認：

- 5番：reopen、opened、open-doorを除く。先頭・途中・末尾のopenを含む。スペースで分割して期待値を求める。
- 6番：同じ行の複数箱、空箱、箱のない行、ハイフンを含む宝物、離れた重複を含む。文字列の分割と区切り走査で期待値を求める。貪欲な全体一致では箱の間の文字まで拾ってしまう。
- 7番：先頭・途中・末尾の同色ペア、1文字の列、離れた同色、先頭と末尾の同色を含む。隣り合う文字の直接比較で期待値を求める。
- 8番：桁数違い、先頭ゼロ、複数区間、数字なしを含む。数字か否かで連続区間を分けて期待値を求める。
- 9番：長さの異なる名前、複数配線、自己接続を含む。スペースと矢印で分割し、両側を逆順にして期待値を求める。
- 10番：3連続以上、離れた再登場、前方・後方が別の語に一致する例、前行の末語と次行の先頭の一致を含む。行ごとの単語の連続区間をまとめて期待値を求める。

検証範囲は独立期待値・JPEGのdecode・manifest、全問題sandbox回帰、
日英・PC/スマートフォン幅の実画面、API経由の実提出とDB保存。

検証済み：non-Docker 789テスト、ruff check/format、mypy（既存のGit管理外backend_dataを除外）。
上記のsandbox image IDで、正規表現1〜10番の参照解答・別解・誤答と全111問回帰が成功した。
専用ComposeのAPI・browser 2テストも成功し、日英・320/1440pxの全10問表示と実提出、
17件の提出のDB保存を確認した。新問のPC・スマートフォン画像を目視確認した。実機iOS/Androidは未検証。

<a id="note-standard-00000061"></a>

## STANDARD-00000061：エラーの前後を取り出す

- 問題データ：[STANDARD-00000061.yaml](../problems/v3/STANDARD-00000061.yaml)
- 狙い・発見：一致した行だけでなく、その前後を文脈として選び、重なる範囲を二重出力せずに扱う。
- 解法の核：grepの文脈抽出と区間区切りの抑制へ、直前行の保存・次の行の取得・重なりの統合を任せる。
  別解はawkで元の行と出力対象の行番号集合を記録し、行番号順に出力する方法。
- 入力の意図：先頭・末尾のエラー、1行を共有する文脈、離れた区間、本文中だけにERRORがある行を含める。
  ERROR_COUNTでERROR直後のスペースを確認し、同内容の別行は両方残すことで行番号と内容の重複を区別する。
  期待値は出力候補の各行から前後を調べ、どれかがERRORとスペースで始まるかを独立に判定する。
- 難易度・既存との差：初級。行抽出と行頭の正規表現が前提で、前後の範囲という1つの見方を加える。
  PRACTICE-grep-04は一致行のみを抽出する。STANDARD-00000055は開始・終了マーカー間の可変長区間から
  境界を除くが、本問は一致行を含む固定幅の区間を選び、その重なりも統合する。
- 検証済み：[独立期待値と白JPEGのdecode](../backend/tests/test_error_context_problem.py)、manifest、
  non-Docker 833テスト（Linux検証コピーで826件、Git情報を必要とする7件は読取参照を指定して分割確認）、
  Ruff check・format、mypyが成功した。
  [rootless sandbox](../backend/tests/integration/test_error_context_solutions.py)で参照解答・別解・6誤答を確認し、
  Compose経由で全112問の参照解答・判定・DB保存が成功した。
  使用した3.0.1 sandbox imageは`sha256:a9a6a25df3caf28ca3559d4279b46c79957bd63160b4921a7aefdeb201b75222`。
  新問の日英それぞれを1440px・320pxで実UIから提出し、4件の正解判定・DB保存と4画面の目視確認を完了した。
  実機iOS/Androidは未検証。

<a id="note-standard-00000062"></a>

## STANDARD-00000062：バージョン番号順に並べる

- 問題データ：[STANDARD-00000062.yaml](../problems/v3/STANDARD-00000062.yaml)
- 狙い・発見：バージョン番号を文字列全体の辞書順ではなく、左から順に比べる整数の組として捉える。
- 解法の核：sortのバージョン順に比較を任せ、元の行を保ったまま並べ替える。
  別解はピリオドで区切り、vの次から始まる第1キーと残る2キーを数値として比較する方法。
- 入力の意図：3つの位置それぞれに桁数の違いを入れ、辞書順・単一数値としての比較・逆順を区別する。
  期待値はvを除いた3整数のtupleで元の行を整列して独立に求める。sandboxの標準localeを使用する。
- 難易度・既存との差：初級。行のソートが前提で、複数の整数を含む表記の比較という1つの見方を加える。
  PRACTICE-sort-01の単一整数順、STANDARD-00000014のグループ単位の安定ソートとは異なり、
  元の表記を保持しながら整数の組を比較する。PRACTICE-findのversion_sort配下の探索とも目的が異なる。

<a id="note-standard-00000063"></a>

## STANDARD-00000063：作業の実行順を復元する

- 問題データ：[STANDARD-00000063.yaml](../problems/v3/STANDARD-00000063.yaml)
- 狙い・発見：行の並べ替えではなく、2語の組が表す前後関係から全作業の順序を復元する。
- 解法の核：tsortへ前後関係の組を渡し、作業名を一度ずつ出力する。
  別解はawkで未処理の先行作業数を記録し、その数が0の作業を選んで後続の数を減らす方法。
- 入力の意図：関係の記載順を実行順と異ならせ、全作業を結ぶ鎖と矛盾しない追加の関係を含める。
  右側だけに登場する作業も必要で、初出順・辞書順・左列だけの収集・辺の逆転を区別する。
  期待値は全6作業の720順列から9組すべてを満たすものを列挙し、一意性も独立に確認する。
- 難易度・既存との差：初級。2列を読むことが前提で、前後関係から順序を得る1つの見方を学ぶ。
  STANDARD-00000027は時刻付き接続の最早到着を求めるが、本問は時刻を持たない関係から
  全作業を並べる。文字列の大小で整列する問題とも異なる。

62・63の検証済み範囲：
2026-10-03に[独立期待値・一意性・白JPEGのdecode](../backend/tests/test_ordering_problem_data.py)、manifest、
non-Docker 837テスト（Linux検証コピーで830件、Git情報依存7件は読取参照を指定して分割確認）、
Ruff check・format、mypyが成功した。
[rootless sandbox](../backend/tests/integration/test_ordering_solutions.py)では各問の参照解答・別解・4誤答を確認し、
Compose統合6テストでは全114問の参照解答・判定・DB保存を確認した。
使用した3.0.1 sandbox imageは`sha256:a9a6a25df3caf28ca3559d4279b46c79957bd63160b4921a7aefdeb201b75222`。
2026-10-07に問題data・実装が上記検証時と同一であることを確認し、同じbuild済みimageで
新問2問を日英それぞれ1440px・320pxの実UIから提出した。
8件の正解判定・DB保存と8画面の目視確認を完了した。実機iOS/Androidは未検証。

<a id="note-practice-numfmt-01"></a>

## PRACTICE-numfmt-01：numfmt 1

[問題データ](../problems/v3/PRACTICE-numfmt-01.yaml)

初級の練習。1K と 1Ki を並べて10進と2進の倍率を読み分ける。回答例は `numfmt --from=auto` で行ごとに接尾辞を解釈する。awk でも末尾が Ki、K、それ以外の順に判定し、それぞれ 1024、1000、1 を掛けて解ける。
「sort 4」が表記を保って並べ替えるのに対し、ここでは順序と重複を保って単位をそろえる。公開例には接尾辞なし、小数、0、重複を含み、1.5Ki は 1024 + 512、1.5K は 1000 + 500 で検算できる。

<a id="note-practice-od-01"></a>

## PRACTICE-od-01：od 1

- 問題データ：[PRACTICE-od-01.yaml](../problems/v3/PRACTICE-od-01.yaml)
- 狙い・発見：文字として読める入力をUTF-8のバイト列として観察し、空白や改行も値を持つデータと捉える。
- 解法の核：odでアドレスを省略し、重複を省略せず1バイトずつ小文字16進数へ表示する。
  trはodが出力する整形用の空白だけを除く。別解はodの符号なし10進バイト値をawkで2桁の16進数へ整形する方法。
- 入力の意図：ASCII、連続する2個のスペース、2バイトのé（U+00E9）、3バイトの猫（U+732B）、2個のLFを含める。
  連続空白で重複行の省略、複数バイト文字でUnicodeコードポイントとの混同、LFで改行の削除とゼロ埋めの欠落を区別する。
  期待値はコードポイントをUTF-8のビット群へ分解して独立に求め、UTF-8エンコード結果とも照合する。
- 難易度・既存との差：初級。ファイルをコマンドへ渡すこととパイプが前提で、文字からバイトへの1つの見方を加える。
  PRACTICE-wc-03は文字数を数えるが、本問はUTF-8の各バイトの値と順序を可視化する。
  odの基本的な表示形式を学ぶ練習として配置し、判定では使用コマンドの構文を制限しない。

PRACTICE-od-01の検証済み範囲：
2026-10-07に[独立期待値・UTF-8の実byte・白JPEGのdecode](../backend/tests/test_byte_display_problem.py)、manifest、
non-Docker 839テスト（Linux検証コピーで832件、Git情報依存7件は読取参照を指定して分割確認）、
Ruff check・format、mypyが成功した。
[rootless sandbox](../backend/tests/integration/test_byte_display_solutions.py)で参照解答・別解と6誤答を確認し、
Compose統合6テストでは全115問の参照解答・判定・DB保存を確認した。
使用した3.0.1 sandbox imageは`sha256:a9a6a25df3caf28ca3559d4279b46c79957bd63160b4921a7aefdeb201b75222`。
同じbuild済みimageで新問を日英それぞれ1440px・320pxの実UIから提出し、
4件の正解判定・DB保存、入力の2個のスペースとUTF-8 byte列の保持、4画面の目視確認を完了した。
実機iOS/Androidは未検証。

<a id="note-practice-base64-01"></a>

## PRACTICE-base64-01：base64 1

- 問題データ：[PRACTICE-base64-01.yaml](../problems/v3/PRACTICE-base64-01.yaml)
- 狙い・発見：Base64の復号を学び、入力の折り返しと復号後の改行を別のものとして捉える。
  行ごとに独立した文字列ではなく、ファイル全体で1つの符号化データを構成する。
- 解法の核：base64の復号機能へファイル全体を渡す。自然な別解は標準入力から渡す方法と、
  trで折り返しのLFを除いてから復号する方法。
- 入力の意図：全4行を4文字境界以外で折り返し、行単位の復号との違いを明確にする。
  復号後はASCII、日本語、内部空行、連続する2個のスペースを含み、不要な整形を区別する。
  末尾LFも期待値に保存するが、現行judgeでは末尾LFの有無を正誤の核にしない。
  期待値は承認済みのメッセージのUTF-8 bytesを正本とし、Pythonで復号・再符号化して照合する。
- 難易度・既存との差：初級。ファイルをコマンドへ渡す基礎と、base64の復号オプションが前提。
  データの見方は全体で1つの符号化データ、組み合わせは不要、境界条件は内部空行と空白の保持。
  PRACTICE-cat-03は行の境界を表示し、PRACTICE-od-01はUTF-8のバイト値を観察するが、
  本問は符号化された表現からメッセージを復元する。base64の基礎練習として配置し、使用構文は採点しない。

PRACTICE-base64-01の検証範囲：
[非Docker検査](../backend/tests/test_base64_problem.py)で固定データ、全体復号、行単位復号の不成立、
UTF-8 bytes、空白判定、正常終了policy、白JPEGのdecode、詳細APIでのデータ保持を確認した。
2026-10-09にmanifestの再生成一致、non-Docker 853テスト、Ruff check・format、mypy、
frontendのformat・lint・typecheck・70テスト・buildが成功した。
2026-10-10にPython 3.14.4・PRのlock fileから構築した環境でnon-Docker 875テスト、
Ruff check・format、mypyが成功した。875件には初回HTTPS起動待ちの回帰14件を含む。
明示したrootless daemonで現行ソースから専用imageをbuildし、
[実sandbox検査](../backend/tests/integration/test_base64_solutions.py)の参照解答・別解・誤答7ケースを確認した。
本番配備・Compose E2E・Base64・runtime image・PostgreSQL image・sandbox toolsの統合27テストが成功し、
全116問の参照解答・判定・DB保存と、実ブラウザ提出18件のDB保存を確認した。
Base64を日英それぞれ1440px・320pxで提出した4画面を目視し、内部空行と連続空白の表示も確認した。
実機iOS/Android、Docker対象120件の一括実行、修正後のGitHub CI・本番反映は未実施。
HTTPS切断自体の原因は未確定。起動待ちの例外処理と期限・診断は
[Docker統合テスト文書](../backend/tests/integration/README.md)を参照。

<a id="note-standard-00000068"></a>

## STANDARD-00000068：ページ別の訪問者数

- 問題データ：[STANDARD-00000068.yaml](../problems/v3/STANDARD-00000068.yaml)
- 狙い・発見：アクセス回数と訪問者数を区別し、成功したページ・訪問者の組を重複除去してから集計する。
- 解法の核：awkで状態コード200のページ・訪問者を抽出し、sort -uで組を一意にする。
  cut・uniq -cでページ別に数え、sortで人数降順・同率時のページ辞書順に並べる。
  別解はawkの連想配列で組の既出判定とページ別集計を行い、sortで順位を決める方法。
- 入力の意図：時刻が異なる再訪、同じ人の複数ページ訪問、同じ組の成功と失敗、
  失敗だけのページ、同率を含む。全行の重複除去や訪問者だけの重複除去では人数が変わる。
  期待値は各ページに成功記録がある人を全行から調べ、手確認した集合の要素数と独立に照合する。
- 難易度・既存との差：中級。基本的なパイプ・列操作を前提とし、集計単位と処理順を考える。
  STANDARD-00000057の分類キーごとの件数から、複数列の組を一意にして数える処理へ進み、
  STANDARD-00000051と同様に順位と同率時の順序を明示する。使用コマンドの構文は採点しない。

STANDARD-00000068の検証範囲（2026-10-11）：
[非Docker検査](../backend/tests/test_unique_visitors_problem.py)でページ別の訪問者集合から期待値を独立に確認し、
入力の詳細API表示、白JPEG、人数・同率順序・正常終了policyを検査した。
Ruff check・format、mypy、non-Docker 885件、frontendのformat・lint・typecheck・70件・buildが成功した。
明示したrootless daemonで現行ソースのimageをbuildし、Docker全121件がskipなしで成功した（645.07秒）。
全117問の参照解答・判定・DB保存、実ブラウザ提出22件のDB保存を含む。
[実sandbox検査](../backend/tests/integration/test_unique_visitors_solutions.py)で参照解・別解の2正解と6誤答を確認した。
通常68の日英それぞれ320px・1,440pxの提出結果4画面を目視し、提出前後8枚を保存した。
sandbox imageは`sha256:9d2f1d2843c0ac5478bce6c744a23d3386f9e6ab6ebdde182c93e20727b54c9b`を使用した。
実機iOS/Androidは未確認。

CIのGo標準library指摘に対応し、Go 1.26.9でgosu・textimgを再buildしたimageでも、
統合38件が成功した（362.46秒）。全117問・ブラウザ22提出・DB更新/rollback・GIF検査を含む。
再検証のsandbox imageは`sha256:d80f7c90933952d0c32ed21e1398db0caad486febcfc6ac7573690f6d58ccbdb`。
初回の全121件一括検査と、この更新後の38件を区別する。

<a id="note-standard-00000069"></a>

## STANDARD-00000069：カテゴリ別の売上首位

- 問題データ：[STANDARD-00000069.yaml](../problems/v3/STANDARD-00000069.yaml)
- 狙い・発見：グループごとの最大値を選ぶとき、同率首位を1件に絞らずすべて残す。
- 解法の核：sortでカテゴリ・売上数値降順・商品名に整列し、awkでカテゴリの先頭値と一致する行を選ぶ。
  別解はawkで2回読み、1回目にカテゴリ別最大値を記録、2回目に該当行を選んでsortする方法。
- 入力の意図：カテゴリが交互に現れ、離れた同率首位、9・20・100、商品1件だけのカテゴリを含む。
  期待値は各商品の同カテゴリに売上が上回る商品が存在しないことを全行から調べて独立に確認する。
- 難易度・既存との差：初級〜中級。複数ソートキー、パイプ、awkの条件を前提とし、
  グループ境界と同率の扱いを考える。STANDARD-00000014の入力順を保つグループ化と異なり、
  売上順に並べて抽出する。STANDARD-00000051の打率計算と全体ランキングに対し、
  カテゴリ別の最大値と同率集合を選ぶ。提出コマンドの構文は採点しない。

STANDARD-00000069の検証範囲（2026-10-12）：
[非Docker検査](../backend/tests/test_sales_leaders_problem.py)で期待値を全商品の比較から独立に確認し、
詳細API入力・正常終了policy・白JPEGのdecodeを検査した。
Ruff check・format、mypy、non-Docker 895件が成功した。
明示したrootless daemonでDocker全122件がskipなしで成功した（662.64秒）。
全118問の参照解答・判定・DB保存と、実ブラウザ提出26件のDB保存を含む。
[実sandbox検査](../backend/tests/integration/test_sales_leaders_solutions.py)では参照解・別解の2正解と5誤答を確認した。
通常69の日英それぞれ320px・1,440pxの提出結果4画面を目視し、提出前後8枚を保存した。
sandbox imageは`sha256:d80f7c90933952d0c32ed21e1398db0caad486febcfc6ac7573690f6d58ccbdb`を使用した。
backend・runner・browserは現行ソースでbuildし、frontendはソース同一の検証済みimageへ問題dataを同期した。
実機iOS/Androidは未確認。

<a id="note-practice-sha256sum-01"></a>

## PRACTICE-sha256sum-01：sha256sum 1

- 問題データ：[PRACTICE-sha256sum-01.yaml](../problems/v3/PRACTICE-sha256sum-01.yaml)
- 狙い・発見：ファイル全体をバイト列としてハッシュ値へ変換し、内部のスペースと末尾LFも計算対象と捉える。
- 解法の核：sha256sumで計算し、cutでハッシュ値だけを抽出する。別解は標準入力経由の計算とawkによる抽出。
- 入力の意図：2行と内部スペースを持つ22 bytesで、末尾LFだけの欠落・全改行やスペースの削除を区別する。
  期待値は参照解答を使わずPythonのhashlibと.NETのSHA256で独立に求め、一致を確認した。
- 難易度・既存との差：初級。ファイル引数・パイプと列抽出が前提で、専用コマンドへ計算を任せる。
  PRACTICE-od-01の各バイトの可視化に対し、本問は全体から固定長の値を計算する。
  使用例のなかったsha256sumを扱う基礎練習とし、コマンドの構文は採点しない。

PRACTICE-sha256sum-01の検証範囲（2026-10-13）：
[非Docker検査](../backend/tests/test_sha256_problem.py)で独立期待値・入力変更の識別・詳細API・白JPEG・判定policyを検査した。
Ruff check・format、mypy、non-Docker 907件が成功した。
明示したrootless daemonでDocker全123件がskipなしで成功した（686.63秒）。
全119問の参照解答・判定・DB保存と、実ブラウザ提出30件のDB保存を含む。
[実sandbox検査](../backend/tests/integration/test_sha256_solutions.py)では参照解・別解の2正解と6誤答を確認した。
日英それぞれ320px・1,440pxの提出結果4画面を目視し、提出前後8枚を保存した。
sandbox imageは`sha256:d80f7c90933952d0c32ed21e1398db0caad486febcfc6ac7573690f6d58ccbdb`を使用した。
backend・runner・browserは現行ソースでbuildし、frontendはソース同一の検証済みimageへ問題dataを同期した。
実機iOS/Androidは未確認。

<a id="note-standard-00000064"></a>

## STANDARD-00000064：サービス一覧の変更点

- 問題データ：[STANDARD-00000064.yaml](../problems/v3/STANDARD-00000064.yaml)
- 狙い・発見：一覧の変更を件数ではなく所属で捉え、追加と削除の両方向を一度に求める。
- 解法の核：sedで変更前後を抽出し、sort -uで集合へ変換する。comm -3の2列で出自を区別し、
  awkでADD/REMOVEを付ける。commの併合順がサービス名順になる。別解はawkの2配列と名前キーのsort。
- 入力の意図：前後の記録を交互に置き、共通名cache/docsの重複数を左右で変え、削除apiと追加api2も重複させる。
  件数差や部分一致ではなく所属を比較する必要がある。期待値は各名前の前後への所属を全行から調べ、手確認した変更点と独立に照合する。
- 難易度・既存との差：初級〜中級。パイプ・列操作に加え、集合への変換とcommの列を学ぶ。
  最も近いSTANDARD-00000052は片方向の集合差であり、本問は両方向の差をラベル付きでまとめる。
  commは既存の通常13・52で検証済み別解に登場するが、参照解答への採用は初めて。コマンドの構文は採点しない。

旧ID STANDARD-00000071での検証範囲（2026-10-14）：
[非Docker検査](../backend/tests/test_service_changes_problem.py)で所属から独立に求めた期待値・重複の意図・詳細API・白JPEG・出力順を検査した。
Ruff check・format、mypy（144 source files）、non-Docker 916件が成功した。
明示したrootless daemonでDocker全124件がskipなしで成功した（715.64秒）。
全120問の参照解答・判定・DB保存と、実ブラウザ提出34件のDB保存を含む。
[実sandbox検査](../backend/tests/integration/test_service_changes_solutions.py)で参照解・配列別解の2正解と6誤答を確認した。
通常71を日英それぞれ320px・1,440pxで選択・提出し、提出結果4画面を目視、提出前後8枚を保存した。
sandbox imageは`sha256:d80f7c90933952d0c32ed21e1398db0caad486febcfc6ac7573690f6d58ccbdb`を使用した。
backend・runner・browserは現行ソースでbuildし、frontendはソース同一の検証済みimageへ問題dataを同期した。
実機iOS/Androidは未確認。

<a id="note-practice-paste-01"></a>

## PRACTICE-paste-01：paste 1

- 問題データ：[PRACTICE-paste-01.yaml](../problems/v3/PRACTICE-paste-01.yaml)
- 狙い・発見：空行も1項目と捉え、位置・順序・重複を保って縦の行を横の項目へ組み替える。
- 解法の核：paste -sの直列結合と-dの区切り指定。別解はawkで2行目以降の項目の前へカンマを出す方法。
- 入力の意図：連続する空行、離れた空行、pearの重複、辞書順ではない並びを含む。
  期待値は参照解答とは独立にPythonのCSV writerと手確認した7項目で照合する。
- 難易度・既存との差：初級。ファイル引数を前提とし、空欄と区切りを保つ1つの機能を学ぶ。
  最も近いSTANDARD-00000029は4項目ずつ折り返すが、本問は全行を1行へまとめ、連続する空欄も保持する。
  pasteは通常21・29・50・54の参照解答に登場するが、-sの直列結合は初採用。構文は採点しない。

PRACTICE-paste-01の検証範囲（2026-10-15）：
[非Docker検査](../backend/tests/test_paste_problem.py)でCSV writerによる独立期待値・7項目の配置・詳細API・白JPEGを検査した。
Ruff check・format、mypy（146 source files）、non-Docker 918件が成功した。
明示したrootless daemonでDocker全125件がskipなしで成功した（706.95秒）。
全121問の参照解答・判定・DB保存と、実ブラウザ提出38件のDB保存を含む。
[実sandbox検査](../backend/tests/integration/test_paste_solutions.py)で参照解・awk別解の2正解と6誤答を確認した。
日英それぞれ320px・1,440pxの提出結果4画面を目視し、提出前後8枚を保存した。
sandbox imageは`sha256:d80f7c90933952d0c32ed21e1398db0caad486febcfc6ac7573690f6d58ccbdb`を使用した。
backend・runner・browserは現行ソースでbuildし、frontendはソース同一の検証済みimageへ問題dataを同期した。
実機iOS/Androidは未確認。

<a id="note-practice-fold-01"></a>

## PRACTICE-fold-01：fold 1

- 問題データ：[PRACTICE-fold-01.yaml](../problems/v3/PRACTICE-fold-01.yaml)
- 狙い・発見：各行を一定幅の部分文字列へ捉え直し、元の改行と最後の短い部分を保つ。
- 解法の核：fold -w 8による幅指定。別解はawkで8文字ずつsubstrを出力する方法。
- 入力の意図：18・11・8文字の3行で端数・先頭の0・幅ちょうどを区別する。
  期待値は手確認した6部分と、参照解答を使わないPythonの正規表現分割で独立に照合する。
- 難易度・既存との差：初級。ファイル引数が前提で、組み合わせは不要。
  通常13・40・48のfold -w1による1文字単位への変換に対し、幅指定と元の行境界を学ぶ。
  通常29のpasteによる行の横並びとは変換の方向・単位が異なる。
  公開入力は英数字のため文字数と表示幅が一致する。構文は採点しない。

PRACTICE-fold-01の検証範囲（2026-10-16）：
[非Docker検査](../backend/tests/test_fold_problem.py)で独立期待値・行境界・詳細API・正常終了policy・白JPEGを確認した。
Ruff check・format、mypy（148 source files）、non-Docker 920件が成功した。
明示したrootless daemonでDocker全126件がskipなしで成功した（731.25秒）。
全122問の参照解答・判定・DB保存と、実ブラウザ42提出のDB保存を含む。
[実sandbox検査](../backend/tests/integration/test_fold_solutions.py)では参照解・awk別解、6誤答、
短い行・8文字・9文字・空行の計16ケースを確認した。
日英それぞれ320px・1,440pxの提出結果4画面を目視し、提出前後8枚を保存した。
sandbox imageは`sha256:d80f7c90933952d0c32ed21e1398db0caad486febcfc6ac7573690f6d58ccbdb`を使用した。
backend・runner・browserは現行ソースでbuildし、frontendはソース同一の検証済みimageへ問題dataを同期した。
実機iOS/Androidは未確認。

<a id="note-standard-00000065"></a>

## STANDARD-00000065：未完了の作業リスト

- 問題データ：[STANDARD-00000065.yaml](../problems/v3/STANDARD-00000065.yaml)
- 狙い・発見：元の行番号と抽出後の作業番号を区別し、抽出結果を次の道具へ渡す意味を学ぶ。
- 解法の核：sedで行頭の完全な接頭辞を選び除去し、nlで2桁のゼロ埋め連番を付ける。
  別解はawkで対象行だけカウンターを進め、substrで作業名を保つ方法。
- 入力の意図：行途中のTODO・TODO2・離れた同一作業・連続スペースを含む。
  期待値は手確認した入力2・4・6・8行目と、Pythonの接頭辞判定・列挙で独立に照合する。
- 難易度・既存との差：初級の組み合わせ問題。行頭一致とパイプが前提で、行単位のまま抽出と整形を分担する。
  PRACTICE-cat-02の全行への番号付け、PRACTICE-grep-04の抽出から、抽出後の連番へ進む。
  既存の参照解答・検証済み別解にはnlの採用例がなく、番号の書式設定を専用コマンドへ任せる。
  コマンドの構文は採点しない。

検証は[非Docker検査](../backend/tests/test_pending_tasks_problem.py)で独立期待値・詳細API・正常終了policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_pending_tasks_solutions.py)で参照解・別解・6誤答と4境界条件を扱う。
境界条件は解法の確認用であり、非公開の採点データではない。

旧ID STANDARD-00000074での検証範囲（2026-10-17）：
Ruff check・format、mypy（150 source files）、non-Docker 922件が成功した。
明示したrootless daemonで関連するDocker統合16件が成功した（復旧検査2件は環境修正後に再実行）。
全123問の参照解答・判定・DB保存と、実ブラウザ46提出のDB保存を含む。
実sandbox検査では参照解・awk別解、6誤答、対象なし・1件・10件・空の作業名の計16ケースを確認した。
日英それぞれ320px・1,440pxの提出結果4画面を目視し、提出前後8枚を保存した。
sandbox imageは`sha256:d80f7c90933952d0c32ed21e1398db0caad486febcfc6ac7573690f6d58ccbdb`を使用した。
backend・runner・browserは現行ソースでbuildし、frontendはソース同一の検証済みimageへ問題dataを同期した。
Docker全127件の一括実行と実機iOS/Androidは未実施。

<a id="note-practice-rev-01"></a>

## PRACTICE-rev-01：rev 1

- 問題データ：[PRACTICE-rev-01.yaml](../problems/v3/PRACTICE-rev-01.yaml)
- 狙い・発見：行の順序と行内の文字の順序を区別し、行ごとの文字反転を専用コマンドへ任せる。
- 解法の核：revにファイルを渡す。別解はawkで各行の末尾から1文字ずつ出す方法。
  文字位置を管理するループを自分で書かず、行単位の変換として表現できる。
- 入力の意図：英数字・記号・内部の連続スペース・空行・回文・1文字を含む。
  期待値は手確認した反転結果と、元の各文字が出力行の対称位置にあることから独立に確認する。
  空ファイル・1文字・複数行・端のスペースも別の検証fixtureで確認し、非公開の採点入力とは扱わない。
- 難易度・既存との差：初級。ファイル引数を前提とし、行内を文字列として見る1つの変換で、組み合わせは不要。
  STANDARD-00000021はrevを回文判定の一部に使う。本問は文字反転自体を学ぶ基礎練習であり、
  STANDARD-00000053のtacによる行順反転とも異なる。公開入力はASCIIで、構文は採点しない。

検証は[非Docker検査](../backend/tests/test_rev_problem.py)で独立期待値・詳細API・正常終了policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_rev_solutions.py)で参照解・別解・6誤答と4境界条件を扱う。
全問回帰と画面検査は[問題作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-standard-00000066"></a>

## STANDARD-00000066：レポート本文の取り出し

- 問題データ：[STANDARD-00000066.yaml](../problems/v3/STANDARD-00000066.yaml)
- 狙い・発見：本文の終了行を数えず、先頭・末尾からの位置で抽出範囲を表す。
- 解法の核：tail -n +3で先頭2行を除き、head -n -2で末尾2行を除く。
  別解はawkで全行数を先に調べ、2回目の読み込みで本文の範囲を選ぶ方法。
  本文の長さが変わっても、見出しと付記を順に外す同じパイプで扱える。
- 入力の意図：空行、api行の重複、連続スペースを含む8行のレポートを使う。
  期待値は参照解答を実行せず、手確認した3〜6行目とPythonの行番号表で独立に照合する。
  本文なし・1行・付記と同じ文字列・端と内部のスペースは別fixtureで確認する。
  これらは解法の確認用であり、非公開の採点入力ではない。
- 難易度・既存との差：初級の組み合わせ問題。ファイル引数とパイプを前提に、
  GNU headの末尾除外とtailの開始行指定を学ぶ。通常55はBEGIN/ENDという内容で区間を選ぶが、
  本問はファイル両端からの位置を使う。通常17の先頭3件・通常54の先頭1行除外から、
  両端を除く前処理へ進み、集計・整列・内容に基づく検索とは異なる。
  行順・空行・スペース・重複は保持し、使用コマンドの構文は採点しない。

検証は[非Docker検査](../backend/tests/test_report_body_problem.py)で独立期待値・詳細API・正常終了policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_report_body_solutions.py)で参照解・awk別解・6誤答と4境界条件を扱う。
全問回帰と日英大小画面は[問題作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-basename-01"></a>

## PRACTICE-basename-01：basename 1

- 問題データ：[PRACTICE-basename-01.yaml](../problems/v3/PRACTICE-basename-01.yaml)
- 狙い・発見：パスをディレクトリとファイル名へ分け、末尾の接尾辞だけを専用コマンドで取り除く。
- 解法の核：read -rで1行を1つのパスとして渡し、basename -s .logで名前と接尾辞を処理する。
  別解はsedによるディレクトリ部分と末尾.logの除去。入力のスペースを引数分割しない点も学ぶ。
- 入力の意図：スペース、複数のピリオド、.log.bak、.log.log、大文字の.LOG、離れた同名を含む。
  期待値は8件の手確認表とPurePosixPathによる名前の抽出から独立に照合する。
  空入力・接尾辞なし・最終改行なし・先頭ハイフンは解法検証用fixtureで確認する。
  名前そのものが.logのパスや末尾スラッシュは公開入力に含まず、検証した一般性の範囲外とする。
- 難易度・既存との差：初級。ファイル引数と行の読み込み・引用を前提とし、名前の構造を捉える練習。
  STANDARD-00000043は名前へ拡張子を付け、STANDARD-00000057は拡張子別に集計するが、
  本問はディレクトリと最後の接尾辞を除き、順序と重複を保つ。構文の使用は採点しない。

<a id="note-practice-cut-01"></a>

## PRACTICE-cut-01：cut 1

- 問題データ：[PRACTICE-cut-01.yaml](../problems/v3/PRACTICE-cut-01.yaml)
- 狙い・発見：固定位置の文字列を数値へ変換せず、離れた範囲を選んでつなげる。
- 解法の核：cut -cで1〜2文字目と4〜7文字目をまとめて指定する。
  別解はawkのsubstr。自前の分割・数値変換をせず受付番号の先頭の0を保持できる。
- 入力の意図：先頭0を含む受付番号、異なる区分で同じコード・番号になる2行、未整列の地域を使う。
  期待値は文字位置指定とは独立にハイフン区切りの意味上のfieldから確認する。
  空入力・全桁0・最大桁・重複・最終改行なしは解法検証用fixtureで確認する。
- 難易度・既存との差：初級。文字位置が1から始まることとファイル引数が前提。
  STANDARD-00000037の数のまとまりの抽出は内容のパターンを使い、
  本問は固定位置と不連続な範囲選択を扱う。単なる区切り文字の削除や数値化とは区別する。
  公開入力はASCIIで、使用コマンドの構文は採点しない。

<a id="note-standard-00000067"></a>

## STANDARD-00000067：ログを3行ずつに分割する

- 問題データ：[STANDARD-00000067.yaml](../problems/v3/STANDARD-00000067.yaml)
- 狙い・発見：ログを内容によらない行数でファイルへ分割し、名前を見出しにして再び1つの出力へ組み立てる。
- 解法の核：splitの行数指定・数字suffix・桁数指定でpart_00等を作り、順に見出しとcatを出す。
  別解はawkで行番号からグループ番号を求める方法。ファイル分割と表示の役割を分ける。
- 入力の意図：空行を3行目に置き、離れた同内容、連続スペース、最後の2行を含む8行を使う。
  期待値は手確認した行番号の3群から独立に構成する。空入力・1行・3行ちょうど・4行・
  空行とスペースは解法検証用fixtureで確認し、非公開の採点入力とは扱わない。
- 難易度・既存との差：初級の組み合わせ。ファイル引数・ループ・引用・printfが前提。
  PRACTICE-fold-01は1行を文字幅で折り返し、STANDARD-00000029は行を列へ並べる。
  本問は空行も含めて行数でファイルを分割し、番号と見出しを付けて順に出す。
  2桁番号は公開入力の3群に十分で、100群以上の仕様は扱わない。

3問の独立期待値・公開DTO・正常終了policy・白JPEGは
[非Docker検査](../backend/tests/test_new_command_problems.py)、
参照解・自然な別解・19誤答・13境界条件は
[実sandbox検査](../backend/tests/integration/test_problem_basename_cut_split_solutions.py)で確認する。
全問題回帰と日英大小画面は[問題作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-printf-01"></a>

## PRACTICE-printf-01：printf 1

- 問題データ：[PRACTICE-printf-01.yaml](../problems/v3/PRACTICE-printf-01.yaml)
- 狙い・発見：文字で書かれた改行・タブ・バックスラッシュを1回だけ復元し、printfの書式とデータを分ける。
- 解法の核：引用したinput.txtの内容を固定書式%bへ渡す。別解はBashのecho -neで、公開入力では一致するが
  -nだけの入力はoptionと誤認するため一般解として扱わない。複数段の置換による二重解釈を避ける。
- 入力の意図：%とWindows形式のpath、復元後も文字として残す\nを含む4行分の表を1行の表記にする。
  期待値は手確認した表とJSON decoderで独立照合。空入力・%・連続改行・文字の\n・最終改行なし・
  先頭ハイフンは解法検証用fixtureであり、非公開の採点入力ではない。
- 難易度・既存との差：初級〜中級。引用符とファイル読込みが前提で、入力表記を実際の文字へ捉え直す。
  PRACTICE-echo-02は固定文字列の改行だが、本問はファイルdataの解釈と書式文字列の分離を学ぶ。
  printf自体は既出でも%bの機能は未出題で、使用コマンドの構文は採点しない。

[非Docker検査](../backend/tests/test_printf_problem.py)で独立期待値・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_printf_solutions.py)で参照解・別解・5誤答・6境界条件と
echo別解の適用限界を確認する。全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-tac-01"></a>

## PRACTICE-tac-01：tac 1

- 問題データ：[PRACTICE-tac-01.yaml](../problems/v3/PRACTICE-tac-01.yaml)
- 狙い・発見：逆順にする単位を1行から複数行の記録へ変え、記録内の行順を維持する。
- 解法の核：tac -sへ改行・END・改行を区切りとして渡し、終了行を直前の記録と一緒に動かす。
  別解はawkでENDまでの本文を記録の配列へ蓄積し、逆順に出す方法。
- 入力の意図：3・2・4行の記録を使い、単純な行反転や固定長の分割と区別する。
  期待値は手確認したgamma・beta・alphaの3ブロックと、行単位のEND検出から独立に照合する。
  空入力・1記録・2記録・本文の空行とスペース・ENDの部分文字列・重複は解法検証用fixture。
  途切れた記録、ENDだけの空記録、最終ENDの改行欠落は検証した一般性の範囲外とする。
- 難易度・既存との差：初級〜中級。ファイル引数とBashのANSI-C引用を前提とし、境界から処理単位を捉える。
  STANDARD-00000053は最新状態の選別のための行反転、STANDARD-00000067は固定3行の分割、
  PRACTICE-rev-01は文字順の反転。本問は可変長の記録順だけを逆にし、集計・選別・整列を行わない。
  tacの区切り機能を学ぶ練習で、使用コマンドの構文は採点しない。

[非Docker検査](../backend/tests/test_tac_problem.py)で独立期待値・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_tac_solutions.py)で参照解・別解・5誤答・6境界条件を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-realpath-01"></a>

## PRACTICE-realpath-01：realpath 1

- 問題データ：[PRACTICE-realpath-01.yaml](../problems/v3/PRACTICE-realpath-01.yaml)
- 狙い・発見：パスを成分の列として捉え、ファイルの実体を調べずに表記を整理する。
- 解法の核：引用した1行をrealpath -msへ渡し、存在確認とsymlink展開を避けて正規化する。
  別解はawkの配列で通常の名前を積み、..で1つ戻す方法。
- 入力の意図：.・..・連続/・ルート超過と、保持する順序・重複・名前のスペースを組み合わせる。
  期待値は7パスを成分ごとに手で辿り、独立したposixpath.normpathでも照合する。
  空入力・ルート・末尾LFなし・末尾/・名前に含む点・重複・ハイフンは解法検証用fixture。
  sandbox内の専用symlinkで-mだけの実体解決と-msの字句処理を区別する。
  相対パス・改行入りの名前・空行・先頭//の特別な意味は検証した一般性の範囲外とする。
- 難易度・既存との差：初級〜中級。ファイル読込みと引用を前提とする。
  PRACTICE-basename-01はファイル名と接尾辞の切り分け、本問は絶対パス全体の成分の整理を学ぶ。
  STANDARD-00000043の接尾辞追加、STANDARD-00000057の拡張子別集計とも異なり、整列・集計しない。
  realpathの機能を学ぶ練習で、使用コマンドの構文は採点しない。

[非Docker検査](../backend/tests/test_realpath_problem.py)で独立期待値・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_realpath_solutions.py)で参照解・別解・7誤答・7境界条件と
symlinkを展開しない挙動を確認する。全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-pr-01"></a>

## PRACTICE-pr-01：pr 1

- 問題データ：[PRACTICE-pr-01.yaml](../problems/v3/PRACTICE-pr-01.yaml)
- 狙い・発見：行の一覧を上から下へ読む2列へ捉え直し、横に隣接行を並べる操作と区別する。
- 解法の核：prの段組みから見出し・切り詰め・列位置揃えを外し、区切り文字列だけを指定する。
  別解はawkで前半・後半の行番号を対応付ける方法。
- 入力の意図：9項目で左列に余りを置く規則を必要にし、項目内のスペースと離れた重複を残す。
  期待値は左右の行番号の対応を手確認し、独立した配列計算でも照合する。
  空・1項目・2項目・奇数・偶数・空行・末尾LFなし・長い項目・132行は解法検証用fixture。
  prは連続spaceの再タブ化・末尾spaceの省略と既定ページごとの段組みを行うため、
  空白列や140行全体をそのまま保持する汎用解とは扱わない。これらの適用限界も実sandboxで区別する。
- 難易度・既存との差：初級〜中級。ファイル引数と区切りの引用を前提とする。
  STANDARD-00000029はpasteで横へ4個ずつ、本問は列ごとに縦へ読む順序を学ぶ。
  PRACTICE-paste-01の1行化、STANDARD-00000042の幅を揃える整形とも異なる。
  prの機能を学ぶ固定入力の練習で、使用コマンドの構文は採点しない。

[非Docker検査](../backend/tests/test_pr_problem.py)で独立期待値・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_pr_solutions.py)で参照解・別解・8誤答・9境界条件と
空白整形・ページ長の適用限界を確認する。全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-rs-01"></a>

## PRACTICE-rs-01：rs 1

- 問題データ：[PRACTICE-rs-01.yaml](../problems/v3/PRACTICE-rs-01.yaml)
- 狙い・発見：時刻ごとの測定表を地点ごとの行へ捉え直し、列内の対応と順序を保って転置する。
- 解法の核：rsの-Tと-Cで転置と区切りを指定し、sedで各行末の区切りだけを除く。
  別解はawkの配列に列番号・行番号で要素を保存し、列を外側のloopとして出力する。
- 入力の意図：見出しを含む4行3列で、数値だけの正方形や、見出しを除く処理との差を出す。
  期待値は手で読んだ3列と独立した配列計算で確認する。空・1要素・1行・1列・重複・長方形・
  複数space・末尾LFなしは解法検査用。rs参照解がtab区切りには適合しない範囲も区別する。
- 難易度・既存との差：初級。引用・redirect・pipeを前提とする。
  STANDARD-00000011はtacとrsによる回転、本問は純粋な転置の基礎。
  STANDARD-00000029やPRACTICE-pr-01の1列からの再配置と異なり、複数列の対応を交換する。
  公開入力はspace区切りで、空欄・引用付きCSV・要素内spaceの汎用処理は扱わない。

<a id="note-standard-00000070"></a>

## STANDARD-00000070：バイト数で本文を取り出す

- 問題データ：[STANDARD-00000070.yaml](../problems/v3/STANDARD-00000070.yaml)
- 狙い・発見：長さを表す1行と本文のbyte列を区別し、同じstreamの読取り位置を引き継ぐ。
- 解法の核：ブロックへ一度redirectし、readで先頭行を読んだ残りをhead -cで指定量だけ出力する。
  別解は長さを別途読み、tailで先頭行を除いてheadへ渡す方法。
- 入力の意図：日本語・LF・ASCIIを合わせた15 UTF-8 bytesで、行途中に本文の終端を置く。
  期待値は手計算とUTF-8 byte配列から独立に求める。0 bytes、行途中、内部空行、space、
  複数byte文字、重複行、末尾LFなし等は解法検査用。judgeの末尾LF差だけを正誤の核にしない。
- 難易度・既存との差：初級〜中級。変数・引用・redirect・pipeが前提。
  STANDARD-00000066は固定行数で両端を除く。本問は入力から得たbyte数で本文を切り出す。
  PRACTICE-od-01のbyteの可視化とも異なり、取り出した本文をそのまま保持する。
  長さは妥当で本文は全て存在する入力を扱い、不正長・不足・NUL・UTF-8途中の切断は範囲外。

両問の独立期待値・公開DTO・policy・白JPEGは
[非Docker検査](../backend/tests/test_rs_and_length_prefix_problem.py)、
参照解・別解・誤答・境界条件は
[実sandbox検査](../backend/tests/integration/test_problem_rs_and_length_prefix_solutions.py)で確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-csplit-01"></a>

## PRACTICE-csplit-01：csplit 1

- 問題データ：[PRACTICE-csplit-01.yaml](../problems/v3/PRACTICE-csplit-01.yaml)
- 狙い・発見：見出しを境界に、長さが異なる複数行のまとまりをファイルへ分割する。
- 解法の核：csplitの正規表現境界と反復、空ファイル・byte数表示の抑止を使い、
  ファイル名順にwcとprintfで行数を示す。別解はawkで区間を数える方法と、見出しごとに出力先を切り替える方法。
- 入力の意図：行内の「## 」、途中の空行、区間をまたぐ本文の重複、異なる区間長を含む。
  見出しの位置1・4・9から区間長3・5・4を手で確認し、行位置の差でも独立に照合する。
  空入力、見出しのみ、連続見出し、字下げされた記号、同じ見出し名、日本語などは解法検査用。
- 難易度・既存との差：初級後半。行頭の正規表現、for、glob、redirectを前提とする。
  STANDARD-00000067の固定3行のsplitと異なり、内容が分割位置を決める。
  公開入力は先頭が見出しで最終LFがあり、前置き行・最終LF欠落・100区間以上の汎用処理は範囲外。
  使用コマンドと生成ファイル自体は採点せず、最終標準出力を判定する。

<a id="note-practice-fmt-01"></a>

## PRACTICE-fmt-01：fmt 1

- 問題データ：[PRACTICE-fmt-01.yaml](../problems/v3/PRACTICE-fmt-01.yaml)
- 狙い・発見：表示上の途中改行と段落境界を区別し、段落ごとの単語列として文章を組み直す。
- 解法の核：fmtで段落を再整形し、現在の入力が折り返されない幅を指定する。
  trでスペース・タブを半角スペース1個へ揃え、改行を保持する。
  別解はawkで空行までの単語を同じ行へ出し、空行と入力末尾で段落を閉じる方法。
- 入力の意図：途中改行、連続スペース、離れた語句の重複と複数段落を含む。
  期待値は手で確認した段落の単語列と独立した結合計算で照合する。
  空入力、連続空行、段落の重複、文末のピリオド、日本語、単語間tab、末尾LFなし等は解法検査用。
- 難易度・既存との差：初級後半。pipeと空行・空白の違いを前提とする。
  PRACTICE-fold-01の各行の分割、PRACTICE-paste-01の空行を空項目として含む全体結合と異なる。
  STANDARD-00000009は段落内部を保存して並べ替えるが、本問は段落順を保って内部を整形する。
  字下げのない短い段落を対象とし、幅を超える文章・引用や箇条書きの一般的な再整形までは扱わない。

両問の独立期待値・公開DTO・policy・白JPEGは
[非Docker検査](../backend/tests/test_csplit_and_fmt_problem.py)、
参照解・自然な別解・誤答・境界条件は
[実sandbox検査](../backend/tests/integration/test_problem_csplit_and_fmt_solutions.py)で確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-standard-00000071"></a>

## STANDARD-00000071：同じ内容のファイルをまとめる

- 問題データ：[STANDARD-00000071.yaml](../problems/v3/STANDARD-00000071.yaml)
- 狙い・発見：ファイル名の一覧を、ファイルの内容が同じかどうかで分類する。
  内容から得たhashを分類のキーへ変換し、ファイル名・拡張子と内容の違いを捉える。
- 解法の核：xargs -dで空白を含む各行を1引数としてsha256sumへ渡し、
  hash順に揃えてawkで複数件の組を出し、最後に表示順を整える。別解はcmpで内容を直接比較する。
- 入力の意図：拡張子違い・3件の一致・空白を含む名前・大文字小文字の違い・一覧外の一致ファイルを含む。
  期待値はfixtureの文字列全体をキーとする独立計算で確認する。
  空の一覧・単独・全て一致・全て異なる・空file・末尾LF差等は解法検査用とする。
- 難易度・既存との差：中級。pipe・引用・ファイルと内容の区別を前提とする。
  STANDARD-00000044は内容に特定文字列を含むfileの探索、本問は列挙したfile間の同一性による分類。
  PRACTICE-sha256sum-01の文字列digest表示から、複数fileの分類・表示順の復元へ進む。
  改番前の同番号との照合は[ID対応表](../problems/README.md#通常問題のid)と配備時点を併用する。

<a id="note-practice-date-01"></a>

## PRACTICE-date-01：date 1

[問題データ](../problems/v3/PRACTICE-date-01.yaml)

初級後半の練習。週報の日付ラベルには、その週の木曜日が属する年を使う。GNU date の `-f` で日付を順に読み、`%G-W%V-%u` で出力する。別解は xargs で各日付を date の `-d` に渡す。
「日記の並べ替え」は作業日の前後関係を扱う。ここでは12月30日が翌年の第1週に、1月1日が前年の第53週に入る例を並べ、暦年の `%Y` を使う誤答を区別する。

<a id="note-practice-dirname-01"></a>

## PRACTICE-dirname-01：dirname 1

- 問題データ：[PRACTICE-dirname-01.yaml](../problems/v3/PRACTICE-dirname-01.yaml)
- 狙い・発見：ファイルのpathを親directoryと末尾の名前へ分け、親側だけを取り出す。
- 解法の核：IFS= read -rと引用符で1行を壊さずdirnameへ渡し、入力順と重複を保持する。
  別解はawkで最後の/以降を除き、/なしとroot直下を場合分けする。
- 入力の意図：空白、/なし、root直下、深いpath、同じ親の重複、先頭./を含む。
  期待値は各行の親を手で対応付け、posixpath.dirnameでも独立に確認する。
  空の入力・先頭ハイフン・backslash・末尾LFなし等は解法検査用とする。
- 難易度・既存との差：初級。変数・引用と相対/絶対pathの基礎を前提とする。
  PRACTICE-basename-01の名前側の抽出、PRACTICE-realpath-01の正規化と異なり、親側の抽出と.・/の意味を学ぶ。
  公開入力は末尾にfile名のあるpathで、実在確認や任意のPOSIX path全体の正規化は扱わない。

両問の独立期待値・公開DTO・policy・白JPEGは
[非Docker検査](../backend/tests/test_dirname_and_duplicate_files_problem.py)、
参照解・自然な別解・誤答・境界条件は
[実sandbox検査](../backend/tests/integration/test_problem_dirname_and_duplicate_files_solutions.py)で確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-tee-01"></a>

## PRACTICE-tee-01：tee 1

- 問題データ：[PRACTICE-tee-01.yaml](../problems/v3/PRACTICE-tee-01.yaml)
- 狙い・発見：抽出した同じstreamを表示と保存へ分け、内容の確認と保存結果の行数表示をつなげる。
- 解法の核：grepでコメント行を除き、teeで表示しながら保存し、wcとprintfで件数を添える。
  別解はsedで先に保存してからcatで表示する方法で、通常のredirectとの役割の差を比べる。
- 入力の意図：行頭の#、字下げされた#、空行と離れた重複を含む。入力2・4・5・6・7・8行目を
  手で対応付け、先頭1文字の判定とLF数による独立計算で本文と6行を照合する。
  空入力、全てコメント、コメントなし、空行のみ、字下げ、日本語、最後の空行等は解法検査用。
- 難易度・既存との差：初級後半。pipe・redirect・行頭一致と行数の基礎を前提とする。
  PRACTICE-grep-01の抽出、PRACTICE-wc-01の元入力の行数、STANDARD-00000065の抽出後の連番と異なり、
  途中の内容を複製するteeの働きを学ぶ。公開入力は末尾LF付きで、任意の末尾LF欠落は扱わない。
  コマンド構文と生成file自体は採点せず、最終stdoutと実行policyを判定する。

[非Docker検査](../backend/tests/test_tee_problem.py)で独立期待値・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_tee_solutions.py)で参照解・別解・5誤答・
8境界入力、保存内容の一致とrequest間のfile分離を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-sort-04"></a>

## PRACTICE-sort-04：sort 4

- 問題データ：[PRACTICE-sort-04.yaml](../problems/v3/PRACTICE-sort-04.yaml)
- 狙い・発見：見かけの桁数や辞書順ではなく、K・M・G付きサイズを小さい順に比較する。
- 解法の核：sortの第2field指定とhuman-readable比較を組み合わせる。
  別解はawkでbyte数の比較列を作り、数値sort後にその列だけを除く。
- 入力の意図：byte・K・M・G、同一単位の桁数とfile名順を混ぜる。
  手換算したbyte数と各値より小さい要素数による順位を、期待出力と独立に照合する。
  単位ごとの非負整数は1024未満、byte数は相異なる入力に限定し、任意の非正規化表記や小数・同値の順序へ一般化しない。
- 難易度・既存との差：初級後半。field指定とsortの基礎を前提とする。
  sort 1〜3の辞書順・数値・重複除去、STANDARD-00000062のversion比較と異なり、単位を伴う比較方法を選ぶ。

[非Docker検査](../backend/tests/test_sort_h_problem.py)で独立期待値・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_sort_h_solutions.py)で参照解・別解・4誤答・
6境界入力（空・単一行・単位境界・同単位・0・末尾LFなし）の計18実行を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-split-01"></a>

## PRACTICE-split-01：split 1

- 問題データ：[PRACTICE-split-01.yaml](../problems/v3/PRACTICE-split-01.yaml)
- 狙い・発見：連続する行の切り分けと、行を複数の出力先へ巡回配分する操作の違いを学ぶ。
- 解法の核：split -n r/3で3fileへ配り、数字の接尾辞を付けて見出しと内容を順に表示する。
  別解はawkの行番号の剰余を使った配分。生成file自体やcommand構文は採点しない。
- 入力の意図：8行の1/4/7・2/5/8・3/6行目を独立対応し、空行でも番が進み、重複と行内spaceが残ることを検査する。
  空・1/2/3/6行、空行だけ、日本語・backslash・space、重複は解法の境界検査用。
- 難易度・既存との差：初級後半。fileと行・for/printf/catの基礎を前提とする。
  STANDARD-00000067のsplit -lによる連続3行分割、PRACTICE-pr-01の縦組み配置と異なり、行ごとの出力先の巡回を扱う。
  公開入力と検証対象は末尾LF付きtextであり、任意のCR/NULや末尾LF欠落には一般化しない。

<a id="note-practice-printf-02"></a>

## PRACTICE-printf-02：printf 2

- 問題データ：[PRACTICE-printf-02.yaml](../problems/v3/PRACTICE-printf-02.yaml)
- 狙い・発見：文字列そのものと、その文字列をBashの1引数として記述するための表記を区別する。
- 解法の核：IFS= read -rで行を壊さず読み、固定formatのBash組み込みprintf %qへ引用した引数を渡す。
  別解はmapfile -tで行を配列に読み、各要素を同じ形式へ変換する。
- 入力の意図：space、glob記号、$、引用符、backslash、空行、行頭spaceを含め、手で決めた文字別の引用表記と独立照合する。
  空入力・空行・端のspace・%・複数記号・日本語も検査する。出力表記を再評価して実行する検査は行わない。
- 難易度・既存との差：初級後半。変数展開の二重引用符と行入力の基礎を前提とする。
  PRACTICE-printf-01の%bによる復元、STANDARD-00000016のHTML文字変換と異なり、Bashの引数表記へ変換する。
  一般に等価な引用方法を全て採点する課題ではなく、Bash組み込み%qの表記を出力形式とする。
  制御文字やNUL・埋込みLF・末尾LFなしの一般化は検証対象外。公開出力の正誤を末尾spaceだけに依存させない。

両問の独立期待値・公開DTO・policy・白JPEGは
[非Docker検査](../backend/tests/test_split_and_printf_q_problem.py)、
参照解・自然な別解・各4誤答・境界条件とsplitのrequest間file分離は
[実sandbox検査](../backend/tests/integration/test_problem_split_and_printf_q_solutions.py)で確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-stat-01"></a>

## PRACTICE-stat-01：stat 1

- 問題データ：[PRACTICE-stat-01.yaml](../problems/v3/PRACTICE-stat-01.yaml)
- 狙い・発見：本文の文字数や行数と、file属性としてのbyteサイズを区別する。
- 解法の核：IFS= read -rで一覧のpathを壊さず読み、statの%nと%sで名前・サイズを出力する。
  別解はwc -cで内容を数えてprintfでpathを添え、metadata取得との違いを比べる。
- 入力の意図：space入りpath、日本語、複数行、末尾LFなし、離れた重複と一覧外fileを含む。
  手計算の3・10・6・11byteとUTF-8 encode長で期待値を独立照合する。空一覧・単独・順序変更等は解法検査用。
- 難易度・既存との差：初級後半。file・相対path・readと変数引用の基礎を前提とする。
  STANDARD-00000071の内容同一性による分類、PRACTICE-wc-03の文字数と異なり、参照先のmetadataを一覧順に取得する。
  空fileは現fixture schemaで表現できないため含めず、symlink・directory・path内LF/NULへ一般化しない。
  コマンド構文自体は採点しない。

[非Docker検査](../backend/tests/test_stat_problem.py)で独立期待値・公開fixture説明・DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_stat_solutions.py)で回答例・別解・4誤答・7境界の計20実行を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-standard-00000072"></a>

## STANDARD-00000072：各メモの最初の見出し

- 問題データ：[STANDARD-00000072.yaml](../problems/v3/STANDARD-00000072.yaml)
- 狙い・発見：path一覧と参照先の本文を区別し、全体の先頭ではなくfileごとの最初の一致を取り出す。
- 解法の核：xargs -dで空白入りpathを1引数へ変換し、grep -H -m1で出所付きの最初の見出しを抽出する。
  別解はfileごとにawkを呼び、最初の一致時に出力して終了する方法。
- 入力の意図：行内・字下げされた#、##、file内の複数見出し、space入りpath、入力順と同じfileの再登場、
  一覧外のfileを含む。見出し位置3・1・3とpath一覧を手で対応させ、行位置の最小値でも独立照合する。
  空一覧・単独・重複・順序変更・末尾LFなしの一覧・異なるfileの同じ見出しは解法検査用。
- 難易度・既存との差：初級後半〜中級。行頭一致・file引数・引用を前提とする。
  STANDARD-00000044の存在判定とfile名列挙、PRACTICE-grep-01の全一致行抽出から、fileごとの打切りへ進む。
  STANDARD-00000071の内容同一性による分類と異なり、順序・重複を保持して本文を抽出する。
  見出しのないfile、LF/NULや端のspaceを含む任意のpath、Markdown全構文の解析は対象外。
  コマンド構文自体は採点しない。

[非Docker検査](../backend/tests/test_first_heading_problem.py)で独立期待値・日英の全fixture説明・DTO・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_first_heading_solutions.py)で回答例・別解・7誤答・7境界の計23実行を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-cmp-01"></a>

## PRACTICE-cmp-01：cmp 1

- 問題データ：[PRACTICE-cmp-01.yaml](../problems/v3/PRACTICE-cmp-01.yaml)
- 狙い・発見：2つのtextをbyte列として比較し、文字の位置とUTF-8 byte位置の違いを捉える。
- 解法の核：cmp -lで全相違位置を列挙し、awkで位置列だけを取得する。
  別解はodで1byteを1行の数値へ変え、pasteで対応付けて異なる行番号を出す。
  cmpの相違ありは終了1だが、回答例のpipelineは最後のawkが0で終わる。
- 入力の意図：離れた3箇所の相違、日本語・LF・大小文字を含む。1行目9byte・2行目8byteと
  相違する値を手で対応させ、UTF-8 bytesの独立比較で8・14・23を照合する。
  同一・空・1byte・先頭末尾・末尾LFなし・LF自体・UTF-8内の差は解法検査用。
- 難易度・既存との差：初級後半。pipeとfield抽出を前提とする。
  STANDARD-00000071の内容同一性によるfile群の分類（別解cmp -s）から、固定2fileの相違byte位置へ進む。
  PRACTICE-od-01の単一fileのbyte表示とも異なり、対応する2列を比較する。
  長さが異なるfileやdirectory・symlinkの比較へ一般化せず、command構文自体は採点しない。

[非Docker検査](../backend/tests/test_cmp_problem.py)で独立期待値・追加fixture全文・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_cmp_solutions.py)で回答例・別解・4誤答と8境界の計22実行を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。


<a id="note-practice-join-01"></a>

## PRACTICE-join-01：join 1

- 問題データ：[PRACTICE-join-01.yaml](../problems/v3/PRACTICE-join-01.yaml)
- 狙い・発見：2つの表を行位置ではなく共通キーで対応付け、参照先がない行も残す。
- 解法の核：sortで両表を整列し、joinの-a1・-e・-oで左の行を保持しつつ名前と数量を出す。
  別解はawkの辞書参照と数値sort。空catalogもFILENAMEで区別する。
- 入力の意図：未登録D40、右側だけのE50、C20の数量12と2、表ごとの異なる順序を含む。
  公開5行を手で対応付け、Pythonの辞書参照・数値キーでも独立照合する。
- 難易度・既存との差：初級後半〜中級入口。field・sortとprocess substitutionを前提とする。
  STANDARD-00000024の不足数計算、58の直積列挙から、一意な商品一覧の参照だけへ絞った基礎。
  PRACTICE-paste-01の行位置による連結とは異なる。使用command自体は採点しない。
  空左右・未一致・完全重複・順序変更・末尾LFなし・桁違い数量は解法検査用で、
  空fixtureを公開schemaへ追加せず、名前内spaceや商品一覧の重複キーへ一般化しない。

<a id="note-practice-factor-01"></a>

## PRACTICE-factor-01：factor 1

- 問題データ：[PRACTICE-factor-01.yaml](../problems/v3/PRACTICE-factor-01.yaml)
- 狙い・発見：整数を素数の列へ変換し、重複する素因数と1の表現を読む。
- 解法の核：factorへ標準入力を接続する。別解はawkの試し割り。
- 入力の意図：合成数84・64・100、素数13、1、離れた84の重複を含む。
  手計算の積と、素数候補のべきに対する可除性から期待値を独立照合する。
- 難易度・既存との差：初級。redirectionを前提とし、素因数分解の意味は問題文で説明する。
  STANDARD-00000015の素数判定、20の全体集計、34の5乗復元へ進む前に、
  factor単独の出力を理解する練習。構文やfactor使用は採点しない。
  空入力・1・素数・べき・平方・重複・空白・末尾LFなしは解法検査用。
  巨大整数の性能、負数・0・非数字、1行に複数整数の別解へ一般化しない。

両問の独立期待値・公開DTO・policy・白JPEGは
[非Docker検査](../backend/tests/test_join_and_factor_problems.py)、
参照解・自然な別解・各5誤答・各8境界は
[実sandbox検査](../backend/tests/integration/test_problem_join_and_factor_solutions.py)で確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-chmod-01"></a>

## PRACTICE-chmod-01：chmod 1

- 問題データ：[PRACTICE-chmod-01.yaml](../problems/v3/PRACTICE-chmod-01.yaml)
- 狙い・発見：所有者・グループ・その他の権限を別の集合と捉え、追加・削除・置換を区別する。
- 解法の核：chmodで初期644と各変更を適用し、statの%03aで各時点の権限を表示する。
  別解はxargsで1行ずつshの位置引数へ渡す。同じrequest内では同じfileを更新し、requestをまたいで状態を共有しない。
- 入力の意図：u+x・g+w・o-r・g=rx・a-xで、他区分の保持と=による書込権限の消去を確認する。
  手計算644→744→764→760→750→640と、rwx集合の独立した更新モデルで期待値を照合する。
  target.txtの内容を日英で示し、fixtureの初期modeへ依存せず644へ設定する。
- 難易度・既存との差：初級後半。file・while・引用の基礎を前提とし、権限記号と8進数は問題文で説明する。
  PRACTICE-stat-01のbyteサイズの読取りと異なり、1つのfileのmetadataを順に更新する。
  STANDARD-00000005の数量累積とも異なる、区分別の集合への操作を扱う。
  空操作・単独・同じ操作の反復・順序・全消去と再追加・末尾LFなし・複数区分・その他のみは解法検査用。
  special bits・ACL・symlink・directory・再帰・不正modeには一般化せず、command使用や最終file状態自体は採点しない。

[非Docker検査](../backend/tests/test_chmod_problem.py)で独立期待値・日英の追加fixture説明・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_chmod_solutions.py)で回答例・別解・4誤答・8境界と、
request間の本文・権限分離を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-ln-01"></a>

## PRACTICE-ln-01：ln 1

- 問題データ：[PRACTICE-ln-01.yaml](../problems/v3/PRACTICE-ln-01.yaml)
- 狙い・発見：file名と実体を区別し、異なる名前が同じ内容を共有するhard linkを体験する。
- 解法の核：lnの既定hard linkを作成し、別名へ追記して元名から本文とstatの%hを読む。
  自然な別解はcp -l。通常copyでは本文が共有されず、symlinkでは元fileのlink数が増えない。
- 入力の意図：短い本文を残した追記と名前の数を観察し、上書き・copy・symlinkの違いを区別する。
  内容と名前集合を分けたモデルと手計算で、17 UTF-8 bytesの想定出力を独立照合する。
  空・単行・既存blue・空行・空白・日本語・末尾LFなしは解法検査用。
- 難易度・既存との差：初級。通常file、追記、&&を前提とし、hard linkとlink数は日英で説明する。
  PRACTICE-stat-01のサイズ読取り、tee-01の出力分岐、cmp-01の内容比較とは異なり、
  同じ実体を指す関係を新しく作る。filesystemをまたぐlinkやdirectory・symlinkの一般論へは広げない。
  command使用と最終file状態自体は採点せず、request間では本文・別名・link数を共有しない。

[非Docker検査](../backend/tests/test_ln_problem.py)で独立期待値・公開DTO・policy・白JPEG、
[実sandbox検査](../backend/tests/integration/test_problem_ln_solutions.py)で回答例・別解・3誤答・7境界、
inode共有とrequest間の分離を確認する。
全問題回帰と日英大小画面は[作成ガイド](problem-authoring.md#作成・検証の進め方)に従う。

<a id="note-practice-unexpand-01"></a>

## PRACTICE-unexpand-01：unexpand 1

- [問題データ](../problems/v3/PRACTICE-unexpand-01.yaml)。行頭のスペースだけを幅4のタブ位置に合わせて変換し、本文の字間と改行を保つ初級後半の練習。
- 回答例は `unexpand --first-only -t 4` で字下げを変換し、`cat -T` でタブを `^I` と表示する。`-t` だけでは本文中の空白も変換される。別解はawkで行頭のスペース数を数える。
- 行頭を4・8・6・2・0スペースにした。幅8、端数の消失、先頭1組だけの置換、本文を含む一括置換を区別できる。STANDARD-00000059で扱うタブの表示幅を踏まえ、ここではスペースからタブを作る。
- [問題データ検査](../backend/tests/test_unexpand_problem.py)では4で割った商と余りから想定出力を求める。[sandbox検査](../backend/tests/integration/test_problem_unexpand_solutions.py)では回答例・別解・4つの誤答・8つの境界例を確認する。対象はLF終端のASCIIテキストと空入力。採点対象は最終出力と実行結果。

<a id="note-practice-comm-01"></a>

## PRACTICE-comm-01：comm 1

[問題データ](../problems/v3/PRACTICE-comm-01.yaml)

未整列の2つの名簿を集合として扱う初級後半の練習。sort -u で各名簿を整えてから comm -12 で共通行を取り出す。別解は片方の名簿をawkの集合に登録する。
同名の重複、空白を含む名前、Ann と Anna を含め、名前全体の一致を学ぶ。通常64の変更点の抽出と異なり、両方にある名前を一度ずつ出力する。

<a id="note-standard-00000073"></a>

## STANDARD-00000073：16進ダンプから警告を取り出す

[問題データ](../problems/v3/STANDARD-00000073.yaml)

16進ダンプの折り返しと元のログの改行を区別する通常問題。tr と basenc でバイト列を復元してから sed で行頭の警告を抽出する。別解はawkで各バイトを文字に戻す。
行をまたぐ接頭辞、本文中の WARN、連続スペースを含む。od の表示練習から進み、復元したテキストを行単位で扱う中級の入口。

<a id="note-practice-test-01"></a>

## PRACTICE-test-01：test 1

[問題データ](../problems/v3/PRACTICE-test-01.yaml)

空ファイルを作り、test -e と -s の終了状態で欠落・空・データありに分ける初級後半の練習。別解ではstatの成否とサイズを使う。
空白だけのファイルは2バイト。パス内のスペースと入力順・重複を保つ。stat 1 のサイズ表示に、存在しないパスの判定が加わる。

<a id="note-standard-00000074"></a>

## STANDARD-00000074：番組台本の索引

[問題データ](../problems/v3/STANDARD-00000074.yaml)

行頭の見出しに、UTF-8ファイルを読み戻すためのバイト位置を付ける初級後半の通常問題。grep -b で開始位置を得て sed で整形する。別解はバイト単位で行長とLFを積算する。
空行、日本語、同名見出し、本文中の @@ を含む。通常70のバイト切り出し、通常72の最初の見出し抽出と区別し、全見出しを登場順に索引にする。

<a id="note-practice-cat-05"></a>

## PRACTICE-cat-05：cat 5

[問題データ](../problems/v3/PRACTICE-cat-05.yaml)

会場の進行メモを読みやすくする入門問題。cat 4のファイル連結に続き、cat -s で連続した空行だけを1行にまとめる。awkでも直前の行が空だったかを覚えて判定できる。uniqでは繰り返した「Sound check」まで消える。先頭・末尾の連続空行と、空白を含む行を境界例にする。

<a id="note-standard-00000075"></a>

## STANDARD-00000075：印刷するページを順に並べる

[問題データ](../problems/v3/STANDARD-00000075.yaml)

初級の通常問題。trで範囲の区切りを空白に変え、xargsで2引数ずつseqに渡す。通常18の単一の数列生成から進み、各範囲を入力順に展開する。awkなら両端を含むループで解ける。1ページだけの範囲、桁数の変化、前後する範囲と重複を含み、全体をソートしたり重複を取り除いたりすると印刷順が変わる。

<a id="note-practice-umask-01"></a>

## PRACTICE-umask-01：umask 1

[問題データ](../problems/v3/PRACTICE-umask-01.yaml)

初級の練習。同じマスクでも、通常ファイルとディレクトリでは作成時に要求する権限が異なる。chmod 1 で扱う作成後の変更から、作成時に除かれる権限へ進む。
回答例は umask を設定して両方を作り、stat で権限を読む。別解は、基本の権限とマスクのビット反転との論理積を8進表示する。
公開入力の 027 は所有者の権限を保ち、グループの書き込みとその他の全権限を除く。手計算でファイルは rw-r-----、ディレクトリは rwxr-x--- となる。777 は両方が 000 になり、先頭のゼロも検査できる。

<a id="note-standard-00000076"></a>

## STANDARD-00000076：両面スキャンの読み順を戻す

[問題データ](../problems/v3/STANDARD-00000076.yaml)

初級の通常問題。裏面を最後の紙からスキャンしたため、最初の表面と最後の裏面が同じ紙に対応する。
回答例は裏面を tac で逆順にし、paste の区切りを改行にして表裏を交互に出力する。awk で裏面を配列に保存し、末尾から取り出す別解もある。
「paste 1」の1列を横につなぐ練習から、2つのファイルの行を紙ごとに対応づける問題へ進む。公開例では異なるページの Notes が隣り合い、空白を含む North gate も1つの見出しとして扱う。

<a id="note-standard-00000077"></a>

## STANDARD-00000077：舞台のキューシートを復元する

[問題データ](../problems/v3/STANDARD-00000077.yaml)

折り返しを外してから番号を付ける。通常74の台本索引とは異なり、物理行の番号と指示の番号が一致しない。連続する折り返し、途中のバックスラッシュ、同じ指示の繰り返しを含む。

<a id="note-practice-truncate-01"></a>

## PRACTICE-truncate-01：truncate 1

[問題データ](../problems/v3/PRACTICE-truncate-01.yaml)

stat 1で読んだファイルサイズを、今回はtruncateで4バイトに変更する。4バイト未満の末尾に入るゼロと、ラベル中の空白を16進表示で区別する。

<a id="note-standard-00000078"></a>

## STANDARD-00000078：案内図を鏡に映す

[問題データ](../problems/v3/STANDARD-00000078.yaml)

rev 1の行反転に、trによる左右の矢印の交換を組み合わせる。位置だけを反転すると進行方向が逆になる。

<a id="note-practice-diff-01"></a>

## PRACTICE-diff-01：diff 1

[問題データ](../problems/v3/PRACTICE-diff-01.yaml)

cmp 1のバイト比較から、前後の共通行を保つ行単位の比較へ進む。Filmの再登場、行番号のずれ、追加と削除を含む。diffの終了コード1を扱う。

<a id="note-standard-00000079"></a>

## STANDARD-00000079：窓あきカードのメッセージ

[問題データ](../problems/v3/STANDARD-00000079.yaml)

盤面の回転から、同じ寸法の2枚の盤面の対応へ進む。fold・pasteで同じ位置の文字と窓を組にする。窓のない行、隣り合う窓も含む。

<a id="note-practice-grep-05"></a>

## PRACTICE-grep-05：grep 5

[問題データ](../problems/v3/PRACTICE-grep-05.yaml)

grep 1から複数の固定文字列による行全体の照合へ進む。候補の重複と実際の再放送を区別し、記号を正規表現として解釈すると誤る例を含む。

<a id="note-standard-00000080"></a>

## STANDARD-00000080：電光掲示板の表示を復元する

[問題データ](../problems/v3/STANDARD-00000080.yaml)

fold 1と異なり、入力の行をまたいで表示の段を作る。横幅を読んで空白を除き、ランプを幅ごとに分割して表示記号に変える。

<a id="note-practice-xargs-01"></a>

## PRACTICE-xargs-01：xargs 1

[問題データ](../problems/v3/PRACTICE-xargs-01.yaml)

printf 2の引用表記を読む側の練習。xargsが複数語のラベルや空の引数を区別し、printfが引数ごとに同じ書式を適用する。

<a id="note-standard-00000081"></a>

## STANDARD-00000081：録音テープの一部を録り直す

[問題データ](../problems/v3/STANDARD-00000081.yaml)

通常70のバイト範囲の読み取りから、指定位置への上書きへ進む。ddのseekとconv=notruncで録音範囲の前後を保つ。後から重ねた休符も1拍を占める。

<a id="note-standard-00000082"></a>

## STANDARD-00000082：画像IDをURL用に変換する

[問題データ](../problems/v3/STANDARD-00000082.yaml)

通常73の16進復号から、ID単位の再符号化へ進む。ゼロバイト、末尾の改行バイト、重複を保つには、バイナリを変数に入れずパイプで渡す。

<a id="note-practice-realpath-02"></a>

## PRACTICE-realpath-02：realpath 2

[問題データ](../problems/v3/PRACTICE-realpath-02.yaml)

realpath 1から、起点を指定した相対パスへ進む。親、起点自身、名前の前半だけが一致する別のディレクトリ、空白を含む名前を扱う。

<a id="note-standard-00000083"></a>

## STANDARD-00000083：照明のフェードを復元する

[問題データ](../problems/v3/STANDARD-00000083.yaml)

通常54の隣接測定値の差から、記録のない秒を区間ごとに補う問題へ進む。数値順に並べ、上昇・下降・一定の区間の境界を各1回だけ出力する。

<a id="note-standard-00000084"></a>

## STANDARD-00000084：消去キーのある入力を復元する

[問題データ](../problems/v3/STANDARD-00000084.yaml)

1文字消すと、その手前の文字が次の消去対象になる。sedで「通常文字と直後の消去キー」の対をなくなるまで消し、空の行で押された余分な消去キーをtrで取り除く。別解は入力順に文字を蓄積し、消去キーで末尾を1文字戻す。先頭での連打、空白、全消去後の空行、次の行への状態の持ち越しを検査する。
