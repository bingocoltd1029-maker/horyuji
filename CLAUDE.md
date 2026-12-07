# 買取大吉 法隆寺店 オリジナルLP（horyuji.bng.co.jp）

運営：株式会社Bingo（代表 吉原 涼）。買取大吉のフランチャイズ店「法隆寺店」の自社サイト。
GitHub Pages で公開。main に push すると1〜2分で https://horyuji.bng.co.jp に反映される。

## 店舗情報（NAP。この表記で統一。「102号」は入れない）
- 店名：買取大吉 法隆寺店
- 住所：奈良県生駒郡斑鳩町興留5-1-35サンメゾン法隆寺
- 電話：06-7777-6590
- 営業：10:00〜19:00・年中無休・予約不要・無料駐車場（建物裏）・半個室
- LINE：https://line.me/R/ti/p/CZCmVd4SQf
- Googleマップ：https://maps.app.goo.gl/qmBYRcdpAQeCupgSA
- Instagram：https://www.instagram.com/daikichi_horyuji
- 古物商許可番号 第62106R070875号（大阪府公安委員会）／インボイス T2120001281633

## ファイル
- index.html：LP本体（1ファイル）
- google96fb46d6bf441024.html：Googleサーチコンソールの所有権確認ファイル。消さない
- img/：写真（.jpgと.webp。ページでは.webpを使う）
- blog/：店長ブログ（自動生成。直接編集しない）
- _tools/posts.py：ブログ記事のデータ。新しい記事は POSTS の先頭に追加
- _tools/build.py：`python3 _tools/build.py` でブログページ・一覧・LPの実績/ブログ欄・参考価格ページ（/price/）・sitemap.xml を作り直す
- _tools/cats.py：品目別ページ6つ（/gold/ /jewelry/ /brand/ /watch/ /ihin/ /stamp-coin/）の中身。実績は実際の記事slugだけを入れる
- index.html のA/Bテスト：FVの問いかけ文（.ab-a / .ab-b）。?ab=A / ?ab=B で確認。結果はGA4（GA_IDを入れたら）
- _tools/price_raw.tsv：参考価格100点（カテゴリ／品名／価格／本部画像パス）。本部サイトから取得

## ブログ記事の追加手順
1. 写真を img/ に保存（位置情報を消し、長辺1400pxに縮小、.jpgと.webpの両方）
2. _tools/posts.py の POSTS 先頭に dict(slug, cat, img, alt, title, desc, body) を追加
3. `python3 _tools/build.py` を実行
4. index.html の「お買取り実績・店長ブログ」欄（各6件）は build.py が自動で更新する（AUTO:LATEST の間は手で直さない）
5. commit して main に push

## 守ること
- 買取実績・口コミ・金額は、実際にあったものだけ。作り話は書かない
- お客さんの顔・名前・住所・本人確認書類が写った写真は使わない
- 「地域No.1」「最高額」など根拠のない表現は使わない
- 口コミは原文のまま、名前はイニシャル
- 片付け・不用品：値段がつく物は買取、処分は「提携の許可業者がお引き取り」と書く
- ロゴの形・色・文字は変えない
- 文体：50〜70代女性向けに、やさしく短い文で

## AIチーム（.claude/agents/ の44人）

**社外秘のルール：このリポジトリは公開（誰でも見られる）。店に不利益になる情報（売上・経費などの数字、提示率、トーク、競合・商圏の調査、会議やレポートのログ、社外秘ファイルのURL）は、ここに書かない。Googleドライブの「法隆寺店 社外秘データ（AIチーム）」に書く。**

Claude Code で「〇〇係に頼んで」と言うと、その係が動く。
- chousa（調査）→ writer（ライター）→ checker（チェック、80点未満は書き直し）の順でリレーする
- seo（SEO）／honbu-blog（本部店長ブログ、AIOSEO86点以上）／meo（Googleマップ）
- suuji（数字・週次レポート）／sns（LINE・Instagram）／eigyou（法人営業、送信はしない）／design（LPの見た目・速度）／keiri（経理。BINGO 経営管理シートを読む）
- soukatsu（総括・部長。全係の結果をまとめて今週の優先順位を決める）／koukoku（広告・画像。チャッピーで画像を作って取り込む）
- 店頭営業：tentou（査定の見せ方・トーク）＋相方 tentou-b（お客様役）。毎日ブラッシュアップ
- 市場調査チーム3人：kyougou（競合・口コミから来店指数）／shouken（商圏・年代・資産）／saiji（催事の場所・SNSインサイト、Muse連携）。結果は社外秘データへ
- LP管理：lp-kanri（サイト全体の責任者。毎日の動作確認と、デザイン・SEO・ライターへの直しの振り分け）
- 卸部3人：oroshi-kokunai（国内の卸先）／oroshi-hanbai（オークション・販売サイト）／oroshi-sns（Web・インスタ・Xから情報を拾う）。毎日おすすめの卸先を1件（卸先に決まりはない）。結果は社外秘データへ
- Bingo開発部5人：kaihatsu-kaitori（買取の延長）／kaihatsu-hanbai（販売・EC・輸出）／kaihatsu-service（知識・サービス）／kaihatsu-chiiki（地域・暮らし）／kaihatsu-ai（AI・IT）。方向性は「Bingoに儲けさせる」一点だけ。毎月20万円の利益が出るビジネスモデルを1人1日1案（買取以外の業種もOK）。結果は社外秘データへ
- エンジニア2人：engineer-app（アプリ・画面）／engineer-ai（AI・データ・サーバー）。開発部の依頼でシステムを作り、できたものを毎朝の朝会で見せる。新しい事業のコードは公開リポジトリに置かない
- りょうさんから総括への指示は「来店数を増やす」だけ。どの係・ペアをどう動かすかは総括が決めて指示する
- 心理部門4人：shinri-kettei（決める心理・行動経済学）／shinri-anshin（信頼と不安・口コミと紹介）／shinri-kotoba（言葉と見せ方）／shinri-taimen（対面の接客）。営業に特化して人の心理を追求する。どの係も、お客様に見せるもの（トーク・チラシ・投稿・LINE・LP・口コミ返信・店頭の掲示）は、出す前に心理部門の担当に意見をもらう。本当の期限（例：金・プラチナの本日の相場）は言ってよい。押しが強いグレーな打ち手は「心理部門→りょうさん→OK」の順で、OKが出るまで使わない。うそ（うその期限・サクラ・作り話の口コミ）と、高齢者の判断力につけこむことは、OKがあってもしない
- ペア制：総括と経理以外の各係には相方（〇〇-b）がいる（心理部門は4人の中で kettei↔kotoba、anshin↔taimen が相方）。係が案を出す→相方が意見→係が直す（最大2往復）。決まらない時は両案を並べて総括かりょうさんが選ぶ
- 外に出るもの（投稿・配信・メール送信・申し込み）は、りょうさんのOKをもらってから
