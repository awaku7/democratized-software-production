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

A companion essay, **What New Builders Need to Build Well**, treats
the other side of the same change: what young and non-professional
builders — including independent developers outside organizations —
need in order to build well: a minimum understanding of how systems
work, the habit of verifying, and experience of failure accumulated
cheaply, with AI used as a teacher and a reviewer, not only as a
builder.

A third essay, **Choosing and Trusting Software When Everyone Can
Build**, treats the side of users and society: when anyone can
publish, appearance no longer grounds trust; the grounds are evidence
that costs money, time, or effort, together with registration,
reputation, and verification — and,
above all, widening the range in which trust is unnecessary, through
small authority, separated data, and the ability to leave.

A fourth essay, **A Work Is Not a Service**, treats the act of
publishing, on the boundary between builders and users: the costs of
building and of publishing have fallen, but the cost of continuing
has not. A work may be made and be done; a service is a promise.
Separate the names — work, prototype, service — and whoever names
something a service answers, at publication, for the data it holds,
its security, its testing, who answers for it, and what happens when
it ends. Written for two readers: those about to publish, and those
who already have.

## Read the essays

- First essay: https://awaku7.github.io/democratized-software-production/paper/ (English),
  https://awaku7.github.io/democratized-software-production/paper/ja/ (Japanese)
- Second essay: https://awaku7.github.io/democratized-software-production/building-well/ (English),
  https://awaku7.github.io/democratized-software-production/building-well/ja/ (Japanese)
- Third essay: https://awaku7.github.io/democratized-software-production/choosing-and-trusting/ (English),
  https://awaku7.github.io/democratized-software-production/choosing-and-trusting/ja/ (Japanese)
- Fourth essay: https://awaku7.github.io/democratized-software-production/work-or-service/ (English),
  https://awaku7.github.io/democratized-software-production/work-or-service/ja/ (Japanese)
- Sources in this repository:
  - `PAPER.md` — English (prevails in case of divergence)
  - `PAPER.ja.md` — Japanese
  - `BUILDING_WELL.md` — English (prevails in case of divergence)
  - `BUILDING_WELL.ja.md` — Japanese
  - `CHOOSING_TRUST.md` — English (prevails in case of divergence)
  - `CHOOSING_TRUST.ja.md` — Japanese
  - `WORK_OR_SERVICE.md` — English (prevails in case of divergence)
  - `WORK_OR_SERVICE.ja.md` — Japanese

## Repository layout

- The eight Markdown files above are the canonical texts.
- Figures: the Mermaid sources are in `diagrams/`; the SVG files
  committed under `work-or-service/` are rendered from them.
- `tools/build_pages.py` regenerates the GitHub Pages HTML
  (`index.html`, `paper/index.html`, `paper/ja/index.html`,
  `building-well/index.html`, `building-well/ja/index.html`,
  `choosing-and-trusting/index.html`,
  `choosing-and-trusting/ja/index.html`,
  `work-or-service/index.html`, `work-or-service/ja/index.html`)
  from them using only the
  Python standard library. Re-run it after editing the sources.

---

# 作れる人が増えた時代のソフトウェア生産

**文書状態:** 論考 v0.1、議論のため公開（2026-12-03）
**著者:** H. Ukawa（UAG Project）
**ライセンス:** CC BY 4.0（`LICENSE` を参照）

AIによってソフトウェアを作れる人が広がる裏側で進む、構造的な弊害についての論考である。扱うのは、サイロ化、車輪の再発明、運用の負債の3つ。中心の主張は、作る費用だけが下がり、探す、確かめる、守る、続ける、片付ける費用は下がっていないこと、そして対処はその非対称に働きかけるべきだということである。再利用を再発明より安くする。試作と本番を分ける。作ったものを自動で登録する。広げる前に責任者を決める。

対になる論考「作れるようになった人が、きっちり作るために」は、同じ変化のもう一方の側、作る人の側を扱う。若者や、開発を本業としない人、そして組織に属さない個人開発者が、きっちり作るために必要なもの。最低限の仕組みの理解、確かめる習慣、安く積んだ失敗の経験。そしてAIを、作らせる相手としてだけでなく、先生として、レビュアーとして使うことである。

第3論考「選ぶことと信じること」は、使う側と社会の側を扱う。誰でも公開できる時代には、見た目は信じる根拠にならない。根拠になるのは、お金や時間や手間がかかる証拠と、登録と評判と検証である。そして何より、権限を絞り、データを分け、いつでも移れる形にして、信じなくて済む範囲を広げることである。

第4論考「作品とサービスは違う」は、作る人と使う人の境目にある「公開する」という行為を扱う。作る費用も公開する費用も下がったが、続ける費用は下がっていない。作品は作って終わってよいが、サービスは使う人との約束である。名乗りを作品・試作・サービスに分け、サービスと名乗るなら、預かるデータ、セキュリティ、テスト、責任者、やめるときの扱いに答えて公開する。これから公開する人と、すでに公開した人の、両方に向けて書いた。

## 論考を読む

- 第1論考: https://awaku7.github.io/democratized-software-production/paper/ja/ （日本語）、
  https://awaku7.github.io/democratized-software-production/paper/ （英語）
- 第2論考: https://awaku7.github.io/democratized-software-production/building-well/ja/ （日本語）、
  https://awaku7.github.io/democratized-software-production/building-well/ （英語）
- 第3論考: https://awaku7.github.io/democratized-software-production/choosing-and-trusting/ja/ （日本語）、
  https://awaku7.github.io/democratized-software-production/choosing-and-trusting/ （英語）
- 第4論考: https://awaku7.github.io/democratized-software-production/work-or-service/ja/ （日本語）、
  https://awaku7.github.io/democratized-software-production/work-or-service/ （英語）
- このリポジトリ内の原稿:
  - `PAPER.ja.md` — 日本語
  - `PAPER.md` — 英語（内容に相違がある場合は英語版を正とする）
  - `BUILDING_WELL.ja.md` — 日本語
  - `BUILDING_WELL.md` — 英語（内容に相違がある場合は英語版を正とする）
  - `CHOOSING_TRUST.ja.md` — 日本語
  - `CHOOSING_TRUST.md` — 英語（内容に相違がある場合は英語版を正とする）
  - `WORK_OR_SERVICE.ja.md` — 日本語
  - `WORK_OR_SERVICE.md` — 英語（内容に相違がある場合は英語版を正とする）

## リポジトリの構成

- 正本は上記の Markdown 8ファイルである。
- 図の Mermaid 原稿は `diagrams/` にあり、`work-or-service/` 配下の SVG はそこから生成したものである。
- `tools/build_pages.py` が、Python の標準機能だけで GitHub Pages 用の
  HTML（`index.html`、`paper/index.html`、`paper/ja/index.html`、
  `building-well/index.html`、`building-well/ja/index.html`、
  `choosing-and-trusting/index.html`、
  `choosing-and-trusting/ja/index.html`、
  `work-or-service/index.html`、`work-or-service/ja/index.html`）を
  生成する。原稿を直したら再実行すること。
