#!/usr/bin/env python3
"""Generate the static GitHub Pages site from the language folders."""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
WEBSITE_DIR = ROOT / "_website"
TEMPLATES_DIR = WEBSITE_DIR / "templates"
ASSETS_DIR = WEBSITE_DIR / "assets"
ICONS_DIR = ASSETS_DIR / "icons"  # <slug>.svg logos; see icons/CREDITS.md
OUTPUT_DIR = ROOT / "_site"

# Public address of the site, without a trailing slash. Change it if the repo
# is renamed or moves to a custom domain: canonical links, the sitemap and
# social previews are built from it.
SITE_URL = "https://saifulshihab.github.io/hello-world"
SITE_BASE = urlsplit(SITE_URL).path  # "/hello-world"
SITE_NAME = "Hello World in Every Language"
REPO_URL = "https://github.com/saifulshihab/hello-world"
AUTHOR_NAME = "Saiful Islam (Shihab)"
AUTHOR_URL = "https://github.com/saifulshihab"
# Paste the content value of Google Search Console's HTML-tag verification here.
GOOGLE_SITE_VERIFICATION = "Fc5pCpw9O9Ffy56dcrdTBPeZe6Exzbdv5cvybD1rFH4"
OG_IMAGE = "assets/og-image.png"  # 1200x630 social preview, relative to SITE_URL
REQUIRED_SECTIONS = (
    "Hello, World!",
    "How it works",
    "What you can build",
    "Good to know",
    "Links",
)

# Map README code-fence tags to Pygments lexer aliases where they differ.
LEXER_ALIASES = {
    "asm": "nasm",
    "bat": "batch",
    "lisp": "common-lisp",
    "objc": "objective-c",
    "raku": "perl6",
}

CODE_BLOCK_RE = re.compile(r"```([^\n]*)\n(.*?)\n```", re.DOTALL)
FILE_RE = re.compile(r"\*\*File:\*\*\s*\[`([^`]+)`\]\(([^)]+)\)")
RUN_RE = re.compile(r"\*\*Run:\*\*\s*(.+)")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
CARD_CODE_LINES = 8  # longer snippets fade out on the index cards

# Logos that are black or navy; dark mode inverts them so they stay visible.
DARK_LOGOS = {"awk", "bash", "coffeescript", "crystal", "haskell", "lua", "rust", "solidity"}

# Languages whose program does not print exactly "Hello, World!" to a terminal,
# so their page shows no output line.
NO_PLAIN_OUTPUT = {
    "html",  # shows a heading in the browser
    "objective-c",  # NSLog adds a timestamp and process name
    "solidity",  # emits a Greeting event when called
}

# Letters for languages without a logo in ICONS_DIR (default: first two).
ICON_LETTERS = {
    "ada": "Ada",  # these logos are lettering, unreadable at icon size
    "applescript": "AS",
    "assembly-x86-64": "asm",
    "batch": "bat",
    "brainfuck": "bf",
    "cobol": "CBL",
    "common-lisp": "CL",
    "forth": "Fth",
    "groovy": "Gr",
    "mojo": "Mo",
    "objective-c": "OC",
    "pascal": "Pas",
    "raku": "Ra",
    "scheme": "Scm",
    "smalltalk": "St",
    "sql": "SQL",
    "tcl": "Tcl",
    "vbscript": "VBS",
}


@dataclass
class Language:
    slug: str
    name: str
    intro: str
    code_tag: str
    code: str
    file_label: str
    file_href: str
    run_markdown: str
    how_markdown: str
    build_items: list[str]
    good_items: list[str]
    link_items: list[str]


def split_sections(text: str) -> tuple[str, str, dict[str, str]]:
    lines = text.splitlines()
    title = ""
    intro_lines: list[str] = []
    sections: dict[str, list[str]] = {}
    current: str | None = None

    for line in lines:
        if line.startswith("## "):
            current = line[3:].strip()
            sections.setdefault(current, [])
        elif line.startswith("# ") and not title and current is None:
            title = line[2:].strip()
        elif current is None:
            intro_lines.append(line)
        else:
            sections[current].append(line)

    return (
        title,
        "\n".join(intro_lines).strip(),
        {key: "\n".join(value).strip() for key, value in sections.items()},
    )


