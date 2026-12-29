# chem-lab

## 図鑑の図と説明（atlas）

- `src/figs/<単元>.py`：図。①②③ は、下の説明と同じ番号
- `src/theory/<単元>_t.py`：短い説明・式・理由（T）と、段階を追って解く演習（X）
- `python3 tools/theory.py`：上の2つを `atlas/index.html` の項目に入れる。短問・改題・id・記録は変えない
- `python3 tools/home.py`：トップの検索データを `atlas/index.html` から作り直す。図鑑の本文を変えたら、`theory.py` の後に実行する（忘れると CI の `--check` で止まる）
- `tests/theory.cjs`：入れた項目の画面をPC幅とスマホ幅で確かめる。コミット文に `SHOT: 単元` と書くと画像が `preview-shots` ブランチに出る
