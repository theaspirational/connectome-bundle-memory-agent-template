# Bundle Memory for Kitchen

This template starts a personal assistant with a private Git memory pack. The owner chooses the model and identity. Shell and Telegram start disabled.

## Install v0.1.0-rc.2 on Ubuntu 24.04 x86-64

Download the single [prebuilt archive](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.2/connectome-bundle-memory-v0.1.0-rc.2-ubuntu-24.04-x86_64.tar.gz) from the [rc.2 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.2). It includes Kitchen, Host, a neutral memory pack and local installation tools. You can install offline without building the agent. Provider login and model calls may still require network access.

1. Follow the [verification and setup instructions](releases/v0.1.0-rc.2/RELEASE-NOTES.md). Check the archive against the [SHA-256 checksum](releases/v0.1.0-rc.2/SHA256SUMS) before unpacking it. GitHub's automatic source archives lack the install media.
2. Follow the README inside the verified archive. Use a dedicated Linux account with a systemd user session. Keep the default service mode for updates.
3. Run `"$HOME/.local/bin/kitchen" chat --decl "$HOME/bundle-memory/agent.yaml"` to attach. Type `/detach` to leave the service running. Keep the declaration, login files and installed pack private.

**Which commit goes where?** The GitHub tag identifies this documentation and checksum. Kitchen installs the template inside `agent.bundle` from `bundle:main`. Use the archive's `COMMIT` file for `--commit` and check its value against the release notes. The repository's root `template.yaml` still describes the Git-based rc.1 installer.

**Upgrades.** There is no in-place migration from a Git-based rc.1 installation. Keep that installation and its data separate. For a future compatible bundle release, back up your data and follow the update section in the archive's README. Preview the update with `--plan-only` before applying it.

## Organize your own pack

Edit your installed pack. The [starter tree](seed/) is a reference. Kitchen gives each new pack its own identity.

| Location | Use |
| --- | --- |
| [dna/](seed/dna/) | Owner instructions about identity and authority |
| [core/](seed/core/) | Short rules that should affect the next action. Host includes them in context. |
| [notes/](seed/notes/) | Searchable evidence, project details, history and decisions |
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

The default is `Memory`. To add a type, keep `Memory` in the YAML list in [meta/extraction-plan.md](seed/meta/extraction-plan.md), for example `types: [Memory, Decision, Runbook]`. Host can list up to 32 unique type names in Review guidance. Use names matching `[A-Za-z][A-Za-z0-9_-]{0,63}`. Direct updates preserve the existing type. A folder is enough if you only need to group related notes.

The ordinary agent searches and reads under `notes/`. A page elsewhere can appear in the standalone OKFy index and remain invisible to the agent. Ordinary Memory Review prioritizes rules that change the next action. Keep the cue, action, completion check and exceptions together in the most specific `core/` file. No companion note is required. Reserve `notes/` for independently useful material. For example, an acknowledgment can leave a handoff pending until delivery is verified.

Memory Review keeps each page under `notes/` and `core/` to 8 KB (`maxNoteBytes: 8192` in [recipe.json](recipe.json)). When a subject outgrows one page, Review splits it into smaller pages by meaning and links them, instead of squeezing the text. This setting needs a Host build that knows `maxNoteBytes`. The release pinned in `template.yaml` predates it, so update the Host pin before you install from this branch.

### Late review of missed conversations

Late Gap Review can add to notes by default. To allow it to propose core rules too, set `gap_core: "on"` under `settings` in your instance declaration. Omit the setting or use `"off"` to keep it limited to notes. Enable it only if the Review provider is trusted with the memory pack and selected conversation text.

The Host uses one round of the existing budget for a separate check. It includes the source and matching later messages, without sending the entire later conversation or raw tool inputs and results in that extra request. The original planning round still uses its shortened transcript. The verifier must cite a later confirmation of the action. The Host checks that the citation matches the latest input text from outside the agent. A cancelled rule is skipped. Weak evidence leaves a question in the timeline. The language checks recognize limited English and Ukrainian forms, so an unrelated newer message or a paraphrase can also defer a valid rule. Review does not grant new permissions.

For manual maintenance, pause writers and start from the latest clean pack. Keep the pack UID and ledger intact. Check changes with `okfy index <pack>` and `okfy validate <pack>` and commit the intended changes before resuming. Use the Host owner adoption procedure for manual DNA or core changes. Editing those files alone cannot update the pinned state.

