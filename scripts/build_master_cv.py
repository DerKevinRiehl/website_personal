"""Build the master CV and the public Awards page from repository evidence.

Requires Python 3.10+ and PyYAML. See docx/cv_docx/README.txt for commands and source rules.
"""

from __future__ import annotations

import argparse
from datetime import date, datetime
import hashlib
import html
import json
from pathlib import Path
import re
from urllib.parse import unquote, urljoin, urlparse
from xml.etree import ElementTree
from zipfile import ZipFile

import yaml


class ReadableDumper(yaml.SafeDumper):
    """Keep Markdown blocks readable in generated Hugo front matter."""


def represent_string(dumper, value):
    return dumper.represent_scalar("tag:yaml.org,2002:str", value,
                                   style="|" if "\n" in value else None)


ReadableDumper.add_representer(str, represent_string)


ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://riehl.science/"
AWARDS_PATH = "data/cv_awards.json"
FUNDING_PATH = "content/research/funding/_index.md"
WORK_PATH = "content/experience/work/_index.md"
EDUCATION_PATH = "content/experience/education/_index.md"
SKILLS_PATH = "content/experience/skills/_index.md"
AUTHOR_PATH = "content/authors/admin/_index.md"
SOFT_SKILLS_PATH = "content/authors/admin2_softskills/_index.md"
TEACHING_PATH = "content/teaching/_index.md"


def page_url(path: str) -> str:
    relative = re.sub(r"(?:_?index)\.md$", "", path.removeprefix("content/"))
    return urljoin(BASE_URL, relative)


def normalize(value):
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {str(k): normalize(v) for k, v in value.items()}
    if isinstance(value, list):
        return [normalize(v) for v in value]
    return value


def read_page(path: str):
    text = (ROOT / path).read_text(encoding="utf-8-sig")
    # Delimit on complete lines: several real titles contain three hyphens.
    parts = re.split(r"^---\s*$", text, maxsplit=2, flags=re.MULTILINE)
    if len(parts) != 3:
        raise ValueError(f"Missing front matter: {path}")
    # Ignore existing trailing tabs without changing the website source files.
    return normalize(yaml.safe_load(parts[1].replace("\t", "  "))), parts[2]


def plain(text: str | None, source_path: str = "") -> str:
    text = text or ""
    text = re.sub(
        r"\{\{[<%]\s*youtube\s+([\w-]+).*?[>%]\}\}",
        lambda m: f"https://www.youtube.com/watch?v={m[1]}", text,
    )
    text = re.sub(r"\{\{[<%].*?[>%]\}\}", "", text, flags=re.DOTALL)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f"{m[1]} ({urljoin(page_url(source_path), m[2])})", text,
    )
    text = re.sub(r"<a\s[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>",
                  lambda m: f"{m[2]} ({m[1]})", text, flags=re.DOTALL)
    text = re.sub(r"<(?:br\s*/?|/p|/h[1-6]|/tr|/li)\s*>", "\n", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text).replace("\u00a0", " ")
    text = text.replace("**", "").replace("*", "")
    text = re.sub(r"(?m)^#{1,6}\s+", "", text)
    text = "\n".join(re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines())
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def source(path: str, locator: str = "") -> dict:
    result = {"path": path}
    if locator:
        result["locator"] = locator
    if path.startswith("content/"):
        result["website_url"] = page_url(path)
    return result


def section(data: dict, title: str) -> dict:
    return next(s["content"] for s in data["sections"] if s.get("content", {}).get("title") == title)


def timeline_items(data: dict, title: str, path: str, prefix: str) -> list:
    result = []
    for index, item in enumerate(section(data, title)["items"]):
        description = plain(item.get("description"), path)
        result.append({
            "id": f"{prefix}-{index + 1:02}",
            "title": item["title"],
            "organization": item["company"],
            "organization_url": item.get("company_url") or None,
            "location": item.get("location"),
            "start_date": item["date_start"],
            "end_date": item.get("date_end") or None,
            "ongoing_as_listed": not bool(item.get("date_end")),
            "description": description,
            "details": [s.strip() for s in description.split("•") if s.strip()],
            "sources": [source(path, f"sections.content[title={title}].items[{index}]")],
        })
    return result


def skills(data: dict, path: str) -> list:
    return [{
        "category": group["name"],
        "items": [{
            "name": item["name"],
            "level_as_listed": item.get("description") or None,
            "website_self_rating_percent": item.get("percent"),
        } for item in group["items"]],
        "sources": [source(path, f"skills[{index}]")],
    } for index, group in enumerate(data["skills"])]


def technologies(data: dict) -> list:
    markup = section(data, "Technologies")["text"]
    result = []
    for heading, body in re.findall(r"<h2>(.*?)</h2>(.*?)(?=<h2>|$)", markup, re.DOTALL):
        names = [plain(cell) for cell in re.findall(r"<td>(.*?)</td>", body, re.DOTALL)]
        result.append({"category_as_listed": plain(heading),
                       "items": [name for name in names if name],
                       "sources": [source(SKILLS_PATH, "Technologies")]})
    return result


