# Website and master CV maintenance

- Do not compile or build the Hugo site unless the user explicitly requests it. Use quick source and data checks instead.
- Whenever website career content changes (experience, education, skills, certifications, research, awards), also refresh the comprehensive master CV with `python scripts/build_master_cv.py --as-of YYYY-MM-DD`, using the current user-facing date. This generates documents only; it does not compile the website.
- Master CV files and their maintenance guide belong in `docx/cv_docx/`.
- Website content is authoritative. Import only awards, scholarships, and explicitly requested research grants from the historical DOCX files; do not import other historical CV facts. Research grant records and their source evidence live in `content/research/funding/_index.md`. Keep project budgets distinct from personal funding and project dates distinct from a funded research stay.
- Certification metadata is in the Skills page's `certifications` front matter. The CV generator synchronizes its scrolling display, with known issue dates descending from left to right. Undated certificates follow in their existing order; do not invent issue dates.
- Keep credential IDs and issue/expiry dates out of the public certification display. Retain them in metadata and the master CV; use credential verification links on certificate titles.
