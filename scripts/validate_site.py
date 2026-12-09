"""Validate generated markup, routes, content parity, and publication inputs."""

import argparse
import concurrent.futures
import json
import re
import subprocess
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from struct import unpack
from urllib.error import HTTPError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

from build_site import ASSETS, AVATAR, DIST, NAV, OG_COVER, ORIGIN, ROOT, ROUTES, SITE, SITE_SCRIPT, STYLESHEET, THEME_SCRIPT

PAGES = {"en": "index.html", "zh-TW": "zh-TW/index.html"}
ALTERNATES = {**{code: ORIGIN + route for code, route in ROUTES.items()}, "x-default": ORIGIN}
CSP = ("default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self'; "
       "base-uri 'none'; form-action 'none'")
APPROVED_CONTACTS = {
    "GitHub": "https://github.com/Junwu0615",
    "LinkedIn": "https://www.linkedin.com/in/pc-wu-16a1602a7/",
    "Cake": "https://www.cake.me/me/Ping-Chun-Wu",
}
FEATURED_EVIDENCE = {
    "platform-genesis": (
        "5 seconds", "5 秒",
        "Platform-Genesis/blob/41ed0065ca1c873a8e0e865190640cf1e09e0657/"
        "docs/K8s-Resiliency-Availability-Validation.md#tier-6--control-plane-ha",
    ),
    "ai-driven-sdlc": (
        "1 success / 1 conflict", "1 成功 / 1 衝突",
        "AI-Driven-SDLC/blob/a0432560bb92846ccc6758dcde1a68c2639d51c3/"
        "docs/demo/README.md#v-scenario-03--concurrent-decisions",
    ),
}
ARCHIVE_PREVIEW = [
    "Airflow-E2E-DevEnv", "PC-Bot-With-GenAI", "My-Win-Apps", "Database-Template",
    "Forex-Get-Quotes",
]
SECRET = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"(?:AKIA|ASIA)[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"https?://[^/\s@]+:[^/\s@]+@|(?:sk|xox[baprs])-[A-Za-z0-9_-]{24,}"
)
PRIVATE = re.compile(
    r"mailto:|tel:|[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}|"
    r"(?<!\d)(?:09\d{8}|\+886[\s-]?\d[\d -]{7,12})(?!\d)|"
    r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
    re.I,
)
REMOTE_CSS = re.compile(r"@import|url\(", re.I)
REMOTE_JS = re.compile(r"\b(?:fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon|eval)\b|https?://")


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.body_text = []
        self.wordmark_text = []
        self.contact_links = []
        self._in_body = False
        self._in_wordmark = False
        self._in_contact = False
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        require(len(values) == len(attributes), f"Duplicate attribute on {tag}")
        self.tags.append((tag, values))
        if tag == "body":
            self._in_body = True
        if tag == "footer":
            self._in_contact = values.get("id") == "contact"
        if tag == "a":
            self._in_wordmark = values.get("class") == "wordmark"
            if self._in_contact:
                self.contact_links.append(values.get("href"))

    def handle_endtag(self, tag):
        if tag == "body":
            self._in_body = False
        if tag == "a":
            self._in_wordmark = False
        if tag == "footer":
            self._in_contact = False

    def handle_data(self, data):
        if self._in_body and data.strip():
            self.body_text.append(data.strip())
        if self._in_wordmark:
            self.wordmark_text.append(data)

    def matching(self, tag, **filters):
        return [
            attributes for name, attributes in self.tags if name == tag
            and all(attributes.get(key) == value for key, value in filters.items())
        ]

    def values(self, tag, attribute):
        return [values[attribute] for values in self.matching(tag) if attribute in values]


def local_target(route, href):
    url = urlsplit(urljoin(ORIGIN + route, href))
    path = unquote(url.path).lstrip("/")
    if not path or path.endswith("/"):
        path += "index.html"
    return path, unquote(url.fragment)