def certifications(data: dict) -> list:
    if "certifications" in data:
        ordered = sorted(data["certifications"], key=lambda item: item.get("issue_date") or "", reverse=True)
        return [{"id": f"certification-{index + 1:02}",
                 "name_as_listed": item["name"], "issuer": item.get("issuer"),
                 "credential_url": item.get("credential_url"), "credential_id": item.get("credential_id"),
                 "issuer_url": item.get("issuer_url"),
                 "issue_date": item.get("issue_date"), "expiry_date": item.get("expiry_date"),
                 "sources": [source(SKILLS_PATH, "certifications")]}
                for index, item in enumerate(ordered)]
    markup = section(data, "Industry Certifications")["text"]
    return [{"id": f"certification-{index + 1:02}",
             "name_as_listed": plain(label), "credential_url": link,
             "issue_date": None, "expiry_date": None,
             "sources": [source(SKILLS_PATH, "Industry Certifications")]}
            for index, (link, label) in enumerate(re.findall(
                r'<a href="([^"]+)">(.*?)</a>', markup, re.DOTALL))]


def sync_certification_display(check: bool):
    """Refresh source HTML from Skills metadata; no website compilation."""
    data, _ = read_page(SKILLS_PATH)
    ordered = sorted(data["certifications"], key=lambda item: item.get("issue_date") or "", reverse=True)
    cells = []
    for item in ordered:
        name = html.escape(item["name"])
        link = item.get("credential_url") or item.get("issuer_url")
        title = f'<a href="{html.escape(link, quote=True)}">{name}</a>' if link else f'<strong>{name}</strong>'
        lines = [title]
        if item.get("issuer"):
            lines.append(html.escape(item["issuer"]))
        # Keep dates and IDs in the master CV, while the public strip stays concise.
        if item.get("icon"):
            lines.append(f'<img src="{html.escape(item["icon"], quote=True)}" width="50" height="50" alt="" />')
        cells.append('<td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere">' + "<br>".join(lines) + "</td>")
    markup = '<marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">\n<table><tr>\n' + "\n".join(cells) + '\n</tr></table>\n</marquee>'
    path = ROOT / SKILLS_PATH
    text = path.read_text(encoding="utf-8")
    start = text.index("      title: Industry Certifications")
    match = re.search(r"      text:(?: \|)?\s*<marquee.*?</marquee>", text[start:], re.DOTALL)
    if not match:
        raise ValueError("Industry Certifications display was not found")
    updated = text[:start + match.start()] + "      text: |\n" + "\n".join("        " + line for line in markup.splitlines()) + text[start + match.end():]
    if updated != text:
        if check:
            raise SystemExit("Certification display is out of date")
        path.write_text(updated, encoding="utf-8", newline="\n")


def publication_category(slug: str) -> str:
    special = {
        "journal10": "newsletter_article", "journal14": "conference_paper",
        "journal16": "conference_paper", "journal17": "conference_paper",
        "journal18": "doctoral_dissertation", "journal21": "conference_paper",
        "journal23": "conference_proceedings", "journal25": "conference_paper",
        "journal26": "conference_paper",
    }
    return "preprint" if slug.startswith("preprint") else special.get(slug, "journal_article")


def research_entries(folder: str, as_of: str) -> list:
    result = []
    known_fields = {
        "title", "authors", "author_notes", "date", "publishDate", "doi", "url",
        "publication_types", "publication", "publication_short", "abstract", "summary",
        "tags", "featured", "links", "image", "projects", "draft", "build",
    }
    for path in sorted((ROOT / "content" / folder).glob("*/index.md")):
        relative = path.relative_to(ROOT).as_posix()
        data, body = read_page(relative)
        links = {key.removeprefix("url_"): value for key, value in data.items()
                 if key.startswith("url_") and value}
        if data.get("links"):
            links["additional"] = data["links"]
        if data.get("doi"):
            doi = data["doi"].removeprefix("https://doi.org/").removeprefix("http://doi.org/")
            links["doi"] = f"https://doi.org/{doi}"
        else:
            doi = None
        entry = {
            "id": f"{folder}-{path.parent.name}",
            "title": data["title"].strip(),
            "authors": ["Kevin Riehl" if a == "admin" else a for a in data.get("authors", [])],
            "author_notes_as_listed": data.get("author_notes"),
            "date_as_listed": data.get("date"),
            "page_publication_date_as_listed": data.get("publishDate"),
            "date_relation_to_as_of": "future" if str(data.get("date", ""))[:10] > as_of else "past_or_current",
            "venue_as_listed": plain(data.get("publication") or data.get("abstract"), relative)
                if folder == "collections_talks" else plain(data.get("publication"), relative),
            "website_publication_types": data.get("publication_types", []),
            "category": "talk_or_conference_listing" if folder == "collections_talks" else publication_category(path.parent.name),
            "abstract_as_listed": plain(data.get("abstract"), relative),
            "additional_description": plain(body, relative),
            "tags_as_listed": data.get("tags", []),
            "doi": doi, "links": links,
            "sources": [source(relative)],
        }
        # Retain a substantive unindented continuation in journal12's front matter.
        extra = {k: v for k, v in data.items() if k not in known_fields and not k.startswith("url_")}
        if extra:
            entry["additional_source_fields"] = extra
        result.append(entry)
    return sorted(result, key=lambda item: (str(item["date_as_listed"]), item["id"]), reverse=True)


