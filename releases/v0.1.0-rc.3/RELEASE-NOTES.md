# Bundle Memory v0.1.0-rc.3 for Ubuntu 24.04 x86-64

One archive contains the prebuilt agent, Kitchen, the neutral memory seed and local installation tools. It no longer includes Node, Bun or the Codex CLI: install them first (see **Prerequisites**). Download the named asset from the [rc.3 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). GitHub's automatic source archives do not include it.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 113035683 |
| SHA-256 | `91f4d097a1862b0ed0af929cf3b1ed38b07938a7ad83ebba8e2c2bd6ec7be84f` |
| Media commit (bundle:main) | `7f5de60388dc248af19c96f5ee40a7cf3301919b` |
| Embedded template.yaml SHA-256 | `a70d1ecfd52ac97efd872756d206417606114343fefc14b068c12680aed7b76b` |
| Kitchen | `65345f1234bd5ffec20ef6f0d38d54ee3424cee2` (branch `release/v0.1.0-rc.3`), CLI SHA-256 `15dbe8d2b58abff526a75a1782808477c41b2ab56dea9de7a52a2924b349582f` |
| Kitchen plugin (`bundle-memory.mjs`) | `eed503e5220ec7f6946cd00a60928188ba204659`, SHA-256 `b1ba2978ce649b7eadd50d419367211692f6a305127932c090f3d44ba8a29bbc` |
| Host | `9e8c99c9f7e45897febd5a7bdcc690b4d40ab326` |

The GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository are the Git-based form of this release.

## Prerequisites

Install these from their official sources before you start. Kitchen, `kitchen-bootstrap.sh` and `install-prerequisites.sh` check each version before they write anything, and refuse with the name of a missing or older tool and where to get it.