def check_page(page, locale, pages, site_files):
    route = ROUTES[locale]
    require(page.values("html", "lang") == [locale], f"Wrong HTML language in {route}")
    require(len(page.matching("main")) == len(page.matching("h1")) == 1, f"Missing main/h1 in {route}")
    require(len(page.matching("header")) >= 1 and len(page.matching("footer")) == 1, f"Missing landmarks in {route}")
    prefix = "../" if route else "./"
    scripts = page.matching("script")
    require(len(scripts) == 2 and [script.get("src") for script in scripts] ==
            [prefix + THEME_SCRIPT, prefix + SITE_SCRIPT], "Unexpected scripts")
    require(not ({"defer", "async"} & scripts[0].keys()) and "defer" in scripts[1] and
            not page.matching("style"), "Unexpected script timing or inline styles")
    stylesheets = page.matching("link", rel="stylesheet")
    require([stylesheet.get("href") for stylesheet in stylesheets] == [prefix + STYLESHEET],
            "Expected one local stylesheet")
    require(page.tags.index(("script", scripts[0])) < page.tags.index(("link", stylesheets[0])),
            "Theme initialization must precede the stylesheet")
    require(page.matching("link", rel="icon") ==
            [{"rel": "icon", "type": "image/png", "sizes": "96x96", "href": prefix + AVATAR}],
            "Unexpected favicon")
    require(page.matching("img") ==
            [{"src": prefix + AVATAR, "alt": "", "width": "36", "height": "36"}],
            "Unexpected avatar")
    policies = page.matching("meta", **{"http-equiv": "Content-Security-Policy"})
    require(len(policies) == 1 and policies[0].get("content") == CSP, "Unexpected CSP")
    anchors = [attrs["id"] for _, attrs in page.tags if "id" in attrs]
    require(len(anchors) == len(set(anchors)) and set(NAV) <= set(anchors), f"Malformed section IDs in {route}")
    require(page.matching("a")[0].get("href") == "#main", "First link must skip to main")
    canonical = [attrs["href"] for attrs in page.matching("link", rel="canonical")]
    require(canonical == [ORIGIN + route], f"Incorrect canonical in {route}")
    for attribute, name, expected in (
        ("property", "og:image", ORIGIN + OG_COVER),
        ("property", "og:image:type", "image/png"),
        ("name", "twitter:image", ORIGIN + OG_COVER),
    ):
        values = [meta.get("content") for meta in page.matching("meta", **{attribute: name})]
        require(values == [expected], f"Incorrect {name} in {locale}")
    alternates = page.matching("link", rel="alternate")
    require(len(alternates) == 3 and {a["hreflang"]: a["href"] for a in alternates} == ALTERNATES,
            f"Incorrect alternates in {route}")
    switchers = {a["hreflang"]: a for a in page.matching("a") if "hreflang" in a}
    require(set(switchers) == set(ROUTES), "Missing language switcher")
    for target_locale, attributes in switchers.items():
        require(local_target(route, attributes["href"]) == (PAGES[target_locale], ""), "Wrong switch destination")
        require(attributes.get("aria-current") == ("page" if target_locale == locale else None),
                "Incorrect active language")
    outbound = set()
    for tag, attributes in page.tags:
        require(not any(key.startswith("on") or key in {"style", "srcset", "target"} for key in attributes),
                f"Unexpected attribute on {tag}")
        require(tag not in {"iframe", "object", "embed", "base", "audio", "video", "form"}, f"Unexpected {tag}")
        for attribute in ("aria-labelledby", "aria-controls"):
            for reference in attributes.get(attribute, "").split():
                require(reference in anchors, f"Unknown {attribute} reference: {reference}")
        if tag == "link" and attributes.get("rel") in {"canonical", "alternate"}:
            continue
        for key in ("href", "src"):
            if key not in attributes:
                continue
            url = attributes[key]
            parsed = urlsplit(url)
            if parsed.netloc or parsed.scheme:
                require(tag == "a" and parsed.scheme == "https" and not parsed.username and
                        (parsed.netloc in {"github.com", "junwu0615.github.io"} or
                         url in APPROVED_CONTACTS.values()), "Unexpected external URL")
                outbound.add(url)
                continue
            require(not url.startswith("/"), f"Local URL must be relative: {url}")
            target, fragment = local_target(route, url)
            require(target in site_files, f"Missing local target: {url}")
            if fragment:
                require(target in pages and any(attrs.get("id") == fragment for _, attrs in pages[target].tags),
                        f"Missing anchor: {url}")
    return outbound


