# AI社員キットの導入

## Mac で両方にまとめて入れる

旧配布元から導入済みの方は、通知先が自動では変わりません。先に下記の解除手順で控えを取り、新しく導入して、承認済みの会社情報だけを移してください。版の通知は再度有効にします。

配布元を確認して ZIP を展開し、展開先でターミナルを開きます。Python 3.9 以降が必要です。下の表の両製品の設定と、見本帳をホームの AI-Staff に置きます。全体の設定は変更しません。権限と通知の説明を読んでから本人が実行してください。

```sh
python3 install.py
```

両アプリでホームの AI-Staff を開き、内容と信頼の確認を済ませて「会社の型を作りたい」と話しかけます。再実行しても上書きしません。既存の同名フォルダはそのまま残し、導入済みなら何も変更しません。入れ直すときは両アプリで作業を閉じ、展開先で次を実行します。

```sh
python3 install.py --remove
```

専用フォルダは丸ごとホームの AI-Staff-backup- で始まる控えに移ります。表示された場所にある AI-Staff をホームの同名フォルダがない時に戻せば復元できます。控えも会社資料として管理してください。第2版からの署名更新では会社設定・見本帳は追加されません。全体を使うには別に新規導入し、承認済みの会社情報だけを移してください。

## 補足　会話で一つの製品に入れる場合

### 目的
実行環境を Claude Code（アプリの Code を含む）か Codex（アプリ・CLI）か確認し、本人専用の作業場所を作る。判別できないときは聞く。

### 必ず守ること
- 書き込む前に、既存プロジェクト外の空の専用フォルダ、該当する全ファイルと権限の効果を示し、本人の明確な了承を得る。隠しファイル、リンク、既存設定があれば上書きせず止まる。
- 配布元は https://github.com/ykojima6/ai-staff-kit-public の main。取得時のコミットを固定し、表の該当分だけを読み、自分のファイル操作で原文どおりに置く。取得や書き込みができなければ理由を伝える。コード実行、追加ソフト、本人のコマンド入力は不要。
- 専用フォルダ外の変更、信頼の代行、権限拡大、社内情報の外部送信、公開、支払い、削除は禁止。

### 置く物

末尾が / の行はフォルダ内の全階層が対象。見本10点を入力資料から完成品まで、バイナリも変換せずに複製し、配布元と各ファイルの内容を照合する。取得や照合ができなければ未完と伝え、Macでは一括導入を案内する。担当定義は7席と図の点検を行う補助役1つの計8ファイル。


| 対象 | 配布元 | 専用フォルダ内 |
|---|---|---|
| 共通 | samples/01-flyer-campaign/ | samples/01-flyer-campaign/ |
| 共通 | samples/02-flyer-recruit/ | samples/02-flyer-recruit/ |
| 共通 | samples/03-slides-comparison/ | samples/03-slides-comparison/ |
| 共通 | samples/04-lp-service/ | samples/04-lp-service/ |
| 共通 | samples/05-ringi/ | samples/05-ringi/ |
| 共通 | samples/06-hearing-sheet/ | samples/06-hearing-sheet/ |
| 共通 | samples/07-sns-vertical-video/ | samples/07-sns-vertical-video/ |
| 共通 | samples/08-reply-email/ | samples/08-reply-email/ |
| 共通 | samples/09-minutes-to-tasks/ | samples/09-minutes-to-tasks/ |
| 共通 | samples/10-quote-invoice/ | samples/10-quote-invoice/ |
| 共通 | samples/README.md | samples/README.md |
| 共通 | templates/AGENTS.md | AGENTS.md |
| 共通 | templates/CLAUDE.md | CLAUDE.md |
| 共通 | evals/{baseline.json,notice.py,release.pub} | evals/{baseline.json,notice.py,release.pub} |
| Codex | permissions/hooks.json | .codex/hooks.json |
| 共通 | 空フォルダ | records/ |
| 共通 | KIT_VERSION.txt | KIT_VERSION.txt |
| 共通 | release.json | release.json |
| 共通 | templates/standards.md | standards.md |
| 共通 | templates/trust.md | trust.md |
| Claude | skills/{approval-form,company-book,explain-flow,fictional-photo,finish-check,flyer-campaign,flyer-recruit,hearing-sheet,logo-check,lp-service,minutes-to-tasks,prevent-repeat,proof-count,proposal-slides,quote-invoice,record,reply-email,review-skills,ringi,setup,slides-comparison,sns-vertical-video,team-support,terms-review,update}/SKILL.md | .claude/skills/{approval-form,company-book,explain-flow,fictional-photo,finish-check,flyer-campaign,flyer-recruit,hearing-sheet,logo-check,lp-service,minutes-to-tasks,prevent-repeat,proof-count,proposal-slides,quote-invoice,record,reply-email,review-skills,ringi,setup,slides-comparison,sns-vertical-video,team-support,terms-review,update}/SKILL.md |
| Claude | agents/claude/{staff-checker,staff-design,staff-diagram,staff-office,staff-proposal,staff-researcher,staff-social,staff-web}.md | .claude/agents/{staff-checker,staff-design,staff-diagram,staff-office,staff-proposal,staff-researcher,staff-social,staff-web}.md |
| Claude | permissions/settings.json | .claude/settings.json |
| Codex | skills/{approval-form,company-book,explain-flow,fictional-photo,finish-check,flyer-campaign,flyer-recruit,hearing-sheet,logo-check,lp-service,minutes-to-tasks,prevent-repeat,proof-count,proposal-slides,quote-invoice,record,reply-email,review-skills,ringi,setup,slides-comparison,sns-vertical-video,team-support,terms-review,update}/SKILL.md | .agents/skills/{approval-form,company-book,explain-flow,fictional-photo,finish-check,flyer-campaign,flyer-recruit,hearing-sheet,logo-check,lp-service,minutes-to-tasks,prevent-repeat,proof-count,proposal-slides,quote-invoice,record,reply-email,review-skills,ringi,setup,slides-comparison,sns-vertical-video,team-support,terms-review,update}/SKILL.md |
| Codex | agents/codex/{staff-checker,staff-design,staff-diagram,staff-office,staff-proposal,staff-researcher,staff-social,staff-web}.toml | .codex/agents/{staff-checker,staff-design,staff-diagram,staff-office,staff-proposal,staff-researcher,staff-social,staff-web}.toml |
| Codex | permissions/config.toml | .codex/config.toml |
| Codex | permissions/staff.rules | .codex/rules/staff.rules |