def bullet_items(section: str) -> list[str]:
    items = []
    for line in section.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            items.append(stripped[2:].strip())
    return items


def load_language(lang_dir: Path) -> Language:
    readme = lang_dir / "README.md"
    if not readme.is_file():
        raise ValueError(f"{lang_dir.name}: missing README.md")

    name, intro, sections = split_sections(readme.read_text(encoding="utf-8"))
    missing = [section for section in REQUIRED_SECTIONS if section not in sections]
    if missing:
        raise ValueError(
            f"{lang_dir.name}/README.md: missing sections: {', '.join(missing)}"
        )

    hello = sections["Hello, World!"]
    code_match = CODE_BLOCK_RE.search(hello)
    if not code_match:
        raise ValueError(f"{lang_dir.name}/README.md: no fenced code block")
    file_match = FILE_RE.search(hello)
    if not file_match:
        raise ValueError(f"{lang_dir.name}/README.md: missing **File:** link")
    run_match = RUN_RE.search(hello)
    if not run_match:
        raise ValueError(f"{lang_dir.name}/README.md: missing **Run:** line")

    file_label, file_href = file_match.group(1), file_match.group(2)
    if not (lang_dir / file_href).is_file():
        raise ValueError(
            f"{lang_dir.name}/README.md: linked source file not found: {file_href}"
        )

    # READMEs separate multiple links with "·"; render each link as its own pill.
    link_items = []
    for item in bullet_items(sections["Links"]):
        for part in item.split("·"):
            part = part.strip()
            if part:
                link_items.append(part)

    return Language(
        slug=lang_dir.name,
        name=name or lang_dir.name,
        intro=intro,
        code_tag=code_match.group(1).strip(),
        code=code_match.group(2),
        file_label=file_label,
        file_href=file_href,
        run_markdown=run_match.group(1).strip(),
        how_markdown=sections["How it works"],
        build_items=bullet_items(sections["What you can build"]),
        good_items=bullet_items(sections["Good to know"]),
        link_items=link_items,
    )


def render_inline(text: str) -> str:
    """Render the small Markdown subset used in README list items."""
    escaped = html.escape(text, quote=False)
    placeholders: list[str] = []

    def stash_code(match: re.Match) -> str:
        placeholders.append(f"<code>{match.group(1)}</code>")
        return f"\x00{len(placeholders) - 1}\x00"

    def render_link(match: re.Match) -> str:
        # The text is already escaped except for quotes, which matter in href.
        href = match.group(2).replace('"', "&quot;")
        return f'<a href="{href}">{match.group(1)}</a>'

    escaped = CODE_SPAN_RE.sub(stash_code, escaped)
    escaped = LINK_RE.sub(render_link, escaped)
    escaped = BOLD_RE.sub(r"<strong>\1</strong>", escaped)
    for index, code in enumerate(placeholders):
        escaped = escaped.replace(f"\x00{index}\x00", code)
    return escaped


def plain_text(markdown: str) -> str:
    text = LINK_RE.sub(lambda m: m.group(1), markdown)
    return text.replace("**", "").replace("`", "")


def how_it_works_html(lang: Language) -> str:
    """Render the README's "How it works": paragraphs and "- " bullet lists."""
    parts = []
    for block in re.split(r"\n\s*\n", lang.how_markdown.strip()):
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if lines and all(line.startswith("- ") for line in lines):
            parts.append(render_list(bullet_items(block), "feature-list how-list"))
        elif lines:
            parts.append(f"<p>{render_inline(' '.join(lines))}</p>")
    if not parts:
        raise ValueError(f"{lang.slug}/README.md: \"How it works\" is empty")
    return "\n  ".join(parts)


def render_list(items: list[str], css_class: str) -> str:
    if not items:
        return ""
    rendered = "\n".join(f"    <li>{render_inline(item)}</li>" for item in items)
    return f'<ul class="{css_class}">\n{rendered}\n  </ul>'