def check_content(pages, outbound, data):
    require(data["contacts"] == APPROVED_CONTACTS, "Professional contacts differ from approved URLs")
    sites = {project["site"] for project in data["featured"]}
    repositories = {project["repo"] for project in data["featured"]}
    evidence = {project["evidenceUrl"] for project in data["featured"]}
    require([project["id"] for project in data["featured"]] == list(FEATURED_EVIDENCE),
            "Featured evidence projects differ from approved scope")
    for project in data["featured"]:
        english, chinese, path = FEATURED_EVIDENCE[project["id"]]
        require(project["evidenceUrl"] == "https://github.com/Junwu0615/" + path and
                project["evidence"]["metric"] == {"en": english, "zh-TW": chinese},
                f"Incorrect validation metric or source for {project['id']}")
    archive_urls = {project["url"] for project in data["archive"]}
    approved_scale = {"en": "TB-scale", "zh-TW": "TB 級"}
    expected_metrics = [
        ("release-prep", 60, 5), ("deployment", 180, 30), ("processing-scale", approved_scale, None),
        ("enterprise-dags", "100+", None), ("data-systems", 8, None),
    ]
    actual_metrics = [
        (metric["id"], metric.get("before", metric.get("count", metric.get("scale"))), metric.get("after"))
        for metric in data["metrics"]
    ]
    require(actual_metrics == expected_metrics, "Professional outcomes differ from approved scope")
    en, zh = (pages[PAGES[code]] for code in ROUTES)
    require(en.tags and [(tag, a.get("id")) for tag, a in en.tags] ==
            [(tag, a.get("id")) for tag, a in zh.tags], "Locale structure differs")
    shared_links = repositories | evidence | archive_urls | set(APPROVED_CONTACTS.values())
    for locale in ROUTES:
        localized_sites = {
            project.get("localizedSite", {}).get(locale, project["site"]) for project in data["featured"]
        }
        require(outbound[locale] == localized_sites | shared_links,
                f"Unexpected or missing outbound links in {locale}")
        page = pages[PAGES[locale]]
        require(page.values("button", "data-filter-value") == list(data["categories"]), "Archive filters differ")
        require(page.values("li", "data-metric") == [item[0] for item in expected_metrics], "Missing outcome")
        require(len(page.matching("article", **{"class": "capability"})) == 6, "Expected six capabilities")
        require(len(page.matching("ol", **{"class": "experience-list"})) == 1, "Missing experience list")
        text = (DIST / PAGES[locale]).read_text(encoding="utf-8")
        check_polish(page, text, data, locale)
        stages = re.findall(r'<li class="experience-stage">(.*?)</ul>\s*</li>', text, re.S)
        require(len(stages) == len(data["experience"]) == 3, "Expected three experience stages")
        for stage, markup, stack_size in zip(data["experience"], stages, (6, 7, 7)):
            blocks = [unescape(value) for value in re.findall(r'<(?:h3|p|li)[^>]*>([^<]+)<', markup)]
            stack = stage["stack"][locale]
            require(len(stack) == stack_size and blocks == [
                stage["focus"][locale], stage["title"][locale], stage["contribution"][locale],
                data["labels"][locale]["technicalStack"], *stack,
            ], f"Experience fields differ in {locale}")
        identity = data["labels"][locale]["identity"]
        require("".join(page.wordmark_text).strip() == identity and page.body_text.count(identity) == 1,
                "Expected one visible identity in the wordmark")
        require(page.contact_links == [APPROVED_CONTACTS["LinkedIn"], APPROVED_CONTACTS["Cake"], "#top"],
                "Unexpected links in the contact footer")
        toggles = page.matching("button", **{"class": "theme-toggle"})
        require(len(toggles) == 1 and toggles[0].get("aria-label") == data["labels"][locale]["themeToDark"] and
                toggles[0].get("data-to-light") == data["labels"][locale]["themeToLight"],
                "Missing localized theme action")
        minute = data["labels"][locale]["minutes"]
        direction = data["labels"][locale]["fromTo"]
        expected_values = [f"{before} {direction} {after} {minute}" for _, before, after in expected_metrics[:2]]
        expected_values.extend((approved_scale[locale], "100+", "8"))
        values = re.findall(r'<div class="metric-value">([^<]+)</div>', text)
        require(values == expected_values, f"Displayed outcome values differ in {locale}")
        notes = re.findall(r'<div class="metric-note">([^<]+)</div>', text)
        require(len(notes) == len(expected_metrics) and "91.7%" in notes[0] and "83.3%" in notes[1] and
                [unescape(note) for note in notes[2:]] == [metric["note"][locale] for metric in data["metrics"][2:]],
                f"Displayed outcome notes differ in {locale}")
        require(re.search(r'>EN</a><span aria-hidden="true">/</span><a [^>]+>ZH</a>', text),
                "Expected EN / ZH labels")
    return sites | set().union(*outbound.values())


