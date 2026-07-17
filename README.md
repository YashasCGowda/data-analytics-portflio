# Yashas C Gowda — Portfolio + Resume

A clean, minimal, professional portfolio (Streamlit) plus a matching one-page
Resume.pdf — the same layout senior candidates actually use: no gimmicks,
one accent color, clear sections, and a QR code that opens the real thing.

## Files
- `portfolio.py` — the portfolio website
- `Resume.pdf` — a ready-to-use, ATS-friendly one-page resume (ready to send as-is)
- `build_resume.py` — regenerates Resume.pdf if you edit your details
- `requirements.txt` — dependencies

## Run it locally

```bash
pip install -r requirements.txt
streamlit run portfolio.py
```

Open the local URL Streamlit prints (usually `http://localhost:8501`).

## How this is meant to be used (the way seniors do it)

1. **Deploy the portfolio** so it has a real public URL:
   - Push this folder to a public GitHub repo.
   - Go to https://share.streamlit.io → "New app" → pick the repo → main file
     `portfolio.py` → Deploy.
   - You'll get a link like `https://yashascgowda.streamlit.app`.

2. **Put that link in the app's QR field.** Open the deployed app, scroll to
   Contact, and paste your live URL into the "Link the QR code should open"
   box — this is what the QR encodes, so anyone who scans it lands on your
   full portfolio (about, skills, projects, experience, education, contact),
   not just a single contact card.

3. **Use Resume.pdf as-is** for job applications / email attachments — it's
   the single-document version of the same content, formatted to be read by
   both humans and ATS software.

4. **Optional — QR straight to the PDF instead:** if you'd rather the QR
   open the PDF directly (common on printed cards), upload `Resume.pdf`
   somewhere with a stable link (e.g. the same GitHub repo → use its "raw"
   file URL, or Google Drive "Anyone with the link") and paste that URL into
   the QR field instead of the portfolio link.

## Customize

- Edit the `NAME`, `SKILLS`, `PROJECTS`, `EXPERIENCE`, etc. dictionaries near
  the top of `portfolio.py` — the layout updates automatically.
- Re-run `python build_resume.py` after editing details there too, to
  regenerate a matching `Resume.pdf`.
- Colors: search for `#4f46e5` (accent) and `#111827` (text) in `portfolio.py`
  and `build_resume.py` to retheme both consistently.