def icon_html(slug: str, name: str, root: str, lazy: bool = True) -> str:
    """The language's logo in its own colours, or a letter tile when it has none."""
    if (ICONS_DIR / f"{slug}.svg").is_file():
        loading = 'loading="lazy" ' if lazy else ""
        # Linked rather than inlined: logos reuse gradient ids that would clash.
        css_class = "lang-icon lang-icon-dark-logo" if slug in DARK_LOGOS else "lang-icon"
        return (
            f'<span class="{css_class}">'
            f'<img src="{root}/assets/icons/{slug}.svg" alt="" width="20" height="20" '
            f'{loading}decoding="async"></span>'
        )
    letters = ICON_LETTERS.get(slug, name[:2])
    # Drawn by CSS from data-letters, so the letters stay out of the heading text
    # that search engines read (aria-hidden only hides them from screen readers).
    return (
        '<span class="lang-icon lang-icon-letters" aria-hidden="true" '
        f'data-letters="{html.escape(letters, quote=True)}"></span>'
    )


def page_title(lang: Language) -> str:
    return f"Hello World in {lang.name}: Code and How to Run It"


def page_description(lang: Language) -> str:
    """A complete sentence per page, adding the intro when it fits in ~160 characters."""
    base = (
        f'The "Hello, World!" program in {lang.name}, the command to run it, '
        f"and what {lang.name} is used for."
    )
    combined = f"{base} {lang.intro}"
    return combined if len(combined) <= 160 else base


def json_ld(data: dict) -> str:
    text = json.dumps(data, ensure_ascii=False, indent=None)
    text = text.replace("<", "\\u003c")  # code samples must not open or close tags
    return f'  <script type="application/ld+json">{text}</script>\n'


def output_html(slug: str) -> str:
    if slug in NO_PLAIN_OUTPUT:
        return ""
    return (
        '<div class="run-row output-row">\n'
        '      <span class="run-label">Output</span>\n'
        '      <samp class="run-cmd">Hello, World!</samp>\n'
        "    </div>"
    )


def sitemap_xml(paths: list[str]) -> str:
    urls = "\n".join(
        f"  <url><loc>{html.escape(SITE_URL + '/' + path)}</loc></url>" for path in paths
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n"
    )


def run_copy_button(run_markdown: str) -> str:
    """Copy button for the first command in the run line, if it has one."""
    match = CODE_SPAN_RE.search(run_markdown)
    if not match:
        return ""
    command = html.escape(match.group(1), quote=True)
    return (
        f'<button class="copy-btn" type="button" data-copy-text="{command}" '
        'aria-label="Copy run command">Copy</button>'
    )


def highlight_code(code: str, tag: str) -> str:
    try:
        from pygments import highlight
        from pygments.formatters import HtmlFormatter
        from pygments.lexers import get_lexer_by_name
        from pygments.util import ClassNotFound
    except ImportError:
        return html.escape(code)

    alias = LEXER_ALIASES.get(tag, tag)
    try:
        lexer = get_lexer_by_name(alias)
    except ClassNotFound:
        return html.escape(code)
    return highlight(code, lexer, HtmlFormatter(nowrap=True)).rstrip("\n")


def pygments_css() -> str:
    try:
        from pygments.formatters import HtmlFormatter
    except ImportError:
        return ""
    try:
        formatter = HtmlFormatter(style="monokai")
    except Exception:
        formatter = HtmlFormatter()
    return formatter.get_style_defs(".code-block") + "\n"