## Git-based v0.1.0-rc.1 only

The [original instructions and pins](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.1/README.md) remain available. The files, checks and download table below describe rc.1. For rc.2, see the archive's `RELEASE.json` for component versions and digests.

[template.yaml](template.yaml) pins the input hashes and [recipe.json](recipe.json) sets the Review behavior. [sources.json](sources.json) records the source revisions. Branch names identify publication targets. Only full commits identify source revisions. The npm packages are pinned by SHA-256 because their manifests omit `gitHead`. The two modified packages must retain their fixes for private Review rounds and failed tool results.

Kitchen reads [seed.bundle](seed.bundle) as its Git seed. Its commit tree must match [seed/](seed/) exactly. This is the only Git bundle in this repository. The template contains no runtime binaries or installed agent data.

In a clean clone, run `python3 check.py` with Git and Python 3.11+ to check the seed and pins. Use `python3 check.py --release` to download and hash the configured files and check that Kitchen and OKFy are reachable from `main` and that the Host, Agent Framework and Membrane commits and trees are on their respective `bundle-memory` branches. These Git fetches use anonymous access. This can transfer several hundred megabytes. Neither check starts an agent.

Kitchen uses up to seven files from [GitHub Releases](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.1). The three model bindings share one plugin. Cook is distributed as a Git bundle. Kitchen fetches Host and its full history directly over HTTPS. It verifies the pinned commit and tree before handing the repository to Cook. The two modified npm packages keep their upstream version numbers, so use the hashes below to identify the builds.

