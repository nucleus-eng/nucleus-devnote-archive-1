#!/usr/bin/env python3
"""Generate a DevNote's README.md from its curvenote.yml (the source of truth).

The README carries the title, where the DevNote can be viewed (and its DOI), a how-to-cite line and a license declaration read from the
DevNote's metadata, plus a pointer to the Nucleus docs for everything else.
Nothing here decides a license: it only reports what `license` in curvenote.yml
says. Changing a DevNote's license is a human decision (see AGENTS.md).

Usage:
  scripts/generate-devnote-readme.py devnotes/<slug> [devnotes/<slug> ...]   # write
  scripts/generate-devnote-readme.py --check devnotes/<slug> ...             # exit 1 if stale
"""
import os
import sys

import yaml

LICENSE_PAGE = "https://docs.nucleus.engineering/about/license/"
ABOUT_PAGE = "https://docs.nucleus.engineering/"
LICENSE_LINKS = {
    "CC-BY-4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CERN-OHL-P-2.0": "https://spdx.org/licenses/CERN-OHL-P-2.0.html",
    "MIT": "https://opensource.org/license/mit",
}
ARTICLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "devnote-articles.yml")
HEADER = ("<!-- Generated from curvenote.yml by scripts/generate-devnote-readme.py. "
          "Edit curvenote.yml, not this file. -->")


def load_project(folder):
    cfg = yaml.safe_load(open(os.path.join(folder, "curvenote.yml"))) or {}
    project = dict(cfg.get("project") or {})
    if cfg.get("extends"):
        base = yaml.safe_load(open(os.path.join(folder, cfg["extends"]))) or {}
        merged = dict(base.get("project") or {})
        merged.update(project)
        project = merged
    return project


def article_url(folder):
    """The DevNote's page on the website, from devnote-articles.yml, or None."""
    with open(ARTICLES) as f:
        return (yaml.safe_load(f) or {}).get(os.path.basename(os.path.abspath(folder)))


def lic_id(entry):
    if isinstance(entry, dict):
        return entry.get("id")
    return entry


def lic_link(identifier):
    url = LICENSE_LINKS.get(identifier)
    return f"[{identifier}]({url})" if url else str(identifier)


def author_list(project):
    names = []
    for a in project.get("authors") or []:
        names.append(a.get("name") if isinstance(a, dict) else str(a))
    names = [n for n in names if n]
    if len(names) <= 1:
        return "".join(names)
    return ", ".join(names[:-1]) + " and " + names[-1]


def render(folder):
    p = load_project(folder)
    title = p.get("title", os.path.basename(folder.rstrip("/")))
    year = str(p.get("date", ""))[:4]
    if p.get("doi"):
        where = f"https://doi.org/{p['doi']}"
    else:
        where = article_url(folder) or p.get("github", "")
    cite = ", ".join(x for x in [author_list(p), f"*{title}*", "*Nucleus Developer Note*", year, where] if x)

    lic = p.get("license")
    content = lic_id(lic.get("content")) if isinstance(lic, dict) else lic_id(lic)
    code = lic_id(lic.get("code")) if isinstance(lic, dict) else None
    if not content:
        raise SystemExit(f"{folder}: no license in curvenote.yml; refusing to write a license declaration")
    if content == "CERN-OHL-P-2.0":
        lic_lines = [f"The designs in this DevNote are released under {lic_link(content)}. "
                     f"Its text, figures and data are released under {lic_link('CC-BY-4.0')}."]
    else:
        lic_lines = [f"The content of this DevNote is released under {lic_link(content)}."]
    if code:
        lic_lines.append(f"Code is released under {lic_link(code)}.")
    lic_lines.append(f"The license is recorded in `license` in `curvenote.yml`. "
                     f"See the [Nucleus license page]({LICENSE_PAGE}) for what each license covers.")

    view = "This DevNote can be viewed at [devnotes.nucleus.engineering](https://devnotes.nucleus.engineering)."
    if p.get("doi"):
        view += f" DOI: [{p['doi']}](https://doi.org/{p['doi']})."

    out = [HEADER, "", f"# {title}", "", view, ""]
    if author_list(p):
        out += [f"Developed by: {author_list(p)}.", ""]
    out += ["## How to cite", "", cite + ".", "",
            "## License", "", " ".join(lic_lines), "",
            "## About DevNotes", "",
            f"[Developer Notes](https://devnotes.nucleus.engineering/) represent work done by the "
            f"Nucleus community. For how to write one, and for contributors and contact details, see the "
            f"[Nucleus documentation]({ABOUT_PAGE}). Questions: build@bnext.bio.", ""]
    return "\n".join(out)


def main():
    args = sys.argv[1:]
    check = bool(args and args[0] == "--check")
    if check:
        args = args[1:]
    stale = []
    for folder in args:
        text = render(folder)
        path = os.path.join(folder, "README.md")
        current = open(path).read() if os.path.exists(path) else None
        if check:
            if current != text:
                stale.append(folder)
        elif current != text:
            open(path, "w").write(text)
            print(f"wrote {path}")
    if check and stale:
        print("README out of date (run scripts/generate-devnote-readme.py):", *stale, sep="\n  ")
        sys.exit(1)


main()
