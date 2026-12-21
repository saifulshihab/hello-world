#!/usr/bin/env python3
"""Generate the static GitHub Pages site from the language folders."""

from __future__ import annotations

import html
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
WEBSITE_DIR = ROOT / "_website"
TEMPLATES_DIR = WEBSITE_DIR / "templates"
ASSETS_DIR = WEBSITE_DIR / "assets"
ICONS_DIR = ASSETS_DIR / "icons"  # <slug>.svg logos; see icons/CREDITS.md
OUTPUT_DIR = ROOT / "_site"

REPO_URL = "https://github.com/saifulshihab/hello-world"
AUTHOR_NAME = "Saiful Islam (Shihab)"
AUTHOR_URL = "https://github.com/saifulshihab"
SITE_BASE = "/hello-world"  # GitHub Pages project path (change if the repo is renamed)
NON_LANGUAGE_DIRS = {"scripts", "_website"}
REQUIRED_SECTIONS = ("Hello, World!", "What you can build", "Good to know", "Links")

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


def render_list(items: list[str], css_class: str) -> str:
    if not items:
        return ""
    rendered = "\n".join(f"    <li>{render_inline(item)}</li>" for item in items)
    return f'<ul class="{css_class}">\n{rendered}\n  </ul>'


def icon_html(slug: str, name: str, root: str) -> str:
    """The language's logo in its own colours, or a letter tile when it has none."""
    if (ICONS_DIR / f"{slug}.svg").is_file():
        # Linked rather than inlined: logos reuse gradient ids that would clash.
        css_class = "lang-icon lang-icon-dark-logo" if slug in DARK_LOGOS else "lang-icon"
        return (
            f'<span class="{css_class}">'
            f'<img src="{root}/assets/icons/{slug}.svg" alt="" width="20" height="20" '
            'loading="lazy" decoding="async"></span>'
        )
    letters = ICON_LETTERS.get(slug, name[:2])
    return (
        '<span class="lang-icon lang-icon-letters" aria-hidden="true">'
        f"{html.escape(letters)}</span>"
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


def write_pygments_css(target: Path) -> None:
    css = ""
    try:
        from pygments.formatters import HtmlFormatter
    except ImportError:
        pass
    else:
        try:
            formatter = HtmlFormatter(style="monokai")
        except Exception:
            formatter = HtmlFormatter()
        css = formatter.get_style_defs(".code-block") + "\n"
    target.write_text(css, encoding="utf-8")


def language_dirs() -> list[Path]:
    return sorted(
        (
            p
            for p in ROOT.iterdir()
            if p.is_dir()
            and not p.name.startswith((".", "_"))
            and p.name not in NON_LANGUAGE_DIRS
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
    shutil.copytree(ASSETS_DIR, OUTPUT_DIR / "assets")
    write_pygments_css(OUTPUT_DIR / "assets" / "pygments.css")

    def write_page(
        path: Path,
        title: str,
        description: str,
        content: str,
        root: str,
        home: str,
    ) -> None:
        page = base_tpl.substitute(
            title=html.escape(title),
            description=html.escape(description, quote=True),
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
            f'<a class="card-link" href="./{lang.slug}/">{html.escape(lang.name)}</a></h2>\n'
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
    write_page(
        OUTPUT_DIR / "index.html",
        title="Hello World in Every Language",
        description=(
            f"A collection of Hello, World! programs in {count} programming "
            "languages, with guides on what you can build in each."
        ),
        content=index_content,
        root=".",
        home="./",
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

        content = language_tpl.substitute(
            home="../",
            name=html.escape(lang.name),
            icon_html=icon_html(lang.slug, lang.name, ".."),
            intro=html.escape(lang.intro),
            file_label=html.escape(lang.file_label),
            source_url=f"{REPO_URL}/blob/main/{lang.slug}/{lang.file_href}",
            slug=lang.slug,
            code_html=highlight_code(lang.code, lang.code_tag),
            run_html=render_inline(lang.run_markdown),
            run_copy_html=run_copy_button(lang.run_markdown),
            build_html=render_list(lang.build_items, "feature-list"),
            good_html=render_list(lang.good_items, "feature-list"),
            links_html=render_list(lang.link_items, "link-list"),
            prev_html=prev_html,
            next_html=next_html,
        )
        write_page(
            OUTPUT_DIR / lang.slug / "index.html",
            title=f"{lang.name} — Hello World in Every Language",
            description=lang.intro,
            content=content,
            root="..",
            home="../",
        )

    # ----- 404 page -----
    not_found_content = not_found_tpl.substitute(
        count=count,
        home=f"{SITE_BASE}/",
    )
    write_page(
        OUTPUT_DIR / "404.html",
        title="Page not found — Hello World in Every Language",
        description="The page you were looking for could not be found.",
        content=not_found_content,
        root=SITE_BASE,
        home=f"{SITE_BASE}/",
    )

    print(f"Built site for {count} languages in {OUTPUT_DIR.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(build())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
