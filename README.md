# nucleus-devnote-archive-1

The archive of published Nucleus DevNotes. A DevNote is a short, reproducible technical report on one experimental investigation into a component or subsystem of the Nucleus platform. Each one is a self-contained folder with its narrative, analysis notebooks, data, and figures.

Browse the published collection at [devnotes.nucleus.engineering](https://devnotes.nucleus.engineering).

## What is in this repository

| Path | What it is |
|---|---|
| [`devnotes/`](devnotes) | One folder per DevNote: the narrative, the notebook, `curvenote.yml`, and its data and figures |
| [`plugins/`](plugins) | The sequence map, plate map, and image viewer plugins that DevNotes use |
| [`STYLE-GUIDE.md`](STYLE-GUIDE.md) and [`style-guide/`](style-guide) | The DevNote style guide |
| [`styles/`](styles) | The glossary rules that check terminology in pull requests |
| [`MIGRATION-PLAYBOOK.md`](MIGRATION-PLAYBOOK.md) and [`devnote-migration-status.md`](devnote-migration-status.md) | For maintainers moving published DevNotes into this repository |

## How a DevNote is published

A pull request that changes `devnotes/` builds a preview draft on the DevNote venue on Curvenote and runs the glossary check, which only warns. Merging to `main` submits the DevNote to the venue.

## Writing a DevNote

Read the [style guide](STYLE-GUIDE.md) first. The template files are in [devnote-template](https://github.com/nucleus-eng/devnote-template). For how to contribute to Nucleus more generally, see the [contribute page](https://docs.nucleus.engineering/start/contribute).

## Licensing

DevNotes are released open access under CC-BY-4.0 by default. CC-BY is open but says nothing about patents, which matters for synthetic cell work, so a DevNote can also release its content under CERN-OHL-P-2.0, which does. A single DevNote can carry more than one license, and its own folder shows which apply. This repository's [`LICENSE.md`](LICENSE.md) is CERN-OHL-P-2.0. The Nucleus [license page](https://docs.nucleus.engineering/about/license) is the source of truth, and also covers software and biological materials.

Nucleus is an open platform for synthetic cell engineering, stewarded by [b.next](https://bnext.bio).
