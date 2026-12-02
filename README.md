# Software Production When Everyone Can Build

**Status:** Position paper v0.1, published for discussion (2026-12-03)
**Author:** H. Ukawa (UAG Project)
**License:** CC BY 4.0 (see `LICENSE`)

A position paper on the structural harms that advance behind the
widening of software production by AI: silo formation, reinvention of
the wheel, and operational debt. Its central claim is that only the
cost of building has fallen, while the costs of searching, verifying,
protecting, continuing, and retiring have not — and that the responses
must act on that asymmetry: make reuse cheaper than reinvention,
separate prototypes from production, register what is built
automatically, and name an owner before use widens.

## Read the paper

- Published: https://awaku7.github.io/democratized-software-production/paper/ (English),
  https://awaku7.github.io/democratized-software-production/paper/ja/ (Japanese)
- Sources in this repository:
  - `PAPER.md` — English (prevails in case of divergence)
  - `PAPER.ja.md` — Japanese

## Repository layout

- The two Markdown files above are the canonical texts.
- `tools/build_pages.py` regenerates the GitHub Pages HTML
  (`index.html`, `paper/index.html`, `paper/ja/index.html`) from them
  using only the Python standard library. Re-run it after editing the
  sources.

---

# 作れる人が増えた時代のソフトウェア生産

**文書状態:** 位置づけ論文 v0.1、議論のため公開（2026-12-03）
**著者:** H. Ukawa（UAG Project）
**ライセンス:** CC BY 4.0（`LICENSE` を参照）

AIによってソフトウェアを作れる人が広がる裏側で進む、構造的な弊害についての位置づけ論文である。扱うのは、サイロ化、車輪の再発明、運用の負債の3つ。中心の主張は、作る費用だけが下がり、探す、確かめる、守る、続ける、片付ける費用は下がっていないこと、そして対処はその非対称に働きかけるべきだということである。再利用を再発明より安くする。試作と本番を分ける。作ったものを自動で登録する。広げる前に責任者を決める。

## 論文を読む

- 公開ページ: https://awaku7.github.io/democratized-software-production/paper/ja/ （日本語）、
  https://awaku7.github.io/democratized-software-production/paper/ （英語）
- このリポジトリ内の原稿:
  - `PAPER.ja.md` — 日本語
  - `PAPER.md` — 英語（内容に相違がある場合は英語版を正とする）

## リポジトリの構成

- 正本は上記の Markdown 2ファイルである。
- `tools/build_pages.py` が、Python の標準機能だけで GitHub Pages 用の
  HTML（`index.html`、`paper/index.html`、`paper/ja/index.html`）を
  生成する。原稿を直したら再実行すること。