def portfolio_entries(folder: str) -> list:
    result = []
    for path in sorted((ROOT / "content" / folder).glob("*/index.md")):
        relative = path.relative_to(ROOT).as_posix()
        data, body = read_page(relative)
        urls = re.findall(r"https?://[^\s<>\"')]+", body)
        videos = [f"https://www.youtube.com/watch?v={v}" for v in re.findall(
            r"\{\{<\s*youtube\s+([\w-]+)", data.get("summary", "") + body)]
        downloads = [urljoin(page_url(relative), link) for link in re.findall(r"\]\(([^)]+\.pdf)\)", body)]
        result.append({
            "id": f"{folder}-{path.parent.name}", "title": data["title"],
            "date_as_listed": data.get("date"),
            "summary": plain(data.get("summary"), relative),
            "links": sorted(set(urls + videos + downloads)),
            "sources": [source(relative)],
        })
    return sorted(result, key=lambda item: str(item["date_as_listed"]), reverse=True)


def software_projects(entries: list) -> list:
    grouped = {}
    for entry in entries:
        for link_type in ("code", "dataset", "project"):
            link = entry["links"].get(link_type)
            if not isinstance(link, str):
                continue
            record = grouped.setdefault(link.rstrip("/"), {
                "name_from_url": unquote(urlparse(link).path.rstrip("/").split("/")[-1]),
                "url": link, "link_types_as_listed": [], "related_work": [], "sources": [],
            })
            if link_type not in record["link_types_as_listed"]:
                record["link_types_as_listed"].append(link_type)
            if entry["id"] not in record["related_work"]:
                record["related_work"].append(entry["id"])
            for item in entry["sources"]:
                if item not in record["sources"]:
                    record["sources"].append(item)
    return sorted(grouped.values(), key=lambda item: item["name_from_url"].casefold())


def research_grants() -> list:
    data, _ = read_page(FUNDING_PATH)
    records = data["grants"]
    for index, item in enumerate(records):
        item["sources"] = [source(FUNDING_PATH, f"grants[{index}]")]
        if item.get("evidence", {}).get("document"):
            item["sources"].append(item["evidence"]["document"])
    return records


def funding_text(records: list) -> str:
    def month(value):
        return date.fromisoformat(value + "-01").strftime("%B %Y")

    blocks = ["Research project funding and support for international research mobility."]
    for grant in records:
        heading = grant["project"]
        if grant.get("project_url"):
            heading = f"[{heading}]({grant['project_url']})"
        lines = [f"### {heading}", grant["programme"], f"**Grant ID:** {grant['grant_id']}"]
        if grant.get("project_full_name"):
            lines.insert(1, grant["project_full_name"])
        if grant.get("start_date") and grant.get("end_date"):
            lines.append(f"**Period:** {month(grant['start_date'])} – {month(grant['end_date'])}")
        amount = grant.get("funding_amount")
        if amount:
            lines.append(f"**Project funding:** {amount['currency']} {amount['amount']:,}")
        if grant.get("description"):
            lines.append(grant["description"])
        if grant.get("supported_stay"):
            stay = grant["supported_stay"]
            lines.append(f"**Research stay:** {month(stay['start_date'])} – {month(stay['end_date'])}")
        blocks.append("\n\n".join(lines))
    blocks.append("Funding amounts above refer to project funding; individual funding shares are not specified.")
    return "\n\n".join(blocks)


def sync_funding_display(check: bool):
    data, body = read_page(FUNDING_PATH)
    section(data, "Funding & Grants")["text"] = funding_text(data["grants"])
    content = "---\n" + yaml.dump(data, Dumper=ReadableDumper, allow_unicode=True, sort_keys=False, width=110) + "---\n" + body.lstrip("\n")
    path = ROOT / FUNDING_PATH
    if path.read_text(encoding="utf-8") != content:
        if check:
            raise SystemExit("Funding & Grants display is out of date")
        path.write_text(content, encoding="utf-8", newline="\n")


def verify_docx(award_data: dict):
    cache = {}
    namespace = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    grant_evidence = [{"sources": [grant["evidence"]["document"]]} for grant in research_grants() if grant.get("evidence", {}).get("document")]
    for item in award_data["awards"] + award_data["scholarships"] + grant_evidence:
        for evidence in item["sources"]:
            path = evidence["path"]
            if not path.endswith(".docx"):
                continue
            if path not in cache:
                with ZipFile(ROOT / path) as archive:
                    tree = ElementTree.fromstring(archive.read("word/document.xml"))
                cache[path] = tree.findall(".//w:p", namespace)
            paragraph = cache[path][evidence["paragraph_index"]]
            actual = "".join(node.text or "" for node in paragraph.findall(".//w:t", namespace))
            if actual.strip() != evidence["quote"]:
                raise ValueError(f"DOCX evidence changed: {path}, paragraph {evidence['paragraph_index']}")
    print("Verified all award, scholarship and research grant quotes against the original DOCX paragraphs.")