The three Kitchen packages are gzip streams in [connectome.kitchen-package/v1](https://github.com/theaspirational/connectome-kitchen/blob/cf01341cdb07787e1ef0914009e283c2e46664cc/src/kitchen/store.ts#L89-L112) format. Use `kitchen-store pack` and verify both `sha256` and `tree_sha256` in the template. A GitHub source archive has a different layout. Even with the runtime installed, a Git template without a package URL must contain the corresponding file.

### Source and input checks

[Host](https://github.com/theaspirational/connectome-host) uses commit `58d2e995313372bd4c246b5c3773d1167fdfbf5f` and tree `c656debc813adcfb2c429ad904f53d372f86d2cb`. The extension in `okfy.gz` has the same tree as the `extensions/bundle-memory` directory at that commit.

The Agent Framework archive was rebuilt from the pinned public commit with Node 22.23.3 and npm 10.9.9. Its 926 entries and compressed bytes matched the package used for the candidate. It carries no `gitHead` field.

The [source pins](sources.json) identify the revisions used for this candidate. The table lists the SHA-256 digests of the files. Host uses the Git object IDs in `pins.host` instead. The Shell package includes an additional launcher whose SHA-256 is listed separately in the source pins.

| Source commit or upstream version | Kitchen input | SHA-256 | Source or download |
|---|---|---|---|
| Template | `recipe.json` | `82593fc234bd949e3d724efd131545c986705c7c4e8e9fd4ff8cf890483d95f1` | Tracked in this repository |
| `46fa3ac2469e68787608ec18b8acc7b33608ff98` | `seed.bundle` | `a2ef7e76adb0a69a6d16a9d400a82111026e0396a4e2a6714eadec1a7539c3d6` | Tracked here, regenerated byte for byte from the neutral seed |
| [`cf01341cdb07787e1ef0914009e283c2e46664cc`](https://github.com/theaspirational/connectome-kitchen/commit/cf01341cdb07787e1ef0914009e283c2e46664cc) | `bundle-memory.mjs` | `de630f4c96ef9f182c11eabf6277ea7d0cf916329fb276a674d59f6e28d1be9d` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.1/bundle-memory.mjs) |
| [`33ca46392867c7ca0841786cadb522b561f87ab6`](https://github.com/theaspirational/connectome-cook/commit/33ca46392867c7ca0841786cadb522b561f87ab6) | `cook.bundle` | `80fee7bb5fb5b1e399d1b5758bc784361c4aafb5c61d0ee1c514306beb815c51` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.1/cook.bundle) |
| [`2f202414f45cef2122f5676a51525fd49624c804`](https://github.com/theaspirational/agent-framework/commit/2f202414f45cef2122f5676a51525fd49624c804) | `animalabs-agent-framework-0.34.0.tgz` | `8f38676fd5925981e8e9cac240b05ea2d57dcd779354792c6e180ad448abc8e3` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.1/animalabs-agent-framework-0.34.0.tgz) |
| [`d153242d4af798176102aa12de75ccc2ca8c43e9`](https://github.com/theaspirational/membrane/commit/d153242d4af798176102aa12de75ccc2ca8c43e9) | `animalabs-membrane-0.10.4.tgz` | `5036daef24fcbdcb67cedca0042ffc917ae5b9d1ba06b7fd527e71a291175e48` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.1/animalabs-membrane-0.10.4.tgz) |
| `d2e95c558953729692405f1ca6329593180261a8` | `animalabs-chronicle-0.6.0.tgz` | `81c28926de6da7d60bad5bcbed985a3154f4322b22545b9ebfd2487d2fedad14` | [Upstream download](https://registry.npmjs.org/@animalabs/chronicle/-/chronicle-0.6.0.tgz) |
| `5cd5e17d6553fb814875a02eca6945763da65f17` | `animalabs-context-manager-0.27.0.tgz` | `3da65136f04ee2d0c453a369c343f407783353c220ca2f476032aa722687258e` | [Upstream download](https://registry.npmjs.org/@animalabs/context-manager/-/context-manager-0.27.0.tgz) |
| [`315b766e78d1ac5d5d9a0c0f4799f25fae1ce9c3`](https://github.com/theaspirational/okfy/commit/315b766e78d1ac5d5d9a0c0f4799f25fae1ce9c3) | `okfy.gz` | `c6dd28e950f799e12181d945a864fdc8e13a7e6e804da6d55ff7a59b3fcb9bfb` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.1/okfy.gz) |
| [`4d4f879ea9290bcf63ca488165f20abb9bedca6e`](https://github.com/theaspirational/terminal-sessions-mcp/commit/4d4f879ea9290bcf63ca488165f20abb9bedca6e) | `shell.gz` | `f2c10f9749753dc321d3b2dc6dc9853f10ece0e9dd941c54d632727598ae80ae` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.1/shell.gz) |
| [`0cdbdd45daa9caaaab6c4dabf231a215f802e48f`](https://github.com/theaspirational/telegram-bot-mcpl/commit/0cdbdd45daa9caaaab6c4dabf231a215f802e48f) | `telegram.gz` | `53a7a99f696ada297e503b0776b002e4792cf2ac3cbe1a8b7869a6f6e5578987` | [Release asset](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.1/telegram.gz) |
| @oven/bun-linux-x64@1.4.4 | `bun` | `10702245766b225e70bbf6235fd6b47214fd94b4760d00ffaed8ab0df57ac235` | [Upstream download](https://unpkg.com/@oven/bun-linux-x64@1.4.4/bin/bun) |
| @openai/codex 0.177.4 | `codex-linux-x64.tgz` | `59e1a39c26fefa79dc757aaaa0bdcb5416d68b0cb27f0f810b63f653c3709182` | [Upstream download](https://registry.npmjs.org/@openai/codex/-/codex-0.177.4-linux-x64.tgz) for Codex login |
| Node 24.14.0 | `bin/node` | `e237a2839d0cbdc9a9a2adda1a184afc0f5b20306ffbe923af5686550472d8a8` | [Verified binary inside upstream archive](https://nodejs.org/dist/v24.14.0/node-v24.14.0-linux-x64.tar.xz) |
| [`cf01341cdb07787e1ef0914009e283c2e46664cc`](https://github.com/theaspirational/connectome-kitchen/commit/cf01341cdb07787e1ef0914009e283c2e46664cc) | `kitchen-0.1.0.mjs` | `0ef8307865a72c397e0cac55aaedf93d7d28d30c9702f7182360cbc21bddbd7a` | System prerequisite built byte for byte from public Kitchen. |
| [`cf01341cdb07787e1ef0914009e283c2e46664cc`](https://github.com/theaspirational/connectome-kitchen/commit/cf01341cdb07787e1ef0914009e283c2e46664cc) | `kitchen-store.mjs` | `0b5057f08e3aeb46fce74f9e7e4e253b1b8c052d9dfc57518006494435c58442` | System prerequisite built byte for byte from public Kitchen. |
