KEVIN RIEHL — MASTER CV

Upload kevin-riehl-master-cv.txt to ChatGPT with the job description when preparing
an application. It contains the full career dossier in plain text. The matching
kevin-riehl-master-cv.json contains the same evidence in structured records, with
source locations, source hashes, original award quotes and explicit missing values.
Both files use UTF-8. These are comprehensive source dossiers, not application CVs.

Suggested prompt:
"Use the attached master CV as my evidence base. Tailor my CV to the attached job
description. Prioritize relevant experience and achievements, preserve factual
accuracy, and do not invent qualifications, dates, responsibilities or metrics.
Read the data quality notes before resolving conflicting source information.
Separate upcoming contributions from completed events. Ask me about missing facts
that would materially strengthen the application."

SOURCE RULES

The website is authoritative for work experience, education, technical skills,
languages, certifications, research, teaching and other career information.
The older DOCX files supply only competition awards, scholarships, and explicitly
requested research grants. Grant metadata and evidence live in
content/research/funding/_index.md; project budgets are not personal award amounts.
The dedicated Education page takes precedence over conflicting dates in the
Experience overview. The dossiers explain each known discrepancy.
The Cambridge record is a master-thesis placement, not an inferred second degree.
Skill percentages are website self-ratings. Credential currency is not inferred.
Coauthored paper and student-thesis results retain their respective attribution.

CONTENTS

Complete work and education timelines; technical, interpersonal and language
skills; technologies and tools; credential links; awards and scholarships; research
areas; publications with full abstracts; conference contributions with descriptions
and future-event flags; linked software and datasets; courses taught; supervised
student work with abstracts; reviewer venues; science slams; media coverage;
community engagement; and the UAV video portfolio.
Theme demonstration posts and general third-party newspaper article text are
excluded. Existing untracked research content is included when present in content/.

MAINTENANCE

Run from the repository root with Python 3.10+ and PyYAML installed:

    python scripts/build_master_cv.py --as-of 2026-12-05

Use the actual application preparation date for later snapshots. The command reads
the current website sources, the curated achievement data in data/cv_awards.json,
and regenerates the dossiers, the Awards page and the Funding & Grants display.
The canonical dossiers live in docx/cv_docx/. Existing top-level docx/ copies are
kept synchronized for convenience.
Do not edit generated files directly. Change website facts in their original pages;
change curated award details and evidence in data/cv_awards.json.

To check reproducibility and the original DOCX achievement evidence:

    python scripts/build_master_cv.py --as-of 2026-12-05 --check --verify-docx

--verify-docx requires the cited original files under docx/cv_old/. Paragraph indexes in the
curated evidence are zero-based document-order Word paragraphs, including blanks
and table cells. Verification compares only the explicitly cited award/scholarship/grant
paragraphs. Rebuilding without this flag does not read the DOCX files.

PUBLIC WEBSITE

Awards is available at /experience/awards/ and appears under Experience & Vita.
The page lists seven competition awards and two scholarships. It follows the
existing Hugo Blox page layout. The site's existing GitHub Pages workflow handles
publication after the changes are pushed through the usual repository workflow.
The master dossiers live in docx/cv_docx/, outside Hugo content/ and static/, and are not
offered as public downloads by the website build.

Do not compile the website for routine edits. The generator only refreshes text,
JSON, the Awards source, and the Skills certification display. Refresh it whenever
website career content changes, as required by the repository AGENTS.md.

Certification metadata lives in the Skills page front matter. Known issue dates
are sorted descending, with undated older credentials retained in their existing
order after the dated credentials. Supply their issue dates to sort those too.

Research / Funding & Grants: /research/funding/. Edit grant metadata and evidence
in content/research/funding/_index.md, then run the CV generator to refresh the
public display and CVs. M4G programme facts cite https://m4g.cuni.cz/; individual
Stanford mobility support was confirmed by the candidate. No site compilation
is needed to regenerate the documents.