def awards_page(award_data: dict) -> str:
    groups = []
    for year in sorted({a["year"] for a in award_data["awards"]}, reverse=True):
        groups.append(f"### {year}")
        for award in [a for a in award_data["awards"] if a["year"] == year]:
            groups.append(f"- **{award['name']}** — {award['distinction']}. {award['location']}.")
    scholarships = []
    for item in award_data["scholarships"]:
        start = date.fromisoformat(item["start_date"] + "-01").strftime("%B %Y")
        end = date.fromisoformat(item["end_date"] + "-01").strftime("%B %Y")
        scholarships.append(f"### {item['name']}\n\n**{start} – {end}**\n\n{item['description']}")
    data = {
        "title": "Awards", "type": "landing", "summary": "Awards and scholarships.",
        "design": {"spacing": "5rem"},
        "sections": [
            {"block": "collection", "content": {"title": None, "text": "<br><br><br><br>",
                 "filters": {"folders": ["project"]}},
             "design": {"view": "article-grid", "fill_image": False, "columns": 3,
                 "background": {"color": "black", "image": {"filename": "banner/cv_5.bmp",
                     "filters": {"brightness": 1.0}, "size": "cover", "position": "center", "parallax": False}}}},
            {"block": "markdown", "content": {"title": "Awards", "subtitle": "Competitions & recognition",
                 "text": "\n\n".join(groups)}, "design": {"columns": "2"}},
            {"block": "markdown", "content": {"title": "Scholarships", "text": "\n\n".join(scholarships)},
                 "design": {"columns": "2"}},
        ],
    }
    return "---\n" + yaml.dump(data, Dumper=ReadableDumper, allow_unicode=True, sort_keys=False, width=110) + "---\n"


