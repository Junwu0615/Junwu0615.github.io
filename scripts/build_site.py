"""Render the bilingual static portfolio with the Python standard library."""

import json
import shutil
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DIST = ROOT / "dist"
ORIGIN = "https://junwu0615.github.io/"
ROUTES = {"en": "", "zh-TW": "zh-TW/"}
NAV = ("featured", "capabilities", "experience", "philosophy", "archive", "contact")
STYLESHEET = "assets/css/site.css"
THEME_SCRIPT = "assets/js/theme.js"
SITE_SCRIPT = "assets/js/site.js"
AVATAR = "assets/images/github-avatar.png"
OG_COVER = "assets/images/og-cover.png"
ASSETS = (STYLESHEET, THEME_SCRIPT, SITE_SCRIPT, AVATAR, OG_COVER)


def project_link(url, label, name, classes="text-link"):
    return (
        f'<a class="{classes}" href="{escape(url)}" aria-label="{label} · {name}">'
        f'{label} <span aria-hidden="true">↗</span></a>'
    )


def render_project(project, labels, locale, translate):
    name = escape(project["name"])
    project_id = escape(project["id"])
    website = project.get("localizedSite", {}).get(locale, project["site"])
    skills = "".join(f"<li>{escape(skill)}</li>" for skill in project["skills"][locale])
    evidence = project["evidence"]
    evidence_link = project_link(project["evidenceUrl"], labels["evidenceLink"], name)
    website_link = project_link(website, labels["website"], name, "button primary")
    source_link = project_link(project["repo"], labels["projectRepository"], name, "button secondary")
    return f"""
        <article class="project-card" id="{project_id}" aria-labelledby="{project_id}-title">
          <header class="project-heading">
            <p>{translate(project["kind"])}</p>
            <h3 id="{project_id}-title">{name}</h3>
          </header>
          <div class="project-body">
            <dl>
              <div><dt>{labels["challenge"]}</dt><dd>{translate(project["challenge"])}</dd></div>
              <div><dt>{labels["approach"]}</dt><dd>{translate(project["approach"])}</dd></div>
            </dl>
            <div class="evidence">
              <p class="evidence-metric">{translate(evidence["metric"])}</p>
              <h4>{translate(evidence["title"])}</h4>
              <p class="evidence-description">{translate(evidence["description"])}</p>
              {evidence_link}
            </div>
            <ul class="tags" role="list">{skills}</ul>
          </div>
          <div class="project-links">{website_link}{source_link}</div>
        </article>"""


def render_capability(item, labels, translate):
    stack = "".join(f"<li>{escape(tag)}</li>" for tag in item["stack"])
    separator = '<span aria-hidden="true">&nbsp;·</span>'
    practices = " ".join(
        f"<li>{escape(practice)}{separator if index < len(item['practices']) - 1 else ''}</li>"
        for index, practice in enumerate(item["practices"])
    )
    return f"""
        <article class="capability">
          <h3>{translate(item["name"])}</h3>
          <p>{translate(item["description"])}</p>
          <dl class="capability-details">
            <dt>{labels["capabilityStack"]}</dt>
            <dd><ul class="tags capability-stack" role="list">{stack}</ul></dd>
            <dt>{labels["engineeringPractices"]}</dt>
            <dd><ul class="capability-practices" role="list">{practices}</ul></dd>
          </dl>
        </article>"""


def render_experience(stage, labels, locale, translate):
    stack = "".join(f"<li>{escape(technology)}</li>" for technology in stage["stack"][locale])
    return f"""
          <li class="experience-stage">
            <h3>{translate(stage["focus"])}</h3>
            <p class="experience-role">{translate(stage["title"])}</p>
            <p>{translate(stage["contribution"])}</p>
            <p class="experience-stack">{labels["technicalStack"]}</p>
            <ul class="tags" role="list">{stack}</ul>
          </li>"""


