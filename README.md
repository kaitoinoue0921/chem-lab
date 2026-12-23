# chem-lab
高校化学・化学基礎のサイト。https://kaitoinoue0921.github.io/chem-lab/

- `chapters/<章>.html` 章ごとの見開き（覚える・理解する・解く）。**手で直さない**。`src/content/<章>.json`（中身）と `src/figs/<章>.py`（図・とびら・一言）を直して `python3 tools/build.py`
- 中身は、`atlas/`（知識ノート）、`patterns/`（型）、個人サイトの公式一覧の原稿から `python3 tools/extract.py <章> <型のファイル名> <個人サイトの場所>` で取り出す
- 見た目と動きは、理系サイト共通の `/physics-lab/lab.css`・`lab.js`（リポジトリ physics-lab）。教科の違いは `data-subject` の色と `window.LAB` だけ
- 記録（localStorage）は今までのページと同じ場所：覚えた＝`sci-sheet-v1-chemistry` の done、短問の解けた＝`chem-atlas-quiz-v1`、型の覚えた＝`chem-pat-*`。型の問題の解けただけ新しく `chem-lab:q`
- 図の確認は `python3 tools/preview.py <章> <出力先>`。画面の検査は `tests/ui.cjs`（PRで自動）。コミット文に `SHOT: 見開きのid` と書くと画像が preview-shots ブランチに出る
- `src/figs/kit.py` は physics-lab の図の部品の写し