def build(as_of: str) -> dict:
    author, author_body = read_page(AUTHOR_PATH)
    soft, _ = read_page(SOFT_SKILLS_PATH)
    work, _ = read_page(WORK_PATH)
    education, _ = read_page(EDUCATION_PATH)
    skill_page, _ = read_page(SKILLS_PATH)
    teaching, _ = read_page(TEACHING_PATH)
    contact, _ = read_page("content/contact/_index.md")
    awards = json.loads((ROOT / AWARDS_PATH).read_text(encoding="utf-8"))
    work_items = timeline_items(work, "Work Experience", WORK_PATH, "experience")
    education_items = timeline_items(education, "Education", EDUCATION_PATH, "education")
    # An organization link on the website points to a different employer.
    next(item for item in work_items if item["organization"] == "UBS")["organization_url"] = None
    for item in work_items:
        item["experience_category"] = "academic_or_research" if any(name in item["organization"] for name in ("ETH", "Fraunhofer", "Technische Universität")) else "industry"
    kearney = next(item for item in work_items if item["organization"] == "AT Kearney")
    volkswagen = next(item for item in work_items if item["organization"] == "VW China / CRM Factory")
    credit_suisse = next(item for item in work_items if item["organization"] == "Credit Suisse / Swiss IT Security Group")
    ubs = next(item for item in work_items if item["organization"] == "UBS")
    publications = research_entries("publication", as_of)
    talks = research_entries("collections_talks", as_of)
    teaching_items = timeline_items(teaching, "Lectures", TEACHING_PATH, "teaching")
    supervision = timeline_items(teaching, "Students / Thesis", TEACHING_PATH, "supervision")
    for item in supervision:
        item["student_name"] = item.pop("title")
        item["student_program_as_listed"] = item.pop("organization")
        item.pop("organization_url")
        description = item["description"]
        item["topic"] = description.split("Topic:", 1)[-1].split("Abstract:", 1)[0].split("Profile:", 1)[0].strip()
        item["abstract_as_listed"] = description.split("Abstract:", 1)[1].split("Profile:", 1)[0].strip() if "Abstract:" in description else None
        item["student_profile_url"] = description.split("Profile:", 1)[1].strip() if "Profile:" in description else None
        item.pop("details")
        item.pop("description")
    areas = []
    for path in sorted((ROOT / "content/research_areas").glob("*/index.md")):
        relative = path.relative_to(ROOT).as_posix()
        data, body = read_page(relative)
        areas.append({"title": re.sub(r"^\d+\.\s*", "", data["title"]), "summary": data["summary"],
                      "description": plain(re.split(r"(?m)^# (?:Related Publications|Publications)", body)[0], relative),
                      "tags_as_listed": data["tags"], "sources": [source(relative)]})
    reviews, _ = read_page("content/review_activities/_index.md")
    review_text = section(reviews, "Review Activities")["text"]
    review_items = [{"venue": label, "url": url, "identifier_as_listed": extra.strip() or None,
                     "sources": [source("content/review_activities/_index.md", "Review Activities")]}
                    for label, url, extra in re.findall(r"\* \[([^\]]+)\]\(([^)]+)\)([^\n]*)", review_text)]
    contact_content = section(contact, "Contact Me")
    defence_path = "content/darmstadt/_index.md"
    defence, _ = read_page(defence_path)
    defence_context = {
        "title": "The Value of Unstructured Data – Essays on Information Disclosure",
        "institution": "Technische Universität Darmstadt",
        "english_abstract_as_listed": plain(section(defence, "<b>Abstract</b>")["text"], defence_path),
        "german_abstract_as_listed": plain(section(defence, "<b>Zusammenfassung</b>")["text"], defence_path),
        "defence_schedule_as_listed": section(defence, "<b>Please Join Me</b>")["office_hours"],
        "schedule_note": "The invitation gives a weekday, month, day and time without an explicit year. No additional degree date or outcome is inferred from this invitation.",
        "sources": [source(defence_path, "Abstract; Zusammenfassung; Please Join Me")],
    }
    all_skills = skills(author, AUTHOR_PATH)
    languages = next(g for g in all_skills if g["category"] == "Languages")
    for item in awards["awards"] + awards["scholarships"]:
        item["sources"] = [source(AWARDS_PATH)] + item["sources"]
    cv = {
        "format": "kevin-riehl-master-cv", "schema_version": "1.0.0", "as_of": as_of, "language": "en",
        "purpose": "Comprehensive evidence dossier for tailoring truthful CVs and applications; no length limit.",
        "source_policy": {
            "authority": "Website repository content is the source of truth for all career, education, skill and research facts.",
            "docx_scope": "Only competition awards, scholarships and explicitly requested research grants are imported from the DOCX files. M4G's support for the Stanford stay was confirmed by the candidate; programme details come from the cited official M4G website.",
            "website_precedence": "Dedicated Education and Work Experience pages take precedence over duplicated overview timelines.",
            "missing_values": "Null means not supplied; it does not imply absence, expiry or a negative result.",
            "dates": "ISO 8601 dates are retained as supplied. DOCX awards use year precision and scholarships use month precision. Ongoing means ongoing as listed on the website, not independently reverified.",
            "self_ratings": "Website skill percentages are self-ratings, not standardized assessments or verified proficiency scores.",
            "attribution": "Publication results belong to the listed author teams. Student thesis results describe supervised student work, not sole-author achievements by Kevin Riehl. A conference listing does not establish who personally presented it.",
            "links": "External links are copied from local source content; external pages have not been used to add facts or verify credential currency.",
        },
        "tailoring_guidance": [
            "Select relevant evidence and rewrite it for the job description; do not invent missing facts, responsibilities, qualifications or numerical impact.",
            "Preserve employer names, role titles, dates, degrees and language levels from the canonical records.",
            "Use data_quality_notes when dates or source labels are ambiguous; ask the candidate before changing them.",
            "Separate forthcoming conference listings from completed events. Re-evaluate dates against the application date rather than treating this snapshot as live.",
            "Do not call a Cambridge master-thesis research placement a separate master's degree.",
            "Do not call every research output a journal article; use each record's category and venue.",
            "Do not infer grades, birth date, citizenship, work authorization, salary expectations, missing certification validity dates, unlisted employers or unlisted visiting appointments.",
        ],
        "profile": {
            "name": author["title"], "first_name": author["first_name"], "last_name": author["last_name"],
            "headline_as_listed": author["role"], "organizations_as_listed": author["organizations"],
            "summary": "Doctoral researcher at ETH Zurich's Institute for Transport Planning and Systems and ETH AI Center, working on equitable resource allocation, artificial currencies, control, game theory and reinforcement learning for road transportation. Industrial engineering background spanning electrical engineering, information technology and finance, with industry experience in software engineering, quantitative finance, strategy consulting, automotive engineering and hyperscale data center operations, and research in natural language processing, machine learning and bioinformatics.",
            "biography_as_listed": plain(author_body, AUTHOR_PATH),
            "research_interests_as_listed": author["interests"],
            "education_summary_as_listed": author["education"]["courses"],
            "website": BASE_URL, "email": contact_content["email"],
            "institutional_contact_as_listed": {"organization": contact_content["directions"], "address": contact_content["address"]},
            "profiles": [{"label_as_listed": item["name"], "url": item["link"]} for item in contact_content["contact_links"]],
            "sources": [source(AUTHOR_PATH), source("content/contact/_index.md")],
        },
        "experience": work_items,
        "education": education_items,
        "academic_distinctions": [{
            "year": 2014, "distinctions_as_listed": ["Best Abitur (high school diploma) of the year in school", "Best exam in physics examination of the year in Hessen"],
            "sources": next(item for item in education_items if "Abitur" in item["title"])["sources"],
        }],
        "technical_skills": [g for g in all_skills if g["category"] != "Languages"],
        "languages": languages,
        "professional_and_interpersonal_skills": skills(soft, SOFT_SKILLS_PATH),
        "technologies": technologies(skill_page),
        "certifications": certifications(skill_page),
        "awards": awards["awards"], "scholarships": awards["scholarships"],
        "research_areas": areas,
        "research_grants": research_grants(),
        "doctoral_dissertation_context": defence_context,
        "publications_and_other_research_outputs": publications,
        "talks_and_conference_contributions": talks,
        "software_and_datasets": software_projects(publications + talks),
        "teaching_appointments": teaching_items,
        "student_supervision": supervision,
        "review_activities": review_items,
        "science_communication": portfolio_entries("collections_personal_scienceslam"),
        "media_coverage": portfolio_entries("collections_news_media"),
        "additional_portfolio": portfolio_entries("collections_uav_videos"),
        "community_engagement": [{
            "title": "Sport4STEM", "description": "Project connecting university students and disadvantaged children through sport to promote access to STEM higher education; described at the IDEA League SDG summer school in Milan and the SDG Olympiad in Paris in 2024, and in a 2026 SEFI conference paper.",
            "sources": [source("content/collections_talks/conference4/index.md"), source("content/collections_talks/conference7/index.md"), source("content/collections_talks/conference42/index.md")],
        }, {
            "title": "Environmental volunteering via UBS Helpetica", "date_as_listed": "2025-05-26",
            "description": "Featured in Blick coverage of volunteers rehabilitating a wild-honeybee discovery trail in Vaulruz, Gruyère, including widening the path and securing steep sections with oak beams.",
            "sources": [source("content/collections_news_media/vid-05/index.md", "Redonner à la société")],
        }],
        "evidence_highlights": [
            {"statement": "Interviewed more than 40 stakeholders on an international FTL-logistics digitalization project, with requirements engineering and UML software-customization design.", "record_id": kearney["id"], "sources": kearney["sources"]},
            {"statement": "Project manager and SCRUM master for a team of 12 stakeholders at Volkswagen China; developed and deployed test-automation software on the customer intranet.", "record_id": volkswagen["id"], "sources": volkswagen["sources"]},
            {"statement": "Software engineering for financial-transaction gateways using SIC5 instant payments, plus backend and Selenium GUI test automation.", "record_id": credit_suisse["id"], "sources": credit_suisse["sources"]},
            {"statement": "Azure migration of Group Treasury LNF models using Python, Spark and Databricks, with financial, risk, big-data and ML model support at UBS.", "record_id": ubs["id"], "sources": ubs["sources"]},
            {"statement": "TransposonUltimate team results: benchmark of 891,051 sequences, integration of sixteen existing software tools, and detection of 29,554 transposition events across 20 wild-type C. elegans strains.", "record_id": "publication-journal4", "sources": [source("content/publication/journal4/index.md", "abstract")]},
        ],
        "data_quality_notes": [
            {"id": "masters-dates", "issue": "The Experience overview duplicates the bachelor's dates (2014-10-01 to 2017-12-31) for the MSc. The dedicated Education page gives 2018-10-01 to 2021-04-30, consistent with the author profile's MSc year 2021.", "handling": "Use the dedicated Education dates; preserve this discrepancy for candidate review.", "sources": [source("content/experience/_index.md", "Education"), source(EDUCATION_PATH, "Education"), source(AUTHOR_PATH, "education")]},
            {"id": "cambridge-label", "issue": "The short author-profile education summary says 'MTh', while the dedicated Education page identifies a master thesis at Cambridge.", "handling": "Retain the original summary for provenance but use 'Master Thesis, Bioinformatics & Computational Biology' in tailored CVs; no separate degree is inferred.", "sources": [source(AUTHOR_PATH, "education"), source(EDUCATION_PATH, "Education")]},
            {"id": "ubs-url", "issue": "The UBS work entry links to mckinsey.com.", "handling": "Omit the inconsistent employer URL; retain the employer name UBS.", "sources": ubs["sources"]},
            {"id": "output-types", "issue": "The website uses article-journal for several conference papers, a newsletter and a dissertation.", "handling": "Preserve the website type separately and classify the output using the explicitly named venue.", "sources": [source("content/publication/_index.md")]},
            {"id": "journal12-continuation", "issue": "A continuation of the dataset abstract is encoded as a separate YAML key by existing indentation.", "handling": "Retain this text in additional_source_fields so no substantive detail is lost.", "sources": [source("content/publication/journal12/index.md")]},
            {"id": "upcoming-events", "issue": "Some listed conference contributions are dated after this dossier's as_of date.", "handling": "Label them as future listings without asserting a completed presentation or a verified acceptance status.", "sources": [entry["sources"][0] for entry in talks if entry["date_relation_to_as_of"] == "future"]},
            {"id": "reviewer-profile-label", "issue": "A profile is labeled 'SCOPus Me' but its supplied URL is a Web of Science author record.", "handling": "Retain the label as listed and the actual URL; do not infer a Scopus ID.", "sources": [source("content/contact/_index.md", "contact_links")]},
        ],
        "coverage_notes": [
            "Research grants include FEDORA and BikeZ from the academic CV and M4G mobility support confirmed by the candidate. Reported project budgets are not personal award amounts or evidence of a principal-investigator role.",
            "Included all entries from the dedicated work, education and skills pages, both skill profiles, research areas, all publication and conference contribution bundles, teaching and thesis supervision, reviewer venues, science slams, media coverage and UAV portfolio.",
            "Preserved original source descriptions, abstracts, numerical results, coauthor names, dates, credential links, code and dataset links. No publications were added from older DOCX CVs.",
            "Media records contain titles, summaries and source links. General third-party newspaper article text is not represented as the candidate's own achievement.",
            "Excluded theme demonstration posts, events, slides, unused layout experiments and duplicated overview timelines from the canonical career records.",
            "The dossier files live outside Hugo's static and content directories and are not linked for public download.",
        ],
    }
    paths = set()

    def collect(value):
        if isinstance(value, dict):
            for evidence in value.get("sources", []):
                paths.add(evidence["path"])
            for nested in value.values():
                collect(nested)
        elif isinstance(value, list):
            for nested in value:
                collect(nested)

    collect(cv)
    cv["source_inventory"] = [{"path": path, "kind": "docx_achievement_evidence" if path.endswith(".docx") else "curated_docx_achievements" if path == AWARDS_PATH else "website",
                               "sha256": hashlib.sha256((ROOT / path).read_bytes()).hexdigest() if (ROOT / path).exists() else None}
                              for path in sorted(paths)]
    cv["record_counts"] = {key: len(value) for key, value in cv.items() if isinstance(value, list) and key not in ("tailoring_guidance", "data_quality_notes", "coverage_notes", "source_inventory")}
    return cv


