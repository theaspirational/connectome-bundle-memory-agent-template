# Meet Bundle Memory for Connectome

> **Prerelease for testing.** We tested Ubuntu 24.04 x86-64 on KVM and observed instability under QEMU TCG. Use a new agent or a copy of your data. Back up your agent before updating. See [the test results](releases/v0.1.0-rc.3/RELEASE-NOTES.md#scope-of-verification).

Bundle Memory gives your Connectome assistant a different way to remember what matters across conversations. This template gives you a starting setup and a private folder of Markdown files. Choose a model, give the agent a name and build up your own knowledge base as you work together.

For example, tell your assistant, “Before saying a task is done, check what actually shipped.” Memory Review can turn that into a short rule in `core/` for the next conversation. The agent sees core rules and the current conversation right away. It can search topic notes and timeline pages for details. Review can miss a lesson, and the timeline is a summary. Check important decisions yourself.

Shell and Telegram start disabled. Your model provider may receive conversation excerpts and memory content during Review.

## Install v0.1.0-rc.3 on Ubuntu 24.04 x86-64

Download the single [prebuilt archive](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz) from the [rc.3 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). It includes Kitchen, Host, a neutral memory pack and local installation tools. You can install offline without building the agent once the [prerequisites](#what-you-need-on-this-computer) are in place. Provider login and model calls may still require network access.

### Get started

You need a model account, an Ubuntu computer and help from someone who can install software on it. If you already have an agent, use the update instructions inside the archive before changing anything.

1. Follow the [verification and setup instructions](releases/v0.1.0-rc.3/RELEASE-NOTES.md). Check the archive against the [SHA-256 checksum](releases/v0.1.0-rc.3/SHA256SUMS) before unpacking it. GitHub's automatic source archives lack the install media.
2. Follow the README inside the verified archive. Use a dedicated Linux account with a systemd user session. Keep the default service mode for updates.
3. Run `"$HOME/.local/bin/kitchen" chat --decl "$HOME/bundle-memory/agent.yaml"` to attach. Type `/detach` to leave the service running. Keep the declaration, login files and installed pack private.

If chat closes after you send a message, reconnect and check the conversation before sending it again. The service may already have answered.

If chat cannot connect just after installation, give the service a minute and try the same chat command again. If it still fails, run `"$HOME/.local/bin/kitchen" verify --decl "$HOME/bundle-memory/agent.yaml" --local` and check the service log before making changes.

### What you need on this computer

The archive includes the agent and its memory tools. The setup scripts check the following programs and can offer to install missing ones. Read the proposed commands before you accept. If the machine is offline, ask the administrator to prepare them first.

| Tool | Minimum version | Needed for | Install from |
|---|---|---|---|
| Bun | 1.5.0 | Kitchen, Host, terminal chat, the package helper, Shell and Telegram | [bun.com](https://bun.com) |
| Python | 3.12 (CPython 3.12.x, with `venv`) | OKFy, the memory tools: the package helper builds their venv from the wheels in `okfy.gz`, offline | Ubuntu 24.04: `sudo apt install python3.12 python3.12-venv` |
| Codex CLI (`@openai/codex`) | 0.177.4 | Only the local Codex subscription binding. Claude and Gate do not use it | [github.com/openai/codex](https://github.com/openai/codex), for example `npm install -g @openai/codex` |

- Leave `KITCHEN_NODE` unset for this archive. Use the same Bun version for the administrator and the agent account. Kitchen copies Bun into each prebuilt installation.
- The shared package helper runs as root. It needs root-owned Bun at `/usr/local/bin` or `/usr/bin`, and Python 3.12 with `venv` there. `install-prerequisites.sh` checks them.
- The machine also needs Ubuntu 24.04 x86-64, a systemd user session, Git, sudo, loginctl, GNU tar, gzip, coreutils and flock.
- OKFy, the memory tools, ships in the archive as `okfy.gz`: wheels for CPython 3.12, no interpreter. When Kitchen pauses at `packages`, the administrator's command installs it and builds its venv at `/opt/connectome/venv/sha256/<tree>` from the machine's Python, without network access. `check.py` needs Python 3.11 or newer.

**Which commit goes where?** The GitHub tag identifies this documentation and checksum. Kitchen installs the template inside `agent.bundle` from `bundle:main`. Use the archive's `COMMIT` file for `--commit` and check its value against the release notes. The repository's root `template.yaml` is the Git-based form of the same release (see [Git-based installation](#git-based-installation)).

**Upgrade from rc.2.** Back up the memory pack and the agent's data first. rc.3 changes how memory is kept: the pack must declare a `timeline` type before the update, the `gap_core` setting is gone, and the new OKFy needs a fresh index. Use system Bun 1.5.0 or later. Run the new `install-prerequisites.sh` and `kitchen-bootstrap.sh` first. Follow **Update from rc.2** in the archive's README and the [release notes](releases/v0.1.0-rc.3/RELEASE-NOTES.md). Preview the update with `--plan-only` before applying it. There is still no in-place migration from a Git-based rc.1 installation. Keep that installation and its data separate.

## Organize your own pack

Edit your installed pack. The [starter tree](seed/) is a reference. Kitchen gives each new pack its own identity.

| Location | Use |
| --- | --- |
| [dna/](seed/dna/) | Owner instructions about identity and authority |
| [core/](seed/core/) | Short rules that should affect the next action. Host includes them in context. |
| [notes/](seed/notes/) | Searchable evidence, project details, history and decisions |
| `notes/timeline/` | One page per reviewed stretch of conversation, written by the Host after each Memory Review |
| [meta/](seed/meta/) and [protocols/](seed/protocols/) | Bundle configuration, generated records and OKFy guidance |

Choose your own topics and folders. A single file such as `notes/travel.md` works, as does a hierarchy such as `notes/projects/atlas/decisions/api.md`. Start each path component with a lowercase ASCII letter or digit. For pages the agent can write, use lowercase ASCII letters and digits, with single hyphens between words. Avoid underscores, repeated hyphens and trailing hyphens. Use Markdown with a lowercase `.md` extension. Titles and text can use your language.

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

Aim for 8 KB or less per topic (`maxNoteBytes: 8192` in [recipe.json](recipe.json)). Split larger pages by subject and link them. Existing long notes can shrink gradually. Late Gap Review can preserve a longer note.

### Timeline and Idle Review

Each credited Review writes one timeline page for the stretch it reviewed, under `notes/timeline/`. The Host sets its path, type, period and tags. The model writes only the text: what was decided, what is still open and the last exchange. After the window moves, the agent starts from the timeline entry for the last confirmed window when available. Topic searches leave timeline pages out. The agent finds them by searching with type `timeline`.

Idle Review can run while nobody is waiting, early, before the prompt cache expires, and once a day after two quiet hours (`quietAfterMs` and `quietMinIntervalMs` in `nativeReview.v1IdleReview`). Review can mark unfinished lessons for later with `"idle_work": true`. Routine summaries can close immediately. Idle Review can turn open timeline entries into topic notes or rules, then mark the entries `folded: true`. It can split a page by subject, merge duplicates and move or delete ordinary topic notes. It cannot move or delete core rules, DNA or timeline records. Links in a timeline record can change when a linked note moves. When a pass outgrows its context, the Host compacts its earlier rounds instead of stopping it (`nativeReview.compaction`).

### Late review of missed conversations

A late Gap Review covers a stretch that no Review could credit in time. It adds to topic pages under `notes/` and writes its own timeline page. It never changes core rules: where the stretch shows a new or corrected rule, it quotes it in its timeline page under "For core:", with who said it and when, and a later Idle Review can check that against the current core. rc.2's `gap_core` setting no longer exists. Review does not grant new permissions.

For manual maintenance, pause writers and start from the latest clean pack. Keep the pack UID and ledger intact. Check changes with `okfy index <pack>` and `okfy validate <pack>` and commit the intended changes before resuming. Use the Host owner adoption procedure for manual DNA or core changes. Editing those files alone cannot update the pinned state.

## Git-based installation

The [original rc.1 instructions and pins](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.1/README.md) remain available. The files, checks and download table below describe the Git-based form of rc.3. It builds the same Host and stack with Cook instead of shipping a prebuilt Host. We tested installation from the offline archive only. For the archive, see its `RELEASE.json` for component versions and digests.

[template.yaml](template.yaml) pins the input hashes and [recipe.json](recipe.json) sets the Review behavior. [sources.json](sources.json) records the source revisions. Branch names identify publication targets. Only full commits identify source revisions. The npm packages are pinned by SHA-256 because their manifests omit `gitHead`. The three fork packages, Agent Framework, Context Manager and Membrane, must keep their changes: private Review rounds and their compaction, the compaction chain, and failed tool results on Responses.

This Idle Review schedule applies to fresh installations from this Git template and to rc.3 instances updated to it. The published rc.3 archive keeps its original schedule.

For `codex` and `gate`, Idle Review uses an estimated cache lifetime of 30 minutes with a 5-minute margin. The cache-based trigger can fire from minute 25 up to, but excluding, minute 30. The estimate does not guarantee that the provider will retain the cache. Existing `settings.cache_ttl` values (`5m` or `1h`) still set `agent.cacheTtl`. For Claude, the default is `5m` with a 30-second margin, and `1h` keeps a 15-minute margin. Other Review triggers are unchanged.

Kitchen reads [seed.bundle](seed.bundle) as its Git seed. Its commit tree must match [seed/](seed/) exactly. This is the only Git bundle in this repository. The template contains no runtime binaries or installed agent data.

In a clean clone, run `python3 check.py` with Git and Python 3.11+ to check the seed and pins. Place the nine release files in one directory and run `python3 check.py --assets-dir PATH`. This offline check compares the embedded release manifest with the source pins and verifies the archive, bundled agent and Kitchen executables. After publication, use `python3 check.py --release` to download and hash the configured files and check that OKFy is reachable from `main`, and that Kitchen, its plugin, Host, Agent Framework, Context Manager and Membrane are pinned to commits on their respective `bundle-memory` branches. The rc.3 archive records the earlier branch label `main` for Kitchen and its plugin. The offline check verifies both original labels and all other Kitchen fields against the public pins. These Git fetches use anonymous access. This can transfer several hundred megabytes. These checks do not start an agent.

Kitchen uses up to eight files from [GitHub Releases](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). The three model bindings share one plugin. Cook is distributed as a Git bundle. Kitchen fetches Host and its full history directly over HTTPS. It verifies the pinned commit and tree before handing the repository to Cook. The three fork npm packages keep their upstream version numbers, so use the hashes below to identify the builds.

The three Kitchen packages are gzip streams in [connectome.kitchen-package/v1](https://github.com/theaspirational/connectome-kitchen/blob/978b135f3f01d56cf391410766a7bb689b0663c4/src/kitchen/store.ts) format. Use `kitchen-store pack` and verify both `sha256` and `tree_sha256` in the template. A GitHub source archive has a different layout. Even with the runtime installed, a Git template without a package URL must contain the corresponding file.

### Source and input checks

[Host](https://github.com/theaspirational/connectome-host) uses commit `0ff7bc285e352197783a6d6be3c02e7c797fa46d` and tree `e53f810676853b82d3af01cdc1465b11fef242de`. The extension in `okfy.gz` is commit `2298499ff34b21b5aba28ac6009e40cadc6a0347` of its own repository `extension.git`, with the same tree `d7001185ff04eb7d2266d1aa6058e361facd0b01` as the `extensions/bundle-memory` directory at that commit.

The Agent Framework and Context Manager archives were built from the pinned commits with `npm ci`, `tsc` and `npm pack` (Node 22.23.3, npm 10.9.9; Agent Framework with the derived build lock in the Host's `extensions/bundle-memory/scripts/closure/`). The two archives match the input checksums for this release. Neither carries a `gitHead` field.

The separate Git recipe needs Node.js for Cook. The prebuilt archive uses Bun throughout and omits the Node.js pin. OKFy uses a Python virtual environment built locally from the included wheels.

The [source pins](sources.json) identify the revisions used for this candidate. The table lists the SHA-256 digests of the files. Host uses the Git object IDs in `pins.host` instead. Shell and Telegram use system Bun launchers. See the source pins for their hashes.

| Source commit or upstream version | Kitchen input | SHA-256 | Source or download |
|---|---|---|---|
| Template | `recipe.json` | `9e4e1aa3d2d432720fce05df585199eab91c44864a08271bdc1338aef44983d6` | Tracked in this repository |
| `a0eb43e83aa1122d49182bec28e53ab34a5a9391` | `seed.bundle` | `cd2a95ee0c86ba0361a4afec65b70af32b589a7f6907d23c148741c18cd884bf` | Tracked here, regenerated byte for byte from the neutral seed |
| [`978b135f3f01d56cf391410766a7bb689b0663c4`](https://github.com/theaspirational/connectome-kitchen/commit/978b135f3f01d56cf391410766a7bb689b0663c4) | `bundle-memory.mjs` | `4f9eb5931e8155383bb269314cf1fadd41fbe1f06a90b72db0b630bf5d6c13ab` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/bundle-memory.mjs), built from the Kitchen commit in this row |
| [`33ca46392867c7ca0841786cadb522b561f87ab6`](https://github.com/theaspirational/connectome-cook/commit/33ca46392867c7ca0841786cadb522b561f87ab6) | `cook.bundle` | `80fee7bb5fb5b1e399d1b5758bc784361c4aafb5c61d0ee1c514306beb815c51` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/cook.bundle), unchanged since rc.1 |
| [`b6095cf6eeb08af73b976b5e7b86922b4f34f7f5`](https://github.com/theaspirational/agent-framework/commit/b6095cf6eeb08af73b976b5e7b86922b4f34f7f5) | `animalabs-agent-framework-0.37.2.tgz` | `f0ab191a553ac4393bc7c45e42ac17bedf1f686e7174773bf32c3b4d746767d5` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/animalabs-agent-framework-0.37.2.tgz) |
| [`a9fa7e9f5d37d4d2c0e012c6cbbfe8e1e080aa8d`](https://github.com/theaspirational/context-manager/commit/a9fa7e9f5d37d4d2c0e012c6cbbfe8e1e080aa8d) | `animalabs-context-manager-0.30.1.tgz` | `b0fa81e597c435b1a8f7ca6e5a7c1b6ffd602cd29802e52d16dc6b00bdcfe5f9` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/animalabs-context-manager-0.30.1.tgz) |
| [`d153242d4af798176102aa12de75ccc2ca8c43e9`](https://github.com/theaspirational/membrane/commit/d153242d4af798176102aa12de75ccc2ca8c43e9) | `animalabs-membrane-0.10.4.tgz` | `5036daef24fcbdcb67cedca0042ffc917ae5b9d1ba06b7fd527e71a291175e48` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/animalabs-membrane-0.10.4.tgz), unchanged since rc.1 |
| `4e572fc5b07b37c4f1b3a219bd61c33c581caa7b` | `animalabs-chronicle-0.8.1.tgz` | `bfd66f4c9782bc28c10b4f023edc88cf52114bb619d099d39dd2d5905730a7b5` | [Upstream download](https://registry.npmjs.org/@animalabs/chronicle/-/chronicle-0.8.1.tgz) |
| [`d657c0ee0f31667087612d71da72812fa27eaf73`](https://github.com/theaspirational/okfy/commit/d657c0ee0f31667087612d71da72812fa27eaf73) | `okfy.gz` | `55ead01fc2406b56f4c693c8b5e868098801b8200a1559983c2b091598fd1a5a` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/okfy.gz) |
| [`4d4f879ea9290bcf63ca488165f20abb9bedca6e`](https://github.com/theaspirational/terminal-sessions-mcp/commit/4d4f879ea9290bcf63ca488165f20abb9bedca6e) | `shell.gz` | `46a0f051a7af24bbfdc7a05fa4cba956f1b7f89185fbf065652cadbc45e992f0` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/shell.gz), with a system Bun launcher and trimmed runtime |
| [`0cdbdd45daa9caaaab6c4dabf231a215f802e48f`](https://github.com/theaspirational/telegram-bot-mcpl/commit/0cdbdd45daa9caaaab6c4dabf231a215f802e48f) | `telegram.gz` | `edbf58aa2514186a225e019f177a4b7b1b2621e85ce7b12f92289ca953f829a5` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.3/telegram.gz), with a system Bun launcher |
| [`978b135f3f01d56cf391410766a7bb689b0663c4`](https://github.com/theaspirational/connectome-kitchen/commit/978b135f3f01d56cf391410766a7bb689b0663c4) | `kitchen-0.1.0.mjs` | `d42ce719b84e28ebe3b2d440419a312d3dde948382ccac51e2ead87d2da7ba3e` | Kitchen CLI built locally (Node 24.14.0, `npm run build`), runs on the machine's own Bun |
| [`978b135f3f01d56cf391410766a7bb689b0663c4`](https://github.com/theaspirational/connectome-kitchen/commit/978b135f3f01d56cf391410766a7bb689b0663c4) | `kitchen-store.mjs` | `05c6daa0ddff358a91eb8196709faa77a42d0c615b6695e281771a1eab6b7126` | Shared package helper from the same build, run with the machine's root-owned Bun; it builds OKFy's venv with the machine's root-owned Python |