## ふだんの頼み方
CLAUDE.md は AGENTS.md を参照する。両製品で同じ約束を読み、個別の手順は必要な時に開く。

| 手順 | 役割 | 頼み方 |
|---|---|---|
| proof-count | 範囲を確かめて再集計 | 未回答を除いて出席率を出して |
| prevent-repeat | 訂正と再発防止の試験 | 二重計上を次から見つけたい |
| terms-review | 契約の差分と専門家への質問 | 更新条件が変わった箇所を教えて |
| explain-flow | 例外もたどれる図 | 差し戻しを含む工程図を作って |

調査は出典、整合チェックは数値と表記、補助の図の点検は分岐と読みやすさを確かめる。[7席と仕事の型](docs/manual/team.html)

## 入力時の手順案内
両製品の UserPromptSubmit は Python 3（python3 コマンド）で依頼中の語に合う手順名と短い注意点だけを返す。入力を保存・送信せず、その都度終了する。権限は変えない。Codex ではプロジェクトの信頼確認に加え、本人が /hooks で実行内容を確認し、許可する。利用できない場合も共通の指示に従う。Windows では起動通知と署名更新は対象外。フックを実行できない環境では、配置前に説明し、本人の了承を得て Claude は settings.json の hooks 部分だけを除き、Codex は hooks.json の配置を省く。権限の設定と規則は維持する。

## 版の確認と更新
導入時に起動フックの通信先と変更範囲を示す。macOS の Python 3 と SSH署名対応の /usr/bin/ssh-keygen、shasum、cut が必要。版の自動確認は初期状態では行わない。本人が版の通知を明示的に希望した時だけ、空の通常ファイル evals/release-notices.enabled を追加する。有効にすると起動時に GitHub の main の release.json を読み、同梱公開鍵で署名を確認する。会社の情報や手元の版は送らない。新しい版ごとに evals/.notified に空の受け取り印を一つ残す。通信できなければ版の通知はしない。信頼設定や通信制限によっては手動更新のみ。アプリの許可確認は本人が行う。

「AI社員を最新にして」で update が新旧の署名付き一覧を照合する。追加分は同名のファイルがない時だけ置き、変更・廃止分は旧版と一致する共通ファイルだけを入れ替え・削除する。第2版からは共通ファイルの増減で入れ直す必要はない。戻す控えは .kit-history/ に残る。更新中は他の編集を止める。「AI社員を前の版に戻して」で、更新後の手直しも残して一つ戻せる。配布対象が異なる第1版（9スキルと2担当）や旧方式（コミットIDだけ）の利用者には、新しい空フォルダへ導入して会社の内容を移すよう案内する。古いフックは自動で変更しない。

| 更新するもの | 導入先 |
|---|---|
| 署名付き一覧の共通スキル・参照文書・担当 | 導入製品のスキル（SKILL.md と references/ 直下の Markdown）と staff- で始まる担当定義 |
| 共通のモデル基準と版情報 | evals/baseline.json、KIT_VERSION.txt、release.json |
| 更新しないもの | AGENTS.md、CLAUDE.md、records/、standards.md、trust.md、自作スキル、設定・規則・フック、notice.py、release.pub、その他一覧外の全ファイル |

## 新機能の確認
株式会社NEXTは、新しいモデルと新しい機能を毎日確認し、試験に通ったものだけをお知らせします。会社で利用するかは、対象プランや費用、権限を確認してからご自身で決めてください。

## モデル変更の通知
配置前に、開始時に動くコマンドと evals/notice.py を見せる。専用フォルダ直下で開始し、基準と異なるモデル名ごとに一度だけ知らせる。Claude Codeでは起動時、Codex CLIではフックを確認・許可した上で最初の入力を送った時に表示を確認した。製品とモデル名のハッシュを使った空ファイルが evals/.notified に残る。会話は保存せず、試験は起動しない。
macOSのシェルとPython 3、Codexではshasumとcutが必要。信頼確認は本人が行い、Codexでは /hooks でも内容を確認する。モデル名が取れない、実行環境がない、フックを許可しない場合は通知を当てにせず、手動で「AI社員を見直す」と依頼できる。開発者向けの比較試験は配布用ZIPだけでは実行できません。

## 完了条件
波括弧内の各名を展開し、配置と内容を読み戻して照合済み。本人に専用フォルダを開き直すことと信頼確認の必要性を伝え、動作未確認の点を区別したうえで、配置先の AGENTS.md と setup を直接読んで聞き取りを始めている。