def text_cv(cv: dict) -> str:
    lines = ["KEVIN RIEHL — COMPREHENSIVE MASTER CV", f"Snapshot: {cv['as_of']} | Language: English", "",
             "For ChatGPT: Tailor a CV to the supplied job description using this dossier as the evidence base. Select relevant material and preserve factual accuracy. Do not invent experience, credentials, metrics or dates. Use DATA QUALITY NOTES before resolving ambiguous information.", ""]

    def heading(title):
        lines.extend(["", title.upper(), "=" * len(title), ""])

    def evidence(item):
        lines.append("Sources: " + "; ".join(dict.fromkeys(s["path"] + (f" [{s['locator']}]" if s.get("locator") else "") for s in item.get("sources", []))))
        lines.append("")

    def period(item):
        return f"{item['start_date']} – {item.get('end_date') or 'ongoing as listed'}"

    heading("Source policy and tailoring guidance")
    lines.extend(f"{key.replace('_', ' ').capitalize()}: {value}" for key, value in cv["source_policy"].items())
    lines.extend(f"- {value}" for value in cv["tailoring_guidance"])
    heading("Profile")
    profile = cv["profile"]
    lines.extend([profile["headline_as_listed"], profile["summary"], "", f"Email: {profile['email']}", f"Website: {profile['website']}",
                  "Institutional contact as listed: " + json.dumps(profile["institutional_contact_as_listed"], ensure_ascii=False)])
    lines.extend(f"{item['label_as_listed']}: {item['url']}" for item in profile["profiles"])
    lines.extend(["", "Research interests: " + "; ".join(profile["research_interests_as_listed"]), "", "Full website biography:", profile["biography_as_listed"]])
    lines.append("Original author-profile education shorthand (see Cambridge-label note):")
    lines.extend(f"- {item['course']} | {item['institution']} | {item['year']}" for item in profile["education_summary_as_listed"])
    evidence(profile)
    heading("Evidence highlights")
    for item in cv["evidence_highlights"]:
        lines.append(item["statement"])
        evidence(item)
    for key, title in (("experience", "Complete work experience"), ("education", "Complete education"), ("teaching_appointments", "Teaching appointments and courses")):
        heading(title)
        for item in cv[key]:
            lines.extend([f"{item['title']} | {item['organization']}", f"{period(item)} | {item['location']}"])
            if item.get("organization_url"):
                lines.append(item["organization_url"])
            if item["description"]:
                if "•" in item["description"]:
                    lines.extend(f"- {detail}" for detail in item["details"])
                else:
                    lines.append(item["description"])
            evidence(item)
    heading("Academic distinctions")
    for item in cv["academic_distinctions"]:
        lines.extend(f"{item['year']}: {value}" for value in item["distinctions_as_listed"])
        evidence(item)
    for key, title in (("technical_skills", "Technical skills"), ("professional_and_interpersonal_skills", "Professional and interpersonal skills")):
        heading(title)
        for group in cv[key]:
            lines.append(group["category"])
            for item in group["items"]:
                lines.append(f"- {item['name']} | Website self-rating: {item['website_self_rating_percent']}%" + (f" | {item['level_as_listed']}" if item["level_as_listed"] else ""))
            evidence(group)
    heading("Languages")
    for item in cv["languages"]["items"]:
        lines.append(f"- {item['name']}: {item['level_as_listed']} | Website self-rating: {item['website_self_rating_percent']}%")
    evidence(cv["languages"])
    heading("Technologies and tools")
    for group in cv["technologies"]:
        lines.append(f"{group['category_as_listed']}: " + ", ".join(group["items"]))
        evidence(group)
    heading("Industry certifications")
    for item in cv["certifications"]:
        lines.append(item["name_as_listed"])
        for key, label in (("issuer", "Issuer"), ("issue_date", "Issued"), ("expiry_date", "Expires"), ("credential_id", "Credential ID"), ("credential_url", "Credential link"), ("issuer_url", "Issuer link")):
            if item.get(key):
                lines.append(f"{label}: {item[key]}")
        evidence(item)
    heading("Honours and awards")
    for item in cv["awards"]:
        lines.extend([f"{item['year']} | {item['name']} | {item['distinction']} | {item['location']}"])
        evidence(item)
    heading("Scholarships")
    for item in cv["scholarships"]:
        lines.extend([f"{item['name']} | {period(item)}", item["description"]])
        evidence(item)
    heading("Research areas")
    for item in cv["research_areas"]:
        lines.extend([item["title"], item["summary"], "", item["description"]])
        evidence(item)
    heading("Research funding and grants")
    lines.append(plain(funding_text(cv["research_grants"]), FUNDING_PATH))
    for grant in cv["research_grants"]:
        evidence(grant)
    heading("Doctoral dissertation — additional research context")
    dissertation = cv["doctoral_dissertation_context"]
    lines.extend([dissertation["title"], dissertation["institution"], "English abstract:",
                  dissertation["english_abstract_as_listed"], "", "German abstract:",
                  dissertation["german_abstract_as_listed"], "Defence schedule as listed: " + "; ".join(dissertation["defence_schedule_as_listed"]),
                  dissertation["schedule_note"]])
    evidence(dissertation)
    for key, title in (("publications_and_other_research_outputs", "Complete publications and other research outputs"), ("talks_and_conference_contributions", "Complete talks and conference contributions")):
        heading(title)
        for item in cv[key]:
            lines.extend([f"{item['title']} [{item['id']}]", "Authors: " + "; ".join(item["authors"]),
                          f"Date listed: {item['date_as_listed']}" + (" | UPCOMING AS OF SNAPSHOT; completed presentation not established" if item["date_relation_to_as_of"] == "future" else ""),
                          f"Category: {item['category']}", f"Venue: {item['venue_as_listed']}"])
            if item["page_publication_date_as_listed"]:
                lines.append(f"Website announcement date: {item['page_publication_date_as_listed']}")
            if item["abstract_as_listed"]:
                lines.append("Abstract as listed: " + item["abstract_as_listed"])
            if item["additional_description"]:
                lines.append("Additional website description: " + item["additional_description"])
            for label, value in item.get("additional_source_fields", {}).items():
                lines.append(f"Additional source text: {label}: {value}")
            lines.append("Keywords as listed: " + ", ".join(item["tags_as_listed"]))
            for label, value in item["links"].items():
                lines.append(f"{label}: {value}")
            evidence(item)
    heading("Software, code and datasets")
    for item in cv["software_and_datasets"]:
        lines.extend([f"{item['name_from_url']} | {', '.join(item['link_types_as_listed'])}", item["url"], "Related work: " + ", ".join(item["related_work"])])
        evidence(item)
    heading("Student supervision")
    lines.append("Thesis results below describe supervised student work; they are not sole-author accomplishments by the supervisor.")
    for item in cv["student_supervision"]:
        lines.extend([f"{item['student_name']} | {item['student_program_as_listed']}", f"{period(item)} | {item['location']}",
                      "Topic: " + item["topic"]])
        if item["abstract_as_listed"]:
            lines.append("Student thesis abstract: " + item["abstract_as_listed"])
        if item["student_profile_url"]:
            lines.append("Student profile: " + item["student_profile_url"])
        evidence(item)
    heading("Peer review activities")
    for item in cv["review_activities"]:
        lines.append(f"- {item['venue']} | {item['url']}" + (f" | {item['identifier_as_listed']}" if item["identifier_as_listed"] else ""))
    evidence(cv["review_activities"][0])
    heading("Community engagement")
    for item in cv["community_engagement"]:
        lines.extend([item["title"], item["description"]])
        evidence(item)
    for key, title in (("science_communication", "Science slams and public communication"), ("media_coverage", "Media coverage"), ("additional_portfolio", "Additional portfolio — UAV videography")):
        heading(title)
        for item in cv[key]:
            lines.extend([f"{item['date_as_listed']} | {item['title']}", item["summary"]])
            lines.extend(item["links"])
            evidence(item)
    heading("Data quality notes")
    for item in cv["data_quality_notes"]:
        lines.extend([f"{item['id']}: {item['issue']}", "Handling: " + item["handling"]])
        evidence(item)
    heading("Coverage and maintenance")
    lines.extend(f"- {item}" for item in cv["coverage_notes"])
    lines.append("Record counts: " + json.dumps(cv["record_counts"], ensure_ascii=False))
    lines.append("Rebuild instructions: docx/cv_docx/README.txt. Full source hashes and original award evidence are retained in the matching JSON dossier.")
    return "\n".join(lines).strip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", required=True, type=date.fromisoformat)
    parser.add_argument("--check", action="store_true", help="Verify generated files without writing them")
    parser.add_argument("--cv-only", action="store_true", help="Refresh CV files without regenerating website displays")
    parser.add_argument("--verify-docx", action="store_true", help="Verify curated achievement quotes against original DOCX files")
    args = parser.parse_args()
    if not args.cv_only:
        sync_certification_display(args.check)
        sync_funding_display(args.check)
    award_data = json.loads((ROOT / AWARDS_PATH).read_text(encoding="utf-8"))
    if args.verify_docx:
        verify_docx(award_data)
    cv = build(args.as_of.isoformat())
    outputs = {
        "docx/cv_docx/kevin-riehl-master-cv.json": json.dumps(cv, ensure_ascii=False, indent=2) + "\n",
        "docx/cv_docx/kevin-riehl-master-cv.txt": text_cv(cv),
    }
    if not args.cv_only:
        outputs["content/experience/awards/_index.md"] = awards_page(award_data)
    # Keep any existing top-level copies synchronized after a user's folder reorganization.
    for suffix in ("json", "txt"):
        mirror = f"docx/kevin-riehl-master-cv.{suffix}"
        if (ROOT / mirror).exists():
            outputs[mirror] = outputs[f"docx/cv_docx/kevin-riehl-master-cv.{suffix}"]
    for name, content in outputs.items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_bytes() != content.encode("utf-8"):
                raise SystemExit(f"Generated file is out of date: {name}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
        print(("Checked " if args.check else "Wrote ") + name)
    print(json.dumps(cv["record_counts"], indent=2))


if __name__ == "__main__":
    main()
