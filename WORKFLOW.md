# 新しい動画を出すときの手順

1. Metricoolに予約投稿したら、同じ日に `posts.py` へ記事を追加する
   （冒頭に広告表記、結論ボックス、手順、Amazonアフィリエイトリンク tag=kittenpaw-22）。
2. `videos.py` の `PENDING` に「記事スラッグ: Metricool投稿のuuid」を追加。
3. `python3 gen.py && rm -rf docs && cp -r site docs` → commit → push。
4. 動画が公開されたら、Metricool の publicUrl から動画IDを取り、
   `PENDING` から `VIDEOS` に移して再生成・push（毎日の自動チェックが行う）。

# 記事の見た目・信頼性（2026-11-29 追加）

- `python3 gen.py` が記事ごとのオリジナル画像を `site/img/` に自動生成する（`imgs.py`、rsvg-convert と ImageMagick が必要）。
  - アイキャッチ（`<slug>.webp`、SNS用 `<slug>.jpg`）：カテゴリごとにテーマを変え、記事ごとに色・配置を少しずつ変える。
  - 図解（`<slug>-steps.webp`）：本文の手順リスト（なければ見出し）から自動で作る。
  - 新しい記事は `imgs.py` の `LABELS` に「大きい文字・サブ見出し」を追加するときれいになる（なくても自動で作る）。
  - ゲームや製品の公式ロゴ・キャラクター・スクリーンショットは使わない。
- 記事データ（`posts.py`）に任意で追加できる項目：
  - `tested="2026-11-29 PS5（CFI-2000）で確認。方法2で直りました。"`：運営者が実際に試した時だけ書く。架空の内容は書かない。
  - `updated="2026-12-05"`：内容を直した日。本文にも「追記：」を入れる。
- 著者ボックス・目次・パンくず・関連記事・構造化データは gen.py が自動で付ける。
- 著者名は「Kitten Paw」。運営者の本名はサイトにもリポジトリにも書かない。
- このスタイル（アイキャッチ・図解・著者ボックス・目次・関連記事）は今後のすべての記事で使う。

# 検索に載りやすくするためのルール（2026-12-01 追加）

- アフィリエイトの枠は本文の後だけ。本文より上には置かない（gen.py が自動で配置）。
- 記事は動画がなくても役立つ内容にする：エラー文、番号つきの手順、直らない時の次の手、「よくある質問」。
- 記事を直したら `updated="YYYY-MM-DD"` を付ける。サイトマップの lastmod に反映される。
- 動画がある記事には VideoObject の構造化データが自動で付く。
- 同じ型の記事を量産しない。見出しの構成や切り口を記事ごとに変える。
- エラーコード・エラー文の記事（2026-12-08 追加）：正確なエラーコード（例：CE-108255-1、0xc000007b）か、画面に出るエラー文そのままを、タイトル・desc・summary（結論ボックス）の最初の文に必ず入れる。summary は「CE-xxxxxx-xが出たら、まず…」のようにコードから書き始める。
- Error-code posts, English too (added 2026-12-08): the exact error code or on-screen error message must appear in the title, the desc and the first sentence of the summary, e.g. "Quick fix for error 0xc000007b: ...".

# English guides for Top5tech (2026-12-05 added)

- Every Top5tech Short gets one English post at https://kittenpawtutorials.com/en/SLUG/ .
- Kitten Paw English long-form videos also get an EN_POSTS entry: add `long=True` to it so the embed renders 16:9 with a normal watch link (Top5tech Shorts leave it out and render 9:16).
- When a post has a video, it replaces the header image at the top of the article, under a one-line "Prefer to watch?" cue, to raise the play rate.
- Add it to `EN_POSTS` in `posts_en.py` (slug, cat, date, title, desc, summary, body, items, and `yt` = YouTube ID once published). `gen_en.py` builds `/en/`, its header images (`img/en/`) and adds the pages to the sitemap; `gen.py` calls it automatically.
- English only, amazon.com links with tag=kittenpaw23-20 (helper `s()` in posts_en.py). Never put Japanese chrome or amazon.co.jp links on /en/ pages.
- Content: every menu path verified against the official support page, one short "why" per tip, numbered steps, model/version notes, and a "Frequently asked questions" section. Vary headings and angle between posts.
- Build: `python3 gen.py && rm -rf docs && cp -r site docs && rm -rf site`, then commit and push to main.
