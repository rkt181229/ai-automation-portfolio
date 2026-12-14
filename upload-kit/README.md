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

## What still needs you

**The sites are signed out.** LinkedIn, Contra and Upwork all open in the browser as a stranger, so nothing can be posted until a login happens.

Fastest path:
1. In the browser panel, open https://www.linkedin.com/login and sign in (email + password + any code).
2. Do the same on https://contra.com/login and https://www.upwork.com/ab/account-security/login.
3. Tell me "signed in". I will then open the right pages, paste the text from this kit and save the projects.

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