def minify_css(css: str) -> str:
    """Strip comments and spacing. Safe for this site's CSS (no tricky strings)."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    return css.replace(";}", "}").strip() + "\n"


def write_hashed(directory: Path, stem: str, suffix: str, data: str | bytes) -> str:
    """Write data as stem.<hash>.suffix so browsers refetch it whenever it changes.

    Favicons need this most: browsers keep them in a separate, long-lived cache.
    """
    raw = data.encode("utf-8") if isinstance(data, str) else data
    name = f"{stem}.{hashlib.sha256(raw).hexdigest()[:10]}.{suffix}"
    (directory / name).write_bytes(raw)
    return name


def language_dirs() -> list[Path]:
    return sorted(
        (
            p
            for p in ROOT.iterdir()
            if p.is_dir()
            and not p.name.startswith((".", "_"))  # skips _scripts, _website, _site
        ),
        key=lambda p: p.name,
    )


def build() -> int:
    languages = [load_language(directory) for directory in language_dirs()]
    count = len(languages)

    base_tpl = Template((TEMPLATES_DIR / "base.html").read_text(encoding="utf-8"))
    index_tpl = Template((TEMPLATES_DIR / "index.html").read_text(encoding="utf-8"))
    language_tpl = Template(
        (TEMPLATES_DIR / "language.html").read_text(encoding="utf-8")
    )
    not_found_tpl = Template((TEMPLATES_DIR / "404.html").read_text(encoding="utf-8"))

    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True)
    assets_out = OUTPUT_DIR / "assets"
    shutil.copytree(
        ASSETS_DIR,
        assets_out,
        ignore=shutil.ignore_patterns(
            "style.css", "app.js", "favicon.svg", "apple-touch-icon.png"
        ),
    )
    favicon_file = write_hashed(
        assets_out, "favicon", "svg", (ASSETS_DIR / "favicon.svg").read_bytes()
    )
    touch_icon_file = write_hashed(
        assets_out,
        "apple-touch-icon",
        "png",
        (ASSETS_DIR / "apple-touch-icon.png").read_bytes(),
    )
    css_file = write_hashed(
        assets_out,
        "site",
        "css",
        minify_css(pygments_css() + (ASSETS_DIR / "style.css").read_text("utf-8")),
    )
    js_file = write_hashed(
        assets_out, "app", "js", (ASSETS_DIR / "app.js").read_text("utf-8")
    )
    og_image = f"{SITE_URL}/{OG_IMAGE}"
    site_ld = {"@type": "WebSite", "name": SITE_NAME, "url": f"{SITE_URL}/"}

    def write_page(
        path: Path,
        title: str,
        description: str,
        content: str,
        root: str,
        home: str,
        canonical_path: str | None,
        og_type: str = "website",
        structured: list[dict] | None = None,
    ) -> None:
        head = []
        if canonical_path is None:
            head.append('  <meta name="robots" content="noindex">')
        else:
            url = html.escape(f"{SITE_URL}/{canonical_path}", quote=True)
            head.append(f'  <link rel="canonical" href="{url}">')
            head.append(f'  <meta property="og:url" content="{url}">')
        if GOOGLE_SITE_VERIFICATION:
            token = html.escape(GOOGLE_SITE_VERIFICATION, quote=True)
            head.append(f'  <meta name="google-site-verification" content="{token}">')
        ld = ""
        if structured:
            ld = json_ld({"@context": "https://schema.org", "@graph": structured})
        page = base_tpl.substitute(
            title=html.escape(title),
            description=html.escape(description, quote=True),
            head_meta="\n".join(head),
            site_name=html.escape(SITE_NAME),
            og_type=og_type,
            og_image=og_image,
            css_file=css_file,
            js_file=js_file,
            favicon_file=favicon_file,
            touch_icon_file=touch_icon_file,
            json_ld=ld,
            root=root,
            home=home,
            repo_url=REPO_URL,
            author_name=html.escape(AUTHOR_NAME),
            author_url=AUTHOR_URL,
            count=count,
            content=content,
        )
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page, encoding="utf-8")

    # ----- Index page -----
    cards = []
    for lang in languages:
        search_text = " ".join(
            [
                lang.name,
                lang.intro,
                plain_text(" ".join(lang.build_items)),
                plain_text(" ".join(lang.good_items)),
                lang.file_label,
            ]
        ).lower()
        code_class = "code-block card-code"
        if len(lang.code.splitlines()) > CARD_CODE_LINES:
            code_class += " is-clipped"
        cards.append(
            f'<li class="card" data-search="{html.escape(search_text, quote=True)}">\n'
            '      <div class="card-head">\n'
            '        <h2 class="card-title">'
            f'{icon_html(lang.slug, lang.name, ".")}'
            f'<a class="card-link" href="./{lang.slug}/">'
            '<span class="visually-hidden">Hello, World! in </span>'
            f"{html.escape(lang.name)}</a></h2>\n"
            f'        <span class="card-file">{html.escape(lang.file_label)}</span>\n'
            "      </div>\n"
            f'      <pre class="{code_class}"><code>'
            f"{highlight_code(lang.code, lang.code_tag)}</code></pre>\n"
            "    </li>"
        )

    index_content = index_tpl.substitute(
        count=count,
        cards="\n    ".join(cards),
    )
    home_description = (
        f'Minimal "Hello, World!" programs in {count} programming languages, '
        "from Python and Rust to COBOL and Zig, with the command to run each "
        "and what the language is used for."
    )
    write_page(
        OUTPUT_DIR / "index.html",
        title=f"Hello World in Every Programming Language ({count} Examples)",
        description=home_description,
        content=index_content,
        root=".",
        home="./",
        canonical_path="",
        structured=[
            {**site_ld, "description": home_description, "inLanguage": "en"},
            {
                "@type": "ItemList",
                "name": f"Hello, World! in {count} programming languages",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i + 1,
                        "name": lang.name,
                        "url": f"{SITE_URL}/{lang.slug}/",
                    }
                    for i, lang in enumerate(languages)
                ],
            },
        ],
    )

    # ----- Language pages -----
    for i, lang in enumerate(languages):
        prev_lang = languages[i - 1] if i > 0 else None
        next_lang = languages[i + 1] if i + 1 < count else None

        prev_html = (
            f'<a class="button pager-link" href="../{prev_lang.slug}/">'
            f'<span aria-hidden="true">←</span> {html.escape(prev_lang.name)}</a>'
            if prev_lang
            else '<span aria-hidden="true"></span>'
        )
        next_html = (
            f'<a class="button pager-link" href="../{next_lang.slug}/">'
            f'{html.escape(next_lang.name)} <span aria-hidden="true">→</span></a>'
            if next_lang
            else '<span aria-hidden="true"></span>'
        )

        page_url = f"{SITE_URL}/{lang.slug}/"
        source_url = f"{REPO_URL}/blob/main/{lang.slug}/{lang.file_href}"
        content = language_tpl.substitute(
            home="../",
            name=html.escape(lang.name),
            icon_html=icon_html(lang.slug, lang.name, "..", lazy=False),
            intro=html.escape(lang.intro),
            file_label=html.escape(lang.file_label),
            source_url=source_url,
            slug=lang.slug,
            code_html=highlight_code(lang.code, lang.code_tag),
            run_html=render_inline(lang.run_markdown),
            run_copy_html=run_copy_button(lang.run_markdown),
            output_html=output_html(lang.slug),
            how_html=how_it_works_html(lang),
            build_html=render_list(lang.build_items, "feature-list"),
            good_html=render_list(lang.good_items, "feature-list"),
            links_html=render_list(lang.link_items, "link-list"),
            prev_html=prev_html,
            next_html=next_html,
        )
        description = page_description(lang)
        write_page(
            OUTPUT_DIR / lang.slug / "index.html",
            title=page_title(lang),
            description=description,
            content=content,
            root="..",
            home="../",
            canonical_path=f"{lang.slug}/",
            og_type="article",
            structured=[
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": 1,
                            "name": "All languages",
                            "item": f"{SITE_URL}/",
                        },
                        {"@type": "ListItem", "position": 2, "name": lang.name},
                    ],
                },
                {
                    "@type": "SoftwareSourceCode",
                    "name": f"Hello, World! in {lang.name}",
                    "description": description,
                    "url": page_url,
                    "programmingLanguage": lang.name,
                    "codeSampleType": "full solution",
                    "text": lang.code,
                    "codeRepository": REPO_URL,
                    "isPartOf": site_ld,
                },
            ],
        )

    # ----- 404 page -----
    not_found_content = not_found_tpl.substitute(
        count=count,
        home=f"{SITE_BASE}/",
    )
    write_page(
        OUTPUT_DIR / "404.html",
        title=f"Page not found | {SITE_NAME}",
        description="The page you were looking for could not be found.",
        content=not_found_content,
        root=SITE_BASE,
        home=f"{SITE_BASE}/",
        canonical_path=None,
    )

    # ----- Sitemap -----
    (OUTPUT_DIR / "sitemap.xml").write_text(
        sitemap_xml([""] + [f"{lang.slug}/" for lang in languages]), encoding="utf-8"
    )

    print(f"Built site for {count} languages in {OUTPUT_DIR.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(build())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