def check_polish(page, text, data, locale):
    evidence_panels = re.findall(r'<div class="evidence">(.*?)</div>', text, re.S)
    require(len(evidence_panels) == len(FEATURED_EVIDENCE), f"Missing evidence panels in {locale}")
    for panel, project in zip(evidence_panels, data["featured"]):
        fields = [unescape(value) for value in re.findall(r'<(?:p|h4)[^>]*>([^<]+)<', panel)]
        require(fields == [project["evidence"][key][locale] for key in ("metric", "title", "description")] and
                Page(panel).values("a", "href") == [project["evidenceUrl"]],
                f"Incorrect rendered evidence for {project['id']} in {locale}")

    for class_name, field in (("tags capability-stack", "stack"), ("capability-practices", "practices")):
        lists = re.findall(rf'<ul class="{class_name}" role="list">(.*?)</ul>', text, re.S)
        require(len(lists) == 6, f"Missing capability {field} lists")
        for markup, capability in zip(lists, data["capabilities"]):
            entries = [unescape(value) for value in re.findall(r"<li>([^<]+)", markup)]
            require(entries == capability[field], f"Incorrect capability {field} entries")
            if field == "practices":
                require(markup.count('<span aria-hidden="true">&nbsp;·</span>') == len(entries) - 1,
                        "Expected decorative separators between practices")

    archive = {project["name"]: project["category"] for project in data["archive"]}
    expected_names = ARCHIVE_PREVIEW + [name for name in archive if name not in ARCHIVE_PREVIEW]
    names = re.findall(r'<article class="archive-card"[^>]*>\s*<h3>([^<]+)</h3>', text)
    cards = page.matching("article", **{"class": "archive-card"})
    require(data["archivePreview"] == ARCHIVE_PREVIEW and len(data["archive"]) == len(cards) == 16 and
            [unescape(name) for name in names] == expected_names and
            page.values("article", "data-category") == [archive[name] for name in expected_names] and
            ["data-archive-priority" in card for card in cards] ==
            [name in ARCHIVE_PREVIEW for name in expected_names] and
            all("hidden" not in card for card in cards), f"Incorrect archive preview or fallback in {locale}")
    disclosure = page.matching("button", **{"class": "archive-disclosure"})
    labels = data["labels"][locale]
    require(disclosure == [{
        "class": "archive-disclosure", "type": "button", "data-archive-disclosure": None,
        "data-expand-label": labels["archiveExpand"], "data-collapse-label": labels["archiveCollapse"],
        "aria-expanded": "false", "aria-controls": "archive-projects", "hidden": None,
    }], f"Missing localized archive disclosure in {locale}")