| Tool | Minimum version | Needed for | Install from |
|---|---|---|---|
| Node.js | 24.14.0 | Kitchen and the shared package helper | [nodejs.org](https://nodejs.org/en/download) |
| Bun | 1.4.4 | The Host (Kitchen copies it into each build) and Kitchen's file publication | [bun.com](https://bun.com) |
| Codex CLI (`@openai/codex`) | 0.177.4 | Only the local Codex subscription route. Claude and Gate do not use it | [github.com/openai/codex](https://github.com/openai/codex), for example `npm install -g @openai/codex` |

The minimums are the versions rc.1 and rc.2 shipped and were checked with. The Host itself asks for Bun 1.4.3 or newer and names no Codex version. The agent account uses the `node`, `bun` and `codex` it finds on its `PATH`, and Kitchen writes the Bun and Codex CLI it found into the declaration. The administrator's package helper runs as root and needs root-owned Node and Bun at `/usr/local/bin` or `/usr/bin`. The machine also needs Ubuntu 24.04 x86-64, a systemd user session, Git, sudo, loginctl, GNU tar, gzip, coreutils and flock. OKFy and its Python 3.12 still ship in the archive.

## Verify and unpack

Compare the archive digest before extracting. Use Bash from the download directory with administrator help. Stop if any command fails. Use a new directory for the release.

```bash
file=connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz
printf '%s  %s\n' 91f4d097a1862b0ed0af929cf3b1ed38b07938a7ad83ebba8e2c2bd6ec7be84f "$file" | sha256sum -c -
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

1. Move Kitchen to the system Node and Bun. rc.2's `install-prerequisites.sh` left Node 24.14.0 and Bun 1.4.4 in `/usr/local/bin`, which meet the prerequisites. Run this release's `install-prerequisites.sh` (it replaces rc.2's package helper), then this release's `kitchen-bootstrap.sh` with `KITCHEN_NODE=/usr/local/bin/node`. For the Codex route, install the Codex CLI.
2. Back up the memory pack (with its `.git`) and the agent's data directory. Keep the rc.2 media.
3. Before the update, add `timeline` to the `types` list in the pack's `meta/extraction-plan.md`, keeping `Memory`, and commit that file. Without it, every Review fails to write its timeline page and credits nothing.
4. Before the update, delete `gap_core` from the declaration's `settings` if you set it. Kitchen refuses a setting the template no longer declares.
5. Update with `--plan-only` first, then apply.
6. After the update, rebuild the pack's OKFy index with the bundled OKFy (`okfy index`, then `okfy validate`). Its format is now `okfy-index@2`. Record any retrieval evals of the pack again, because they were measured on the old index.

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

- The archive no longer ships Node, Bun, the Codex CLI or the xz package. It is 113 MB instead of 404 MB. The machine provides Node 24.14.0+, Bun 1.4.4+ and, for the local Codex route only, the Codex CLI 0.177.4+ (see **Prerequisites**).
- Kitchen `65345f12` runs on the machine's own Node. `kitchen-bootstrap.sh` takes the first `node` on `PATH`, or `KITCHEN_NODE`, and refuses an older one. The template's `pins.node` and `pins.bun` give minimum versions instead of digests, and the Codex binding's CLI policy is `source: system, min_version: 0.177.4`.
- `kitchen install` checks Node, Bun and, for the local Codex route, the Codex CLI before it writes anything, and writes the Bun and Codex CLI it found into the declaration (`tools.bun`, `tools.codex`). Each build runs its own copy of that Bun; the build's lock records its version and digest.
- `install-prerequisites.sh` now only installs the shared package helper. It first checks root-owned Node and Bun at `/usr/local/bin` or `/usr/bin`, which the helper runs as root.

**Host and components**

- The Host moved all Bundle Memory code into its `extensions/bundle-memory` extension. The Host's own code no longer names it. The admission check moved with it, so the Kitchen plugin now names `extensions/bundle-memory/scripts/preflight-bundle-memory.ts`. The check and its answers are unchanged.
- The operator's handling of a held Review write is now two Web UI routes of the extension, `GET /ext/bundle-memory/review-holds` and `POST /ext/bundle-memory/review-reconcile`. They need the Web UI with basic authentication, which this template leaves off.
- The recipe drops options the Host retired: the plain rollover settings, the proactive Review, the fixed directory names, the signed-thinking witness, the pilot itinerary and the Gap Review of core.
- Components: Host `9e8c99c9`, Agent Framework `db6fbc22` (0.37.2), Context Manager `a9fa7e9f` (0.30.1, with the compaction chain), Chronicle 0.8.1, OKFy `d657c0ee`. Membrane (0.10.4 with the failed-tool-output fix), Shell and Telegram are unchanged. Profile version 5.

## What was tested

On the build machine (Ubuntu 24.04 x86-64, without a systemd user manager), the archive above passed its own `SHA256SUMS`. Its `agent.bundle` gave the media commit above, and every input matched its pin, including the decoded `host.gz` and `okfy.gz` trees. Kitchen's test suite passed except for ten tests that also fail before this change on that machine (systemd, Git policy and terminal tests).

The install path ran with the machine's own tools: Node 24.14.0, Bun 1.4.4 and Codex CLI 0.177.4 on the agent account's `PATH`, root-owned Node and Bun in a private `/usr/local` for the administrator, and a private `/opt/connectome` store, so nothing on the machine changed.

- `kitchen-bootstrap.sh` installed Kitchen on that Node. It refused, before writing anything, with no `node` on `PATH` and with Node 22.23.5 first on `PATH`.
- `install-prerequisites.sh` refused with no Node, with no Bun and with Bun 1.1.0, and then installed the package helper. The helper installed `okfy.gz` from Kitchen's printed command.
- `kitchen install --tui` with the Claude binding passed fetch, plan, prepare and verify. The build runs a copy of that Bun. With the build's Bun and the release's mock provider, the admission-only and full preflights passed, including OKFy's 12-tool handshake, and one mock turn completed with the same command line and environment as the build's `run.sh`. `kitchen verify` passed again with no Codex CLI on `PATH`.
- Install refused, before writing a build, with Bun 1.1.0 first on `PATH`, with no Bun at all, and when Kitchen ran on Node 22.23.5. With the Codex binding it refused with no Codex CLI and with Codex 0.150.0. With Codex 0.177.4 it passed plan, prepare and verify and stopped at the Codex login, which needs a real login.

The recipe, unchanged by this, was also loaded by the Host's recipe loader and the extension's validator for the Claude and Codex bindings and for both cache lengths.

These checks did not cover a service under a real systemd user manager, an update from an rc.2 installation, a Memory Review with a real model, real provider login, model responses, optional Shell or Telegram connections, the Git-based form, newer Node, Bun or Codex releases than the minimums, or long-term memory behavior.
