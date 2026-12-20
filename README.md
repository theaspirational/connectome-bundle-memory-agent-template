# Bundle Memory for Kitchen

This template starts a personal assistant with a private Git memory pack. The owner chooses the model and identity. Shell and Telegram start disabled.

## Install v0.1.0-rc.3 on Ubuntu 24.04 x86-64

Download the single [prebuilt archive](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz) from the [rc.3 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). It includes Kitchen, Host, a neutral memory pack and local installation tools. You can install offline without building the agent once the [prerequisites](#prerequisites) are in place. Provider login and model calls may still require network access.

### Prerequisites

The archive does not include Bun, Python or the Codex CLI, and Kitchen no longer needs Node: Kitchen and the shared package helper run on Bun. `install-prerequisites.sh`, `kitchen-bootstrap.sh` and `kitchen install` check each version before they write anything. At a terminal on Ubuntu or Debian (x86-64) they offer to install a missing or older one from its official source (Bun's GitHub release and, only for the Shell or Telegram connector, the nodejs.org archive, each checked against its published SHA-256; Ubuntu's `python3.12` packages; the Codex CLI with Bun), show the exact commands first and run them only after you confirm. Without a terminal, without `sudo` or when you decline, they refuse with the same commands. The archive's README lists them for installing by hand.

| Tool | Minimum version | Needed for | Install from |
|---|---|---|---|
| Bun | 1.4.4 | Kitchen, the shared package helper and the Host (Kitchen copies it into each build) | [bun.com](https://bun.com) |
| Python | 3.12 (CPython 3.12.x, with `venv`) | OKFy, the memory tools: the package helper builds their venv from the wheels in `okfy.gz`, offline | Ubuntu 24.04: `sudo apt install python3.12 python3.12-venv` |
| Codex CLI (`@openai/codex`) | 0.177.4 | Only the local Codex subscription binding. Claude and Gate do not use it. Kitchen runs its native executable, so no Node is needed | [github.com/openai/codex](https://github.com/openai/codex), for example `bun add -g @openai/codex` |
| Node.js | 24.14.0 (Node 24) | Only the optional Shell and Telegram connectors, at `/usr/local/bin/node` (the Shell's native terminal module is built for Node 24), and the [Git-based form](#git-based-installation) | [nodejs.org](https://nodejs.org/en/download) |

- The agent account finds `bun`, `python3.12` (or `python3`) and `codex` on its `PATH`. `kitchen-bootstrap.sh` runs Kitchen on the first `bun` on `PATH` (then `/usr/local/bin/bun`, `/usr/bin/bun`); `KITCHEN_BUN` chooses another. At installation, Kitchen writes the Bun, Python and Codex CLI it found into the declaration as `tools.bun`, `tools.python` and `tools.codex`; set them yourself to choose others. Python must be a root-owned system Python, because the package helper builds the shared venv with it as root.
- The shared package helper runs as root on a root-owned Bun at `/usr/local/bin` or `/usr/bin`, and needs Python 3.12 with `venv` there. `install-prerequisites.sh` checks them (with `--node` also Node for the connectors).
- Shell and Telegram start disabled. When you enable one, `kitchen install` checks the root-owned Node at `/usr/local/bin/node` and offers to install it; with both disabled nothing runs Node.
- The machine also needs Ubuntu 24.04 x86-64, a systemd user session, Git, sudo, loginctl, GNU tar, gzip, coreutils and flock.
- OKFy, the memory tools, ships in the archive as `okfy.gz`: wheels for CPython 3.12, no interpreter. When Kitchen pauses at `packages`, the administrator's command installs it and builds its venv at `/opt/connectome/venv/sha256/<tree>` from the machine's Python, without network access. `check.py` needs Python 3.11 or newer.

1. Follow the [verification and setup instructions](releases/v0.1.0-rc.3/RELEASE-NOTES.md). Check the archive against the [SHA-256 checksum](releases/v0.1.0-rc.3/SHA256SUMS) before unpacking it. GitHub's automatic source archives lack the install media.
2. Follow the README inside the verified archive. Use a dedicated Linux account with a systemd user session. Keep the default service mode for updates.
3. Run `"$HOME/.local/bin/kitchen" chat --decl "$HOME/bundle-memory/agent.yaml"` to attach. Type `/detach` to leave the service running. Keep the declaration, login files and installed pack private.

**Which commit goes where?** The GitHub tag identifies this documentation and checksum. Kitchen installs the template inside `agent.bundle` from `bundle:main`. Use the archive's `COMMIT` file for `--commit` and check its value against the release notes. The repository's root `template.yaml` is the Git-based form of the same release (see [Git-based installation](#git-based-installation)).

**Upgrade from rc.2.** Back up the memory pack and the agent's data first. rc.3 changes how memory is kept: the pack must declare a `timeline` type before the update, the `gap_core` setting is gone, and the OKFy index must be rebuilt afterwards. rc.3 also stops shipping Node, Bun and the Codex CLI and runs Kitchen on Bun: run the new `install-prerequisites.sh` and `kitchen-bootstrap.sh` first. Follow **Update from rc.2** in the archive's README and the [release notes](releases/v0.1.0-rc.3/RELEASE-NOTES.md). Preview the update with `--plan-only` before applying it. There is still no in-place migration from a Git-based rc.1 installation. Keep that installation and its data separate.

## Organize your own pack

Edit your installed pack. The [starter tree](seed/) is a reference. Kitchen gives each new pack its own identity.

| Location | Use |
| --- | --- |
| [dna/](seed/dna/) | Owner instructions about identity and authority |
| [core/](seed/core/) | Short rules that should affect the next action. Host includes them in context. |
| [notes/](seed/notes/) | Searchable evidence, project details, history and decisions |
| `notes/timeline/` | One page per reviewed stretch of conversation, written by the Host after each Memory Review |
| [meta/](seed/meta/) and [protocols/](seed/protocols/) | Bundle configuration, generated records and OKFy guidance |

Choose your own topics and folders. A single file such as `notes/travel.md` works, as does a hierarchy such as `notes/projects/atlas/decisions/api.md`. Start each path component with a lowercase ASCII letter or digit. The remaining characters can also include underscores and hyphens. Use Markdown with a lowercase `.md` extension. Titles and text can use your language.

For example, after adding `Decision` to the type list, the API note could contain

```markdown
---
type: Decision
title: Atlas API
description: Why Atlas uses GraphQL for the dashboard
---
The dashboard needs different fields on each screen. The project team chose GraphQL on 14 December 2026.
```

The default is `Memory`. The list in [meta/extraction-plan.md](seed/meta/extraction-plan.md) also holds `timeline`, the type of the Host's timeline pages. To add a type, keep `Memory` and `timeline` in the YAML list, for example `types: [Memory, timeline, Decision, Runbook]`. Host can list up to 32 unique type names in Review guidance. Use names matching `[A-Za-z][A-Za-z0-9_-]{0,63}`. Direct updates preserve the existing type. A folder is enough if you only need to group related notes.

The ordinary agent searches and reads under `notes/`. A page elsewhere can appear in the standalone OKFy index and remain invisible to the agent. Ordinary Memory Review prioritizes rules that change the next action. Keep the cue, action, completion check and exceptions together in the most specific `core/` file. No companion note is required. Reserve `notes/` for independently useful material. For example, an acknowledgment can leave a handoff pending until delivery is verified.

Memory Review keeps each page under `notes/` and `core/` to 8 KB (`maxNoteBytes: 8192` in [recipe.json](recipe.json)). When a subject outgrows one page, Review splits it into smaller pages by meaning and links them, instead of squeezing the text.

### Timeline and Idle Review

Each Memory Review also writes one timeline page for the stretch it reviewed, `notes/timeline/YYYY-MM/<start>--<end>-<kind>`. The Host sets its path, type, period and tags. The model writes only the text: what was decided, what is still open and the last exchange. After the window moves, the agent starts from the newest timeline page instead of the plain handoff. Topic searches leave timeline pages out. The agent finds them by searching with type `timeline`.

Idle Review runs while nobody is waiting: early, before the prompt cache expires, and once a day after two quiet hours (`quietAfterMs` and `quietMinIntervalMs` in `nativeReview.v1IdleReview`). It folds the oldest timeline pages into topic pages and marks them `folded: true`. It can also split a page that covers two subjects, merge duplicates and delete or move a page under `notes/`, but never a timeline page or anything in `core/` or `dna/`. When a pass outgrows its context, the Host compacts its earlier rounds instead of stopping it (`nativeReview.compaction`).

### Late review of missed conversations

A late Gap Review covers a stretch that no Review could credit in time. It adds to topic pages under `notes/` and writes its own timeline page. It never changes core rules: where the stretch shows a new or corrected rule, it quotes it in its timeline page under "For core:", with who said it and when, and the next Idle Review checks that against the current core. rc.2's `gap_core` setting no longer exists. Review does not grant new permissions.

For manual maintenance, pause writers and start from the latest clean pack. Keep the pack UID and ledger intact. Check changes with `okfy index <pack>` and `okfy validate <pack>` and commit the intended changes before resuming. Use the Host owner adoption procedure for manual DNA or core changes. Editing those files alone cannot update the pinned state.

## Git-based installation

The [original rc.1 instructions and pins](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.1/README.md) remain available. The files, checks and download table below describe the Git-based form of rc.3. It builds the same Host and stack with Cook instead of shipping a prebuilt Host. The rc.3 checks covered the offline archive, not this path. For the archive, see its `RELEASE.json` for component versions and digests.

[template.yaml](template.yaml) pins the input hashes and [recipe.json](recipe.json) sets the Review behavior. [sources.json](sources.json) records the source revisions. Branch names identify publication targets. Only full commits identify source revisions. The npm packages are pinned by SHA-256 because their manifests omit `gitHead`. The three fork packages, Agent Framework, Context Manager and Membrane, must keep their changes: private Review rounds and their compaction, the compaction chain, and failed tool results on Responses.

Kitchen reads [seed.bundle](seed.bundle) as its Git seed. Its commit tree must match [seed/](seed/) exactly. This is the only Git bundle in this repository. The template contains no runtime binaries or installed agent data.

In a clean clone, run `python3 check.py` with Git and Python 3.11+ to check the seed and pins. Use `python3 check.py --release` to download and hash the configured files and check that OKFy is reachable from `main`, that the Kitchen and Kitchen plugin commits are on `release/v0.1.0-rc.3`, and that the Host, Agent Framework, Context Manager and Membrane commits and trees are on their respective `bundle-memory` branches. These Git fetches use anonymous access. This can transfer several hundred megabytes. Neither check starts an agent.

Kitchen uses up to eight files from [GitHub Releases](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). The three model bindings share one plugin. Cook is distributed as a Git bundle. Kitchen fetches Host and its full history directly over HTTPS. It verifies the pinned commit and tree before handing the repository to Cook. The three fork npm packages keep their upstream version numbers, so use the hashes below to identify the builds.

The three Kitchen packages are gzip streams in [connectome.kitchen-package/v1](https://github.com/theaspirational/connectome-kitchen/blob/5287078886b4b6c2bb2ece193e1f182974fa8266/src/kitchen/store.ts) format. Use `kitchen-store pack` and verify both `sha256` and `tree_sha256` in the template. A GitHub source archive has a different layout. Even with the runtime installed, a Git template without a package URL must contain the corresponding file.

### Source and input checks

[Host](https://github.com/theaspirational/connectome-host) uses commit `9e8c99c9f7e45897febd5a7bdcc690b4d40ab326` and tree `add447c95f485242d41465420ca9f4c0ab8f744f`. The extension in `okfy.gz` is commit `8e5ff4e629e7ab4281be854550e1cf6a56190624` of its own repository `extension.git`, with the same tree `b31c5812f0b81fa1707f335c0e2dd71d489113b7` as the `extensions/bundle-memory` directory at that commit.

The Agent Framework and Context Manager archives were built from the pinned public commits with `npm ci`, `tsc` and `npm pack` (Node 22.23.5, npm 10.9.9; Agent Framework with the derived build lock in the Host's `extensions/bundle-memory/scripts/closure/`). The Agent Framework archive has 951 entries and repeated byte for byte across two builds. The Context Manager archive differs between builds only in `dist/tsconfig.tsbuildinfo`. Neither carries a `gitHead` field.

Node, Bun, Python and the Codex CLI are not inputs: `pins.node`, `pins.bun`, `pins.python` (with the CPython wheel tag `cp312`), the Codex binding's CLI policy and `externals.shell.node` and `externals.telegram.node` give minimum versions (see [Prerequisites](#prerequisites)); the offline form names no `pins.node`. `okfy.gz` carries OKFy's wheels, built from the pinned commit with hatchling, and the dependency wheels OKFy's `adapters/mcp/uv.lock` pins, hash-checked against it; `state.pack.init.okfy` runs OKFy through the venv the package helper builds for that tree. The Git form builds with Cook, and Kitchen reads its package archives with a reader verified on Node only, so this form runs Kitchen on Node 24.14.0: bootstrap it with `KITCHEN_NODE=<path to node 24.14.0>`. Kitchen on Bun refuses the Git form with that advice.

The [source pins](sources.json) identify the revisions used for this candidate. The table lists the SHA-256 digests of the files. Host uses the Git object IDs in `pins.host` instead. The Shell package includes an additional launcher whose SHA-256 is listed separately in the source pins.

| Source commit or upstream version | Kitchen input | SHA-256 | Source or download |
|---|---|---|---|
| Template | `recipe.json` | `8fadf656538ba475737465e5252300a7a4f34884a0684291b57a83512b340132` | Tracked in this repository |
| `a0eb43e83aa1122d49182bec28e53ab34a5a9391` | `seed.bundle` | `cd2a95ee0c86ba0361a4afec65b70af32b589a7f6907d23c148741c18cd884bf` | Tracked here, regenerated byte for byte from the neutral seed |
| [`eed503e5220ec7f6946cd00a60928188ba204659`](https://github.com/theaspirational/connectome-kitchen/commit/eed503e5220ec7f6946cd00a60928188ba204659) | `bundle-memory.mjs` | `b1ba2978ce649b7eadd50d419367211692f6a305127932c090f3d44ba8a29bbc` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/bundle-memory.mjs), built from Kitchen branch `release/v0.1.0-rc.3` |
| [`33ca46392867c7ca0841786cadb522b561f87ab6`](https://github.com/theaspirational/connectome-cook/commit/33ca46392867c7ca0841786cadb522b561f87ab6) | `cook.bundle` | `80fee7bb5fb5b1e399d1b5758bc784361c4aafb5c61d0ee1c514306beb815c51` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/cook.bundle), unchanged since rc.1 |
| [`db6fbc226f0a11d6d135786ab1a5c01d091931cc`](https://github.com/theaspirational/agent-framework/commit/db6fbc226f0a11d6d135786ab1a5c01d091931cc) | `animalabs-agent-framework-0.37.2.tgz` | `e83f386d3fc88dba6900be317c92fd23ca332eaf48c5acd05c88f4a635c83a65` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/animalabs-agent-framework-0.37.2.tgz) |
| [`a9fa7e9f5d37d4d2c0e012c6cbbfe8e1e080aa8d`](https://github.com/theaspirational/context-manager/commit/a9fa7e9f5d37d4d2c0e012c6cbbfe8e1e080aa8d) | `animalabs-context-manager-0.30.1.tgz` | `b0fa81e597c435b1a8f7ca6e5a7c1b6ffd602cd29802e52d16dc6b00bdcfe5f9` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/animalabs-context-manager-0.30.1.tgz) |
| [`d153242d4af798176102aa12de75ccc2ca8c43e9`](https://github.com/theaspirational/membrane/commit/d153242d4af798176102aa12de75ccc2ca8c43e9) | `animalabs-membrane-0.10.4.tgz` | `5036daef24fcbdcb67cedca0042ffc917ae5b9d1ba06b7fd527e71a291175e48` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/animalabs-membrane-0.10.4.tgz), unchanged since rc.1 |
| `4e572fc5b07b37c4f1b3a219bd61c33c581caa7b` | `animalabs-chronicle-0.8.1.tgz` | `bfd66f4c9782bc28c10b4f023edc88cf52114bb619d099d39dd2d5905730a7b5` | [Upstream download](https://registry.npmjs.org/@animalabs/chronicle/-/chronicle-0.8.1.tgz) |
| [`d657c0ee0f31667087612d71da72812fa27eaf73`](https://github.com/theaspirational/okfy/commit/d657c0ee0f31667087612d71da72812fa27eaf73) | `okfy.gz` | `a92ef883b681e928ab4f90369d67fbfd032a6828ce93d088e047a9e97ae03a60` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/okfy.gz) |
| [`4d4f879ea9290bcf63ca488165f20abb9bedca6e`](https://github.com/theaspirational/terminal-sessions-mcp/commit/4d4f879ea9290bcf63ca488165f20abb9bedca6e) | `shell.gz` | `34350d5c74959bc189dafeee36699ce0a4fb3b3eefc98ea31ae381b551ca7396` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/shell.gz), rc.1's package without its development tools, source maps and declaration files |
| [`0cdbdd45daa9caaaab6c4dabf231a215f802e48f`](https://github.com/theaspirational/telegram-bot-mcpl/commit/0cdbdd45daa9caaaab6c4dabf231a215f802e48f) | `telegram.gz` | `53a7a99f696ada297e503b0776b002e4792cf2ac3cbe1a8b7869a6f6e5578987` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/telegram.gz), unchanged since rc.1 |
| [`65420252617f0e44b44ef00fbcc995946fbfcbae`](https://github.com/theaspirational/connectome-kitchen/commit/65420252617f0e44b44ef00fbcc995946fbfcbae) | `kitchen-0.1.0.mjs` | `b0b575c505962a1b0a4ecc5d64fac685a64762afefed735fb376d2b88fd7e330` | Kitchen CLI from branch `release/v0.1.0-rc.3` (built with Node 24.14.0, `npm run build`), runs on the machine's own Bun |
| [`65420252617f0e44b44ef00fbcc995946fbfcbae`](https://github.com/theaspirational/connectome-kitchen/commit/65420252617f0e44b44ef00fbcc995946fbfcbae) | `kitchen-store.mjs` | `05c6daa0ddff358a91eb8196709faa77a42d0c615b6695e281771a1eab6b7126` | Shared package helper from the same build, run on the machine's root-owned Bun; it builds OKFy's venv with the machine's root-owned Python |
