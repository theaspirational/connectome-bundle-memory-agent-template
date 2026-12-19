# Bundle Memory v0.1.0-rc.3 for Ubuntu 24.04 x86-64

One archive contains the prebuilt agent, Kitchen, the neutral memory seed and local installation tools. It no longer includes Node, Bun, Python or the Codex CLI: the installation scripts and Kitchen check them first and offer to install a missing one (see **Prerequisites**). Download the named asset from the [rc.3 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). GitHub's automatic source archives do not include it.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 28789282 |
| SHA-256 | `9807e7605d417640b8a4af434fa75599cbe842ead029d7fe378e8989002b8342` |
| Media commit (bundle:main) | `1afc0362ddd6b41898bca0a75b21c03035369b95` |
| Embedded template.yaml SHA-256 | `380f7492005682353605f1cb543b9ad891dd45f64c1d3ef142691fc4c2cf1724` |
| Kitchen | `141c32624e0a3da4e96eaedca645969656699f03` (branch `release/v0.1.0-rc.3`), CLI SHA-256 `c447b67da845d12fe6ad371117f23a7df91fb0c9c0d511cf3d76b36dd24ceb05` |
| Kitchen plugin (`bundle-memory.mjs`) | `eed503e5220ec7f6946cd00a60928188ba204659`, SHA-256 `b1ba2978ce649b7eadd50d419367211692f6a305127932c090f3d44ba8a29bbc` |
| Host | `9e8c99c9f7e45897febd5a7bdcc690b4d40ab326` |

The GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository are the Git-based form of this release.

## Prerequisites

Kitchen, `kitchen-bootstrap.sh` and `install-prerequisites.sh` check each version before they write anything. At a terminal on Ubuntu or Debian (x86-64) they offer to install a missing or older one, at the minimum version below: Node.js from the official nodejs.org archive and Bun from its official GitHub release, each checked against the release's `SHASUMS256.txt` and installed root-owned under `/usr/local`; Python 3.12 with `venv` from the Ubuntu 24.04 archive (`apt-get`); and, for the local Codex route only, the Codex CLI with `npm install -g --prefix /usr/local`. They show the exact commands first and run them only after you confirm, all at once or per tool, through `sudo` for the agent account. A download whose SHA-256 differs is deleted and nothing is installed. Without a terminal, without `sudo`, on another system or when you decline, they refuse with the same commands for an administrator. You can also install the tools first by hand: the archive's README lists the commands.

