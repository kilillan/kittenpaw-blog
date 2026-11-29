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
  - `tested="2026-11-29 PS5（CFI-2000）で確認。方法2で直りました。"`：サムが実際に試した時だけ書く。架空の内容は書かない。
  - `updated="2026-12-05"`：内容を直した日。本文にも「追記：」を入れる。
- 著者ボックス・目次・パンくず・関連記事・構造化データは gen.py が自動で付ける。
