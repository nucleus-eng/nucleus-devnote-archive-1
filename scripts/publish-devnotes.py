#!/usr/bin/env python3
"""Publish DevNotes that have already been submitted to Curvenote.

Usage: python3 scripts/publish-devnotes.py all
       python3 scripts/publish-devnotes.py cx43 devstudio

Needs the `curvenote` CLI on the PATH and CURVENOTE_TOKEN in the environment.

For each DevNote this runs `curvenote submission publish`, using the note's own
`project.id` and `date`. The date is passed on purpose: without it, Curvenote
records today as the publication date. Nothing is built, uploaded or submitted.
"""
import os
import pathlib
import re
import subprocess
import sys
import tempfile

import yaml

VENUE = "bnext-devnotes"
ROOT = pathlib.Path(__file__).resolve().parent.parent / "devnotes"
SITE = {"template": "https://github.com/myst-templates/article-theme.git"}


def note_info(folder):
    project = {}
    for name in ("base.yml", "curvenote.yml"):
        path = ROOT / folder / name
        if path.exists():
            project.update((yaml.safe_load(path.read_text()) or {}).get("project") or {})
    key, date = str(project.get("id") or ""), str(project.get("date") or "")
    if not key:
        raise ValueError("no project.id")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError(f"date is not YYYY-MM-DD: {date!r}")
    return key, date


def publish(key, date):
    # A minimal config in an empty directory is all the CLI needs to find the
    # submission. It also stops the CLI from writing into the DevNote's folder.
    with tempfile.TemporaryDirectory() as tmp:
        config = {"version": 1, "project": {"id": key}, "site": SITE}
        (pathlib.Path(tmp) / "curvenote.yml").write_text(yaml.safe_dump(config))
        run = subprocess.run(
            ["curvenote", "submission", "publish", VENUE, "--date", date],
            cwd=tmp, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120,
        )
    output = run.stdout + run.stderr
    if "Submission successfully publishing" in output:
        return "published", output
    if 'Action "publish" not available' in output:
        return "not available", output
    return "failed", output


def main(args):
    every = sorted(p.parent.name for p in ROOT.glob("*/curvenote.yml"))
    wanted = [a for arg in args for a in re.split(r"[\s,]+", arg) if a]
    if not wanted:
        sys.exit("Name the DevNote folders to publish, or 'all'.")
    notes = every if wanted == ["all"] else list(dict.fromkeys(wanted))
    unknown = [n for n in notes if n not in every]
    if unknown:
        sys.exit(f"Nothing was published. Not DevNote folders: {', '.join(unknown)}")
    if not os.environ.get("CURVENOTE_TOKEN"):
        sys.exit("Nothing was published. CURVENOTE_TOKEN is not set.")

    rows = []
    for i, note in enumerate(notes, 1):
        date, output = "", ""
        try:
            key, date = note_info(note)
            result, output = publish(key, date)
        except (ValueError, subprocess.TimeoutExpired) as err:
            result, output = "failed", str(err)
        print(f"[{i}/{len(notes)}] {note} ({date}): {result}", flush=True)
        if result == "failed":
            print("\n".join(output.strip().splitlines()[-6:]), flush=True)
        rows.append((note, date, result))

    count = {r: sum(row[2] == r for row in rows) for r in ("published", "not available", "failed")}
    summary = [
        f"**{count['published']} published, {count['not available']} not available, {count['failed']} failed.**",
        "",
        "\"Not available\" means Curvenote did not offer the publish action: the latest version is "
        "already published, or the token's account may not publish.",
        "",
        "| DevNote | Date | Result |",
        "| --- | --- | --- |",
        *(f"| `{n}` | {d} | {r} |" for n, d, r in rows),
    ]
    print("\n" + summary[0])
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as fh:
            fh.write("\n".join(summary) + "\n")
    # A run that published nothing is worth a red cross even if nothing broke.
    return 1 if count["failed"] or not count["published"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
