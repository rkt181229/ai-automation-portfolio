# 📤 Upload Kit — Projects 04, 05, 06

Everything needed to list the three design projects on **Contra**, **Upwork** and **LinkedIn**, with the slow parts already done.

| File | Project |
|---|---|
| [`04-landing-page.md`](./04-landing-page.md) | Conversion landing page + lead form |
| [`05-carousel-designer.md`](./05-carousel-designer.md) | Instagram carousel designer |
| [`06-proposal-pdf.md`](./06-proposal-pdf.md) | Client proposal PDF designer |

---

## The boring parts are done already

1. **Cover images at the exact sizes each site asks for** — `upload-kit/images/`
   - `04_upwork_1000x750.png`, `05_…`, `06_…` → Upwork wants 1000 × 750
   - `04_contra_1920x1080.png`, `05_…`, `06_…` → wide covers for Contra and LinkedIn
   - Rebuild them any time with `./.venv/Scripts/python.exe upload-kit/build_covers.py`
2. **A LinkedIn document post** — `linkedin-assets/design_system_carousel_1080x1350.pdf` (6 pages, the AI agency carousel). Upload it as a **Document** post; it reads as a slide deck and gets far more reach than 6 separate images.
   - Rebuild with `./.venv/Scripts/python.exe upload-kit/build_linkedin_pdf.py`
3. **Three different posts, not one template** — each project has its own angle:
   - 04 is a client story ("our ads work, our page does not")
   - 05 is a time measurement (112 minutes → 20)
   - 06 is a loss and a fix ($3,000 deal, signed elsewhere)
   Different lengths, different hashtags, no repeated skeleton.

---

## Status

| Platform | State |
|---|---|
| Upwork | **Live.** 3 Catalog projects, approved and visible |
| Contra | **Live.** 3 work items published, newest first on the profile |
| LinkedIn | **Live.** Carousel story post published (text + GitHub link) |

Contra work items (published):

1. *Client Proposal PDF — Six Sections, Built from Code* — skill: Presentation Designer
2. *Instagram Carousel Designer — 6 Slides from One Content File* — skill: Graphic Designer
3. *Conversion-First B2B Landing Page + Lead Capture* — skill: Web Designer

Each has a 1200×675 cover (`upload-kit/images/*_contra_1200x675.jpg`), a short summary and a link to its folder on GitHub.

Upwork projects (all under Project Catalog, `Approved`):

1. *I will design a high-converting web landing page for your B2B SaaS* — $450 / $850 / $1,500, 5 / 8 / 12 days
2. *I will design an Instagram carousel template with 6 branded slides* — $250 / $650 / $1,200, 4 / 7 / 10 days
3. *I will design a business proposal and pitch deck PDF* — $350 / $500 / $850, 3 / 4 / 6 days

Two things to tune in the Upwork dashboard when you have a minute: each project has 1–2 gallery images (add the two extra screenshots from `media/`), and you can set your own cover image.

## What still needs you

**LinkedIn document post:** the story post is live, but the PDF is not attached. The browser tools cannot load a local file into LinkedIn's upload field. To add it yourself: Start a post, click More, then Add a document, and pick `linkedin-assets/design_system_carousel_1080x1350.pdf`.

Fastest path:
1. In the browser panel, open https://www.linkedin.com/login and sign in.
2. Tell me "signed in". I will then post the carousel as a document post.

I will not ask for your password and I will not type one. You sign in; I do the rest.

**Or** paste the text yourself: open the kit file, copy the block for the site, upload the matching image, save.

---

## Posting order (so it does not look automated)

Do not post all three on all three sites on the same day.

| Day | Where | What |
|---|---|---|
| Day 1 | LinkedIn | Project 04 story post (no document) |
| Day 2 | Contra | Project 04 project + cover |
| Day 3 | LinkedIn | Project 05 as a Document post (the PDF) |
| Day 4 | Contra + Upwork | Project 05 listing |
| Day 6 | Upwork | Project 04 catalog item |
| Day 7 | LinkedIn | Project 06 loss-and-fix post |
| Day 8 | Contra + Upwork | Project 06 listing |

Rule of thumb: one public post a day, and only link the GitHub folder when the post has a story worth reading.

---

## 3 checks before any post goes live

1. **Demo links:** every app runs on `127.0.0.1`, so they are not public. Host 04–06 first (Render, Railway or Fly.io) if you want clickable demos in the post. Otherwise link the GitHub folder only.
2. **Contact details:** `06-proposal-pdf-designer/proposal_data.py` uses `ravi@example.com`. Put your real email there and rebuild the PDF.
3. **Numbers:** all metrics in the demos are illustrative. Keep the labels. Do not claim a measured client result that did not happen.
