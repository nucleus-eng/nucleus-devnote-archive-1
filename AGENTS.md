# AGENTS.md

Guidance for AI agents and new contributors working in this repository. For what the repo is and how it is laid out, read [`README.md`](./README.md) first. This file holds only what is easy to get wrong.

## Decisions that belong to a person

- **Inclusion is a human decision.** This repository holds only DevNotes released fully in the open, under CC-BY or a CERN-OHL-P equivalent. Whether a DevNote may be added, including one migrated from the venue, is decided by a person. Never decide it from metadata such as the `license` field in `curvenote.yml`, and never automate it. Ask, and wait.
- **Check files as well as DevNotes.** A correctly licensed DevNote can still carry files that must not be republished, such as third-party papers or internal notes. List what a bundle carries before committing it, and ask about anything unexpected.
- **Do not edit collaborator prose.** In `main.md` and in notebook markdown cells, the only permitted change is a hyperlink's URL. If prose is stale, say so in the pull request.
- **Do not delete a notebook.** Flag orphans and ask.
- **Do not invent author details.** A missing `email` in `curvenote.yml` needs a real contact from the author.

## How CI behaves

- `draft.yml` runs on pull requests to `main`, `submit.yml` runs on pushes to `main`, and `glossary.yml` runs on pull requests. Both Curvenote workflows start on every pull request or push, but they act only on DevNotes whose files under `devnotes/*` changed. A change anywhere else, such as a README, is a no-op for them. Do not add a `paths:` filter to "fix" this.
- The glossary check only warns. It writes a pull request comment and never blocks a merge.
- **`curvenote submit` never re-executes a notebook.** It renders the outputs already saved in the `.ipynb`, so after any code change, re-execute the notebook and commit the outputs.
- Never set `MPLBACKEND`. Forcing `Agg` makes every notebook pass while saving no figures.
- Do not run `git checkout -- devnotes/` to clean up after a debugging run. It discards the refreshed outputs.
- Publishing happens in CI on merge to `main`. A local `curvenote submit` that reports "Created a new work" is expected and is not a duplicate.

## Working in this repo

- **It is large.** Clone with `--depth 1` and allow time. GitHub rejects files over 100 MB at push time. Large-file handling is tracked in issue #11.
- **Match a DevNote on its key, not its slug.** The key is `project.id` in the DevNote's `curvenote.yml`. Parse the YAML properly, because other `id:` keys appear under `exports:` and `authors:`.
- **Shared plugins live in `plugins/`.** The `plugins/seqviz/node_modules` directory is committed on purpose, because CI never runs `npm install` for a DevNote's own `package.json`.
- **Do not put files in a directory named `archive/`.** `.gitignore` ignores it.
- **Pin the CDK in every notebook.** Curvenote live compute runs a specific Python version, so each notebook needs a pinned `nucleus-cdk` install cell with a version assert. See `prepare.md` section 5 for the current pin and the exceptions.
- **A missing path may be one a notebook creates.** Check the notebooks before pruning a file, or the config key that names it.
- **If a preview renders unstyled or "Launch Jupyter" returns 494,** the cause is accumulated preview cookies in the reviewer's browser. Clear cookies for `devnotes.nucleus.engineering`. The build is fine.

## Writing a DevNote

Follow [`STYLE-GUIDE.md`](./STYLE-GUIDE.md). MyST mechanics, such as fences, tab-sets and cross-references, live in the `author-myst-content` skill in [`nucleus-skills`](https://github.com/nucleus-eng/nucleus-skills).

## Migrating a DevNote from the venue

The method is in the `migrate-devnote` skill, which is plain markdown any agent can read. Start at [`.claude/skills/migrate-devnote/SKILL.md`](./.claude/skills/migrate-devnote/SKILL.md). When something breaks and the cause is unclear, go to its [`references/snags.md`](./.claude/skills/migrate-devnote/references/snags.md) first. Most failures there have been seen before.

A reasonable safe/unsafe split for automation: enumeration, archive download, de-bloat sweeps, notebook execution, validation and draft submission can be scripted. Content review and everything under "Decisions that belong to a person" cannot.