def render_metric(metric, labels, locale, translate):
    if "before" in metric:
        before, after = metric["before"], metric["after"]
        value = f"{before} {labels['fromTo']} {after} {labels['minutes']}"
        reduction = (before - after) / before
        note = f"{reduction:.1%} {labels['reduction']}"
        if locale == "zh-TW":
            note = f"{labels['reduction']} {reduction:.1%}"
    else:
        value = translate(metric["scale"]) if "scale" in metric else escape(str(metric["count"]))
        note = translate(metric["note"])
    return f"""
              <li data-metric="{escape(metric["id"])}">
                <div class="metric-value">{value}</div>
                <strong>{translate(metric["name"])}</strong>
                <div class="metric-note">{note}</div>
              </li>"""


def render_archive(project, labels, translate, priority):
    category = escape(project["category"])
    name = escape(project["name"])
    source = project_link(project["url"], labels["source"], name)
    return f"""
        <article class="archive-card" data-category="{category}"{' data-archive-priority' if priority else ''}>
          <h3>{name}</h3>
          <p class="stack">{escape(project["stack"])}</p>
          <p>{translate(project["description"])}</p>
          {source}
        </article>"""


def render_page(template, data, locale):
    def translate(message):
        return escape(message[locale])

    labels = {
        key: escape(value) for key, value in data["labels"][locale].items()
        if isinstance(value, str)
    }
    prefix = "../" if ROUTES[locale] else "./"
    languages = []
    for code, name in (("en", "EN"), ("zh-TW", "ZH")):
        current = ' aria-current="page"' if locale == code else ""
        languages.append(
            f'<a href="{prefix}{ROUTES[code]}" hreflang="{code}" lang="{code}"{current}>{name}</a>'
        )
    tracks = []
    for track in ("platform", "delivery"):
        connector = '<span class="track-connector" aria-hidden="true">×</span>'
        steps = "".join(
            f"<li>{connector if index else ''}{escape(step)}</li>"
            for index, step in enumerate(data["labels"][locale][track + "Steps"])
        )
        tracks.append(f'<div class="track"><p>{labels[track]}</p><ol role="list">{steps}</ol></div>')

    capabilities = (
        render_capability(item, labels, translate)
        for item in data["capabilities"]
    )
    experience = (
        render_experience(item, labels, locale, translate)
        for item in data["experience"]
    )
    buttons = (
        f'<button type="button" data-filter-value="{escape(key)}" '
        f'aria-pressed="{str(key == "all").lower()}">{translate(name)}</button>'
        for key, name in data["categories"].items()
    )
    contact_links = (
        f'<li><a class="text-link" href="{escape(url)}">{escape(platform)} '
        '<span aria-hidden="true">↗</span></a></li>'
        for platform, url in data["contacts"].items() if platform != "GitHub"
    )
    archive = {project["name"]: project for project in data["archive"]}
    preview = data["archivePreview"]
    archive_cards = [
        render_archive(archive[name], labels, translate, priority=True) for name in preview
    ]
    archive_cards.extend(
        render_archive(project, labels, translate, priority=False)
        for name, project in archive.items() if name not in preview
    )
    return template.substitute(
        **labels,
        lang=locale,
        canonical=ORIGIN + ROUTES[locale],
        prefix=prefix,
        profile=escape(data["contacts"]["GitHub"]),
        contact_links="".join(contact_links),
        nav_links="".join(f'<a href="#{name}">{labels[name]}</a>' for name in NAV),
        language_links='<span aria-hidden="true">/</span>'.join(languages),
        focus_map="".join(tracks),
        projects="".join(render_project(item, labels, locale, translate) for item in data["featured"]),
        capability_cards="\n".join(capabilities),
        experience_items="\n".join(experience),
        metric_items="".join(render_metric(item, labels, locale, translate) for item in data["metrics"]),
        category_buttons="".join(buttons),
        archive_cards="".join(archive_cards),
    )


def build():
    data = json.loads((SITE / "content.json").read_text(encoding="utf-8"))
    template = Template((SITE / "page.html").read_text(encoding="utf-8"))
    pages = {route: render_page(template, data, locale) for locale, route in ROUTES.items()}
    for route, page in pages.items():
        target = DIST / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(page.encode("utf-8"))
    for asset in ASSETS:
        target = DIST / asset
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SITE / asset, target)
    print("Built / and /zh-TW/ in dist/")


if __name__ == "__main__":
    build()
