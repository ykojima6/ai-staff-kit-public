# AI社員キット　｜　株式会社NEXT

**一枚のチラシから、次の一通まで。**

案内を作る人と、問い合わせに答える人が違っても、同じ約束を同じ言葉で伝えたい。少人数で営業・広報・事務を兼ねるチームのために、Claude Code と Codex で使える7席と会社専用の見本帳を用意しました。

[ZIPをダウンロード](https://github.com/ykojima6/ai-staff-kit-public/archive/refs/heads/main.zip)　[使い方ガイド](https://ykojima6.github.io/ai-staff-kit-public/manual/)　[見本10点](samples/README.md)　[導入手順](INSTALL.md)

[![ソラナミ住建の仕事10点の一覧](docs/manual/assets/book/overview.jpg)](samples/README.md)

## 一枚から始めてみる

> この過去のチラシから、色、字の強弱、口調、情報の順を読み取って。次の案内にも残す特徴を先に見せて。

個人情報や社外秘を除いてください。三枚あれば、いつも守ることと今回だけの工夫を分けられます。承認した基準を保存したら、次はこう頼みます。

> 見積もりだけでもいいですか、というお問い合わせに、案内と同じ口調で返信案を。期限も原稿と照らして。

## 見本ギャラリー

架空のリフォーム会社、ソラナミ住建が冬の内窓工事をチラシとWeb、縦動画で案内します。「見積もりだけでも？」というメールに返信し、訪問前に困りごとを聞き取ります。工事の三つの方法を比べ、選んだ案の見積書と工事後の請求書を作ります。社内では求人と機材購入の稟議が進み、定例会の議事録から担当ごとの宿題を整理します。

[チラシを開く](samples/01-flyer-campaign/output/print.pdf)　[届いた問い合わせ](samples/08-reply-email/input/inquiry.txt)　[返信を読む](samples/08-reply-email/output/reply.md)

| 番号 | 見本 | スキル | 担当 |
|---|---|---|---|
| 01 | [販促チラシ](samples/01-flyer-campaign/output/) | flyer-campaign | 販促デザイン |
| 02 | [求人チラシ](samples/02-flyer-recruit/output/) | flyer-recruit | 販促デザイン |
| 03 | [比較スライド](samples/03-slides-comparison/output/) | slides-comparison | 提案資料 |
| 04 | [サービス紹介ページ](samples/04-lp-service/output/) | lp-service | Web制作 |
| 05 | [購入の稟議](samples/05-ringi/output/) | ringi | 提案資料 |
| 06 | [聞き取り票](samples/06-hearing-sheet/output/) | hearing-sheet | 記録と事務 |
| 07 | [SNSの縦動画](samples/07-sns-vertical-video/output/) | sns-vertical-video | SNS編集 |
| 08 | [返信メール](samples/08-reply-email/output/) | reply-email | 記録と事務 |
| 09 | [担当別の宿題](samples/09-minutes-to-tasks/output/) | minutes-to-tasks | 記録と事務 |
| 10 | [見積書と請求書](samples/10-quote-invoice/output/) | quote-invoice | 記録と事務 |

[見本帳の読み方](samples/README.md)

## Macで両方に入れる

Python 3.9 以降を使います。ダウンロードしたキットのフォルダでターミナルを開き、[変更範囲](INSTALL.md)を確認して実行します。

```sh
python3 install.py
```

Claude Code と Codex でホームの AI-Staff を開きます。信頼の確認はご自身で行ってください。再実行で既存ファイルは上書きしません。`python3 install.py --remove` で専用フォルダを控えに移して解除できます。

## どの席に任せるか

「うちの部署と仕事から、手が回らないところを一つ探して」と頼めます。

| 席 | 仕事 | 使うスキル | 人が決めること |
|---|---|---|---|
| 販促デザイン（staff-design） | 期限と応募条件が一目で分かる紙面を作る | flyer-campaign、flyer-recruit、finish-check | 原稿と印刷の可否 |
| 提案資料（staff-proposal） | 選択肢の違いと費用を同じ条件で比べる | slides-comparison、ringi、proposal-slides、approval-form | 採用案と予算 |
| Web制作（staff-web） | 相談まで迷わないページを作り、スマホでも確かめる | lp-service、finish-check | 掲載範囲と受付先 |
| 記録と事務（staff-office） | 問い合わせや会議を、次に動ける文書にする | hearing-sheet、reply-email、minutes-to-tasks、quote-invoice、record、proof-count | 宛先と約束する内容 |
| 整合チェック（staff-checker） | 原資料から再計算し、日付や金額の違いを示す | proof-count、quote-invoice、flyer-campaign | 差異の扱いと確定額 |
| 調査（staff-researcher） | 比較の根拠と条件を調べ、出典と未確認点を分ける | terms-review、slides-comparison、ringi | 採用する情報 |
| SNS編集（staff-social） | 音なしでも対象と期限が伝わる縦動画を作る | sns-vertical-video、finish-check | 素材の権利と投稿先 |

公開・送信・支払い・削除は人が行います。設定だけで全操作を防げるわけではありません。大切な原本は別に保管してください。

## 任せる範囲を育てる

株式会社NEXTは、新しいモデルと新しい機能を毎日確認し、試験に通ったものだけをお知らせします。最初は下書きだけ。「作業記録を見せて」で直した点を振り返り、本人が仕事を指定した時だけ一段ずつ広げます。「新機能を確認して」で公式の更新情報を見直せます。「AI社員を最新にして」で署名を確かめ、共通の型と担当を更新します。会社の設定と見本帳は対象外です。

## 導入のお手伝い

部署ごとの仕事の整理、会社専用の見本帳づくり、最初の一件の確認まで、株式会社NEXTが有料でお手伝いします。お問い合わせは株式会社NEXTへ。

## 技術情報

開発者向けの比較試験一式（evals/review）は配布用ZIPに含まれません。

## ライセンス

[MIT License](LICENSE)　株式会社NEXT