def check_privacy(site_files):
    image_paths = set()
    for asset in (AVATAR, OG_COVER):
        source, output = SITE / asset, DIST / asset
        image = source.read_bytes()
        require(len(image) >= 45 and
                image[:16] == bytes.fromhex("89504e470d0a1a0a0000000d49484452") and
                image.endswith(bytes.fromhex("0000000049454e44ae426082")), f"Invalid PNG: {asset}")
        width, height = unpack(">II", image[16:24])
        require(0 < width < 2**31 and 0 < height < 2**31, f"Invalid PNG dimensions: {asset}")
        if asset == AVATAR:
            require((width, height) == (96, 96), "Expected a 96 × 96 PNG avatar")
        require(output.read_bytes() == image, f"Generated image differs from the source: {asset}")
        image_paths.update((source, output))

    output_paths = [DIST / name for name in sorted(site_files)]
    filenames = subprocess.check_output([
        "git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard", "-z"
    ]).decode().split("\0")
    tracked_or_new = [ROOT / name for name in filenames if name and (ROOT / name).is_file()]
    for path in set(output_paths + tracked_or_new) - image_paths:
        require(path.suffix in {".md", ".html", ".css", ".js", ".py", ".sh", ".yml", ".json"} or
                path in {ROOT / ".gitignore", ROOT / "LICENSE"},
                f"Unexpected source file type: {path.relative_to(ROOT)}")
        text = path.read_text(encoding="utf-8")
        require(not SECRET.search(text), f"Potential credential in {path.relative_to(ROOT)}")
        if path in output_paths:
            require(not PRIVATE.search(text), f"Potential private data in {path.relative_to(ROOT)}")
    require(not REMOTE_CSS.search((DIST / STYLESHEET).read_text()), "Unexpected CSS resource")
    for script in (THEME_SCRIPT, SITE_SCRIPT):
        require(not REMOTE_JS.search((DIST / script).read_text()), "Unexpected JavaScript network API")


def check_remote(url):
    request = Request(url, headers={"User-Agent": "Portfolio link validation"})
    try:
        response = urlopen(request, timeout=15)
    except HTTPError as error:
        linkedin_blocked = url == APPROVED_CONTACTS["LinkedIn"] and error.code in {401, 403, 429, 999}
        cake_blocked = url == APPROVED_CONTACTS["Cake"] and error.code == 403
        if linkedin_blocked or cake_blocked:
            return f"NOT EVALUATED: {url} rejected automated verification (HTTP {error.code})"
        raise
    with response:
        requested = urlsplit(url)
        final = urlsplit(response.url)
        approved_hosts = {requested.netloc}
        if url not in APPROVED_CONTACTS.values():
            approved_hosts.update(("github.com", "junwu0615.github.io"))
        require(response.status == 200 and final.scheme == "https" and final.netloc in approved_hosts,
                f"Unexpected redirect/status for {url}")
        if url in APPROVED_CONTACTS.values() and final.path.rstrip("/") != requested.path.rstrip("/"):
            if url == APPROVED_CONTACTS["LinkedIn"]:
                return f"NOT EVALUATED: {url} redirected away from the public profile"
            raise ValueError(f"Unexpected profile destination for {url}")
        fragment = requested.fragment
        if fragment:
            page = Page(response.read().decode())
            require(any(a.get("id") in {fragment, "user-content-" + fragment} or a.get("name") == fragment
                        for _, a in page.tags), f"Missing external fragment: {url}")
    return f"PASS: {url}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--links", action="store_true", help="Check approved outbound destinations over HTTPS")
    args = parser.parse_args()
    files = {path.relative_to(DIST).as_posix() for path in DIST.rglob("*") if path.is_file()}
    require(files == set(PAGES.values()) | set(ASSETS), f"Unexpected or missing artifact files: {sorted(files)}")
    require(not any(path.is_symlink() for path in DIST.rglob("*")), "Symlinks are excluded from publication")
    pages = {name: Page((DIST / name).read_text(encoding="utf-8")) for name in PAGES.values()}
    outbound = {locale: check_page(pages[name], locale, pages, files) for locale, name in PAGES.items()}
    data = json.loads((ROOT / "site/content.json").read_text(encoding="utf-8"))
    links = check_content(pages, outbound, data)
    check_privacy(files)
    print("PASS: artifact scope, routes, local links, anchors, parity, social image metadata, "
          "privacy and runtime resources")
    if args.links:
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
            for result in executor.map(check_remote, sorted(links)):
                print(result)
    else:
        print("NOT EVALUATED: external link reachability (use --links)")


if __name__ == "__main__":
    main()