| Tool | Minimum version | Needed for | Install from |
|---|---|---|---|
| Node.js | 24.14.0 | Kitchen and the shared package helper | [nodejs.org](https://nodejs.org/en/download) |
| Bun | 1.4.4 | The Host (Kitchen copies it into each build) and Kitchen's file publication | [bun.com](https://bun.com) |
| Python | 3.12 (CPython 3.12.x, with `venv`) | OKFy, the memory tools: the package helper builds their venv from the wheels in `okfy.gz`, offline | Ubuntu 24.04: `sudo apt install python3.12 python3.12-venv` ([python.org](https://www.python.org/downloads/) elsewhere) |
| Codex CLI (`@openai/codex`) | 0.177.4 | Only the local Codex subscription route. Claude and Gate do not use it | [github.com/openai/codex](https://github.com/openai/codex), for example `npm install -g @openai/codex` |

The minimums are the versions rc.1 and rc.2 shipped and were checked with. The Host itself asks for Bun 1.4.3 or newer and names no Codex version. The agent account uses the `node`, `bun`, `python3.12` (or `python3`) and `codex` it finds on its `PATH`, and Kitchen writes the Bun, Python and Codex CLI it found into the declaration. Python must be the root-owned system Python, because the administrator's helper builds the shared venv with it. The administrator's package helper runs as root and needs root-owned Node and Bun at `/usr/local/bin` or `/usr/bin`, and Python 3.12 with `venv` there. The machine also needs Ubuntu 24.04 x86-64, a systemd user session, Git, sudo, loginctl, GNU tar, gzip, coreutils and flock.

## Verify and unpack

Compare the archive digest before extracting. Use Bash from the download directory with administrator help. Stop if any command fails. Use a new directory for the release.

```bash
file=connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz
printf '%s  %s\n' 9807e7605d417640b8a4af434fa75599cbe842ead029d7fe378e8989002b8342 "$file" | sha256sum -c -
```

Continue only if the result is OK.

```bash
base=/opt/connectome-bundle-memory-v0.1.0-rc.3
sudo mkdir -m 755 "$base"
sudo tar --no-same-owner -xzf "$file" -C "$base"
m="$base/connectome-bundle-memory"
(cd "$m" && sha256sum -c SHA256SUMS)
cat "$m/README.md"
```

## Install and update

For a new agent, install the prerequisites, then continue at **Install the service** in the extracted README with the same shell and a dedicated Linux account with a systemd user session. The installer can pause for an administrator to install OKFy from local media. Resume with the generated declaration. Keep the default stable service mode, connect with `kitchen chat` and type `/detach` to leave the agent running.

To update an agent installed from the rc.2 archive, follow **Update from rc.2** in the extracted README. In short:

1. Move Kitchen to the system Node, Bun and Python. rc.2's `install-prerequisites.sh` left Node 24.14.0 and Bun 1.4.4 in `/usr/local/bin`, which meet the prerequisites. Install Python 3.12 with `venv` (`sudo apt install python3.12 python3.12-venv`). Run this release's `install-prerequisites.sh` (it replaces rc.2's package helper), then this release's `kitchen-bootstrap.sh` with `KITCHEN_NODE=/usr/local/bin/node`. For the Codex route, install the Codex CLI.
2. Back up the memory pack (with its `.git`) and the agent's data directory. Keep the rc.2 media.
3. Before the update, add `timeline` to the `types` list in the pack's `meta/extraction-plan.md`, keeping `Memory`, and commit that file. Without it, every Review fails to write its timeline page and credits nothing.
4. Before the update, delete `gap_core` from the declaration's `settings` if you set it. Kitchen refuses a setting the template no longer declares.
5. Update with `--plan-only` first, then apply.
6. After the update, rebuild the pack's OKFy index with OKFy's venv (`okfy index`, then `okfy validate`; the README shows the commands). Its format is now `okfy-index@2`. Record any retrieval evals of the pack again, because they were measured on the old index.

Foreground installations made with `--tui` cannot use the service update path. Git-based v0.1.0-rc.1 installations have no in-place migration to this channel.

## Changes since rc.2

**Memory**

- Each Memory Review now writes one timeline page for the stretch it reviewed, under `notes/timeline/`. The Host sets the page's path, type, period and tags, and the model writes only what was decided, what is open and the last exchange. The new seed declares the `timeline` type.
- After a Review moves the conversation window, the agent starts from the newest timeline page instead of a plain handoff.
- Ordinary searches leave timeline pages out. The agent finds them by searching with type `timeline`.
- Memory Review and Idle Review use the second edition of their instructions: find the cue, the next action and its check; put standing rules in core; keep one current page per subject.
- Pages under `notes/` and `core/` stay under 8 KB. A subject that outgrows a page is split by meaning, and pages are rewritten with the current answer instead of a correction trail. The seed's filing note says the same.

**Idle Review**

- Idle Review now also starts after two quiet hours, at most once a day, at any hour.
- It folds the oldest timeline pages into topic pages and marks them folded. It can split a page that covers two subjects, merge duplicates, and move or delete a page under `notes/`, never a timeline page, core or DNA. These steps need the bundled OKFy, which can now delete a page.
- When a Review outgrows its context, the Host summarises its earlier rounds and goes on, instead of stopping.
- The 5-minute cache start now begins 30 seconds before the cache ends (rc.2's archive used 75 seconds).

**Late Review**

- The late Gap Review no longer changes core rules, and the `gap_core` setting is gone. A rule it finds goes into its timeline page under "For core:", and the next Idle Review checks it against the current core.

**Prerequisites and Kitchen**

- The archive no longer ships Node, Bun, Python, the Codex CLI or the xz package, and the shared packages leave out what their runtimes never load. It is 29 MB instead of 404 MB. The machine provides Node 24.14.0+, Bun 1.4.4+, Python 3.12 with `venv` and, for the local Codex route only, the Codex CLI 0.177.4+ (see **Prerequisites**).
- `okfy.gz` (11 MB instead of 64 MB) holds OKFy's own wheels, built from `d657c0ee`, and the CPython 3.12 manylinux x86-64 and pure wheels of every runtime dependency at the versions OKFy's `adapters/mcp/uv.lock` pins (now `mcp` 1.28.1, `pydantic` 2.13.4 and so on, one minor behind the set rc.1 and rc.2 shipped), with `--require-hashes` from the lock. It no longer contains a Python interpreter. When the administrator installs it, the package helper builds its venv at `/opt/connectome/venv/sha256/<tree>` from the machine's Python and these wheels, without network access, and Kitchen checks that venv file by file on every use.
- `host.gz` (11 MB instead of 34 MB) leaves out what Bun never loads: TypeScript and type packages, source maps, declaration files, the `dist/` builds of the Agent Framework, Context Manager and Membrane (Bun loads their `src/`), other platforms' Chronicle binaries, test and documentation directories, and the Discord packages, which the Agent Framework loads only for a configured Discord client. `shell.gz` (6 MB instead of 15 MB) leaves out its development tools the same way. Native libraries are stripped of unneeded symbols.
- Kitchen `141c3262` runs on the machine's own Node. `kitchen-bootstrap.sh` takes the first `node` on `PATH`, or `KITCHEN_NODE`, and refuses an older one (at a terminal it offers to install Node first). The template's `pins.node` and `pins.bun` give minimum versions instead of digests, and the Codex binding's CLI policy is `source: system, min_version: 0.177.4`.
- At a terminal, `kitchen install` now checks the prerequisites right after you trust the template, shows each one (OK, missing, too old, not usable, or optional for the Codex CLI until you choose the route), and offers to install the missing ones as described under **Prerequisites**; it checks again and goes on. For the local Codex route it checks and offers the Codex CLI again after you choose the route. `kitchen-bootstrap.sh` offers Node.js with the new `install-node.sh`, and `install-prerequisites.sh` offers Node.js, Bun and Python (and with `--codex` the Codex CLI) before it installs the package helper. Without a terminal all three refuse as before, now with the commands that would fix it (`install_commands` in Kitchen's receipt).
- `kitchen install` checks Node, Bun, Python (version, `venv`, root ownership) and, for the local Codex route, the Codex CLI before it writes anything, and writes the Bun, Python and Codex CLI it found into the declaration (`tools.bun`, `tools.python`, `tools.codex`). Each build runs its own copy of that Bun; the build's lock records its version and digest, and the Python behind the venv (`runtimePython`).
- `install-prerequisites.sh` installs the shared package helper and no longer ships tools. It first checks root-owned Node, Bun and Python 3.12 with `venv` at `/usr/local/bin` or `/usr/bin`, which the helper runs as root, and offers to install a missing one.

**Host and components**

- The Host moved all Bundle Memory code into its `extensions/bundle-memory` extension. The Host's own code no longer names it. The admission check moved with it, so the Kitchen plugin now names `extensions/bundle-memory/scripts/preflight-bundle-memory.ts`. The check and its answers are unchanged.
- The operator's handling of a held Review write is now two Web UI routes of the extension, `GET /ext/bundle-memory/review-holds` and `POST /ext/bundle-memory/review-reconcile`. They need the Web UI with basic authentication, which this template leaves off.
- The recipe drops options the Host retired: the plain rollover settings, the proactive Review, the fixed directory names, the signed-thinking witness, the pilot itinerary and the Gap Review of core.
- Components: Host `9e8c99c9`, Agent Framework `db6fbc22` (0.37.2), Context Manager `a9fa7e9f` (0.30.1, with the compaction chain), Chronicle 0.8.1, OKFy `d657c0ee`. Membrane (0.10.4 with the failed-tool-output fix), Shell (slimmed) and Telegram are unchanged. Profile version 5.

## What was tested

On the build machine (Ubuntu 24.04 x86-64, without a systemd user manager), the archive above passed its own `SHA256SUMS`. Its `agent.bundle` gave the media commit above, and every input matched its pin, including the decoded `host.gz` and `okfy.gz` trees. Kitchen's test suite passed except for ten tests that also fail before this change on that machine (systemd, Git policy and terminal tests). Its state-init tests ran against the machine's Python 3.12, including one that built OKFy's venv from this `okfy.gz` offline and minted two different pack UIDs with the real OKFy.

The install path ran with the machine's own tools: Node 24.14.0, Bun 1.4.4 and Codex CLI 0.177.4 on the agent account's `PATH`, Ubuntu's `python3.12` 3.12.3 with `python3.12-venv`, root-owned Node and Bun in a private `/usr/local` for the administrator, and a private `/opt/connectome`, so nothing on the machine changed.

- `kitchen-bootstrap.sh` installed Kitchen on that Node. It refused, before writing anything, with no `node` on `PATH` and with Node 22.23.5 first on `PATH`.
- `install-prerequisites.sh` refused with no Node, with no Bun, with Bun 1.1.0, with no Python, with only Python 3.11 and with Python 3.12 without `python3.12-venv`, and then installed the package helper. The helper installed `okfy.gz` from Kitchen's printed command and built its venv from the machine's Python. Built again without any network interface, the venv was identical file for file.
- `kitchen install --tui` with the Claude binding recorded `tools.python` and passed fetch, plan, prepare and verify. The build runs a copy of that Bun, and its lock records Python 3.12.3. With the build's Bun and the release's mock provider, the admission-only and full preflights passed, including OKFy's 12-tool handshake through the venv, and one mock turn completed with the same command line and environment as the build's `run.sh`. `kitchen verify` passed again with no Codex CLI on `PATH`. OKFy's `index` and `validate` ran on the new pack through a venv built from the same package.
- Install refused, before writing a build, with Bun 1.1.0 first on `PATH`, with no Bun at all, with no Python, with only Python 3.11, with Python 3.12 without `ensurepip` (`python3.12-venv`), with a `python3.12` the agent account owns, and when Kitchen ran on Node 22.23.5. The package helper refused a Python that is not root's, Python 3.11 and Python 3.12 without `ensurepip`. With the Codex binding, install refused with no Codex CLI and with Codex 0.150.0. With Codex 0.177.4 it passed plan, prepare and verify and stopped at the Codex login, which needs a real login.

The recipe, unchanged by this, was also loaded by the Host's recipe loader and the extension's validator for the Claude and Codex bindings and for both cache lengths.

The prerequisite check and offer ran with this archive in a private mount namespace with empty `/usr/local` and `/opt`, so nothing on the machine changed, downloading from nodejs.org, GitHub and the npm registry:

- `kitchen-bootstrap.sh` with no Node: at a terminal it showed `install-node.sh`'s commands. Declined, it refused and wrote nothing. With the downloaded archive altered on the way, it refused with a checksum mismatch and installed nothing. Accepted, it installed Node.js 24.14.0 from nodejs.org (SHA-256 checked), root-owned in `/usr/local` through `sudo`, and went on to install Kitchen. Without a terminal it printed the commands and refused.
- `install-prerequisites.sh` with no Bun: without a terminal it refused with the commands, and at a terminal so did "install nothing". With `--codex` and "install all" it installed Bun 1.4.4 from its GitHub release (SHA-256 checked) and the Codex CLI 0.177.4 with npm, checked again and installed the package helper.
- `kitchen install` at a terminal: with everything installed it showed every tool as OK and went on to fetch and the usual pause for the shared packages. With no Bun and only Python 3.13, it offered Bun and Ubuntu's `python3.12` packages; declined, it stopped before writing anything and printed the commands. Choosing per tool, it installed Bun through `sudo`, checked again and went on. With the Codex binding and no Codex CLI, it showed the CLI as optional first, offered it once the route was chosen, installed it with npm through `sudo` and went on. At a terminal the account could not reopen (as after `su`) it offered nothing and refused with the commands.
- Not run for real: the Python installation itself (`apt-get` would change the machine; unit tests cover it with a mocked command runner), a `sudo` password prompt (the test account has passwordless `sudo`), Debian and other systems, a CPU without AVX2, and Kitchen's own offer of Node (Kitchen always runs on a Node; unit tests cover it). Kitchen's unit tests also cover a declined offer, no `sudo`, `sudo` refusing, a checksum mismatch, unsupported systems and the Codex CLI's optional and required cases.

These checks did not cover a service under a real systemd user manager, the terminal user interface (`kitchen chat`, attach) on the slimmed Host, an update from an rc.2 installation, a Memory Review with a real model, real provider login, model responses, optional Shell or Telegram connections (the slimmed Shell package was not started), the Git-based form, newer Node, Bun, Python or Codex releases than the minimums, Python 3.13 or later (this release ships wheels for 3.12 only), or long-term memory behavior.
