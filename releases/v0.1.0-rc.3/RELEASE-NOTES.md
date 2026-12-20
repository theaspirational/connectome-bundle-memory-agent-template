# Bundle Memory v0.1.0-rc.3 for Ubuntu 24.04 x86-64

One archive contains the prebuilt agent, Kitchen, the neutral memory seed and local installation tools. It no longer includes Node, Bun, Python or the Codex CLI: the installation scripts and Kitchen check them first and offer to install a missing one (see **Prerequisites**). Download the named asset from the [rc.3 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). GitHub's automatic source archives do not include it.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 28795805 |
| SHA-256 | `7bfe508d3caa4c8b6911613b9cfca167634f3c71656e4bcd9a48a40eb11e989a` |
| Media commit (bundle:main) | `70a252b71b08bca763ad7c8d00af2b3221eef089` |
| Embedded template.yaml SHA-256 | `d62fa489626474f2726b4404d32f75c96dd4d80847947ac6cfde8179cc341c45` |
| Kitchen | `65420252617f0e44b44ef00fbcc995946fbfcbae` (branch `release/v0.1.0-rc.3`), CLI SHA-256 `b0b575c505962a1b0a4ecc5d64fac685a64762afefed735fb376d2b88fd7e330` |
| Kitchen plugin (`bundle-memory.mjs`) | `eed503e5220ec7f6946cd00a60928188ba204659`, SHA-256 `b1ba2978ce649b7eadd50d419367211692f6a305127932c090f3d44ba8a29bbc` |
| Host | `9e8c99c9f7e45897febd5a7bdcc690b4d40ab326` |

The GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository are the Git-based form of this release.

## Prerequisites

Kitchen and the shared package helper run on Bun; Node is no longer needed except by the optional Shell and Telegram connectors. Kitchen, `kitchen-bootstrap.sh` and `install-prerequisites.sh` check each version before they write anything. At a terminal on Ubuntu or Debian (x86-64) they offer to install a missing or older one, at the minimum version below: Bun from its official GitHub release and (only once you enable the Shell or Telegram connector, or with `install-prerequisites.sh --node`) Node.js from the official nodejs.org archive, each checked against the release's `SHASUMS256.txt` and installed root-owned under `/usr/local`; Python 3.12 with `venv` from the Ubuntu 24.04 archive (`apt-get`); and, for the local Codex route only, the Codex CLI with `bun add -g` (under `/usr/local/lib/bun-global`, the command in `/usr/local/bin`). They show the exact commands first and run them only after you confirm, all at once or per tool, through `sudo` for the agent account. A download whose SHA-256 differs is deleted and nothing is installed. Without a terminal, without `sudo`, on another system or when you decline, they refuse with the same commands for an administrator. You can also install the tools first by hand: the archive's README lists the commands.

| Tool | Minimum version | Needed for | Install from |
|---|---|---|---|
| Bun | 1.4.4 | Kitchen, the shared package helper and the Host (Kitchen copies it into each build) | [bun.com](https://bun.com) |
| Python | 3.12 (CPython 3.12.x, with `venv`) | OKFy, the memory tools: the package helper builds their venv from the wheels in `okfy.gz`, offline | Ubuntu 24.04: `sudo apt install python3.12 python3.12-venv` ([python.org](https://www.python.org/downloads/) elsewhere) |
| Codex CLI (`@openai/codex`) | 0.177.4 | Only the local Codex subscription route. Claude and Gate do not use it. Kitchen runs its native executable, so this route needs no Node | [github.com/openai/codex](https://github.com/openai/codex), for example `bun add -g @openai/codex` |
| Node.js | 24.14.0 (Node 24) | Only the optional Shell and Telegram connectors, at `/usr/local/bin/node` (the Shell's native terminal module is built for Node 24); both start disabled | [nodejs.org](https://nodejs.org/en/download) |

The minimums are the versions rc.1 and rc.2 shipped and were checked with. The Host itself asks for Bun 1.4.3 or newer and names no Codex version. The agent account uses the `bun`, `python3.12` (or `python3`) and `codex` it finds on its `PATH`; `kitchen-bootstrap.sh` names the Bun it chose in the `kitchen` launcher, and Kitchen writes the Bun, Python and Codex CLI it found into the declaration. Python must be the root-owned system Python, because the administrator's helper builds the shared venv with it. The administrator's package helper runs as root on a root-owned Bun at `/usr/local/bin` or `/usr/bin` and needs Python 3.12 with `venv` there. The machine also needs Ubuntu 24.04 x86-64, a systemd user session, Git, sudo, loginctl, GNU tar, gzip, coreutils and flock.

## Verify and unpack

Compare the archive digest before extracting. Use Bash from the download directory with administrator help. Stop if any command fails. Use a new directory for the release.

```bash
file=connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz
printf '%s  %s\n' 7bfe508d3caa4c8b6911613b9cfca167634f3c71656e4bcd9a48a40eb11e989a "$file" | sha256sum -c -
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

1. Move Kitchen to the system Bun and Python. rc.2's `install-prerequisites.sh` left Bun 1.4.4 (and Node 24.14.0, which the Shell and Telegram connectors still use) in `/usr/local/bin`. Install Python 3.12 with `venv` (`sudo apt install python3.12 python3.12-venv`). Run this release's `install-prerequisites.sh` (it replaces rc.2's package helper; add `--node` if you use one of those connectors), then this release's `kitchen-bootstrap.sh` with `KITCHEN_BUN=/usr/local/bin/bun`. For the Codex route, install the Codex CLI.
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

- The archive no longer ships Node, Bun, Python, the Codex CLI or the xz package, and the shared packages leave out what their runtimes never load. It is 29 MB instead of 404 MB. The machine provides Bun 1.4.4+, Python 3.12 with `venv`, for the local Codex route only the Codex CLI 0.177.4+, and for the optional Shell and Telegram connectors only Node 24.14.0+ (see **Prerequisites**).
- `okfy.gz` (11 MB instead of 64 MB) holds OKFy's own wheels, built from `d657c0ee`, and the CPython 3.12 manylinux x86-64 and pure wheels of every runtime dependency at the versions OKFy's `adapters/mcp/uv.lock` pins (now `mcp` 1.28.1, `pydantic` 2.13.4 and so on, one minor behind the set rc.1 and rc.2 shipped), with `--require-hashes` from the lock. It no longer contains a Python interpreter. When the administrator installs it, the package helper builds its venv at `/opt/connectome/venv/sha256/<tree>` from the machine's Python and these wheels, without network access, and Kitchen checks that venv file by file on every use.
- `host.gz` (11 MB instead of 34 MB) leaves out what Bun never loads: TypeScript and type packages, source maps, declaration files, the `dist/` builds of the Agent Framework, Context Manager and Membrane (Bun loads their `src/`), other platforms' Chronicle binaries, test and documentation directories, and the Discord packages, which the Agent Framework loads only for a configured Discord client. `shell.gz` (6 MB instead of 15 MB) leaves out its development tools the same way. Native libraries are stripped of unneeded symbols.
- Kitchen `6542025` runs on the machine's own Bun, and so does the shared package helper: Node is no longer a prerequisite. `kitchen-bootstrap.sh` takes the first `bun` on `PATH` (then `/usr/local/bin/bun`, `/usr/bin/bun`), or `KITCHEN_BUN`, and refuses an older one or a `bun` that is not Bun (at a terminal it offers to install Bun first, with the new `install-bun.sh`). The launcher starts Bun without the working directory's `.env` or `bunfig.toml` and without package installs, and Kitchen starts its own children the same way. On Bun, Kitchen reads the account from the password database rather than `HOME` and `USER` (Bun's `os.userInfo()` takes them from the environment), and runs the template plugin's hooks without Node's read-only permission flags, which Bun does not have. The helper's launcher refuses a Bun that is not root-controlled, as before for Node. The offline template names no `pins.node`; `pins.bun` gives a minimum version, and the Codex binding's CLI policy is `source: system, min_version: 0.177.4`.
- Node remains only where something runs on it: the optional Shell and Telegram connectors run `/usr/local/bin/node` (the template now says so in `externals.shell.node` and `externals.telegram.node`; Kitchen checks and offers that Node only while one of them is enabled, and `verify` reports `host.external.<id>.node`), and the Git-based form, which runs Kitchen on Node 24.14.0 because Kitchen reads Cook's package archives with a reader verified on Node only (`KITCHEN_NODE` makes `kitchen-bootstrap.sh` write such a launcher; Kitchen on Bun refuses the Git form with that advice). The Codex route needs no Node: Kitchen runs the Codex package's native executable, and the offer installs the package with Bun.
- At a terminal, `kitchen install` now checks the prerequisites right after you trust the template, shows each one (OK, missing, too old, not usable, or optional for the Codex CLI until you choose the route), and offers to install the missing ones as described under **Prerequisites**; it checks again and goes on. For the local Codex route it checks and offers the Codex CLI again after you choose the route. `kitchen-bootstrap.sh` offers Bun with `install-bun.sh`, and `install-prerequisites.sh` offers Bun and Python (with `--codex` the Codex CLI, with `--node` Node.js for the connectors) before it installs the package helper. Without a terminal all three refuse as before, now with the commands that would fix it (`install_commands` in Kitchen's receipt).
- `kitchen install` checks Kitchen's Bun, the Host's Bun, Python (version, `venv`, root ownership) and, for the local Codex route, the Codex CLI before it writes anything, and writes the Bun, Python and Codex CLI it found into the declaration (`tools.bun`, `tools.python`, `tools.codex`). Each build runs its own copy of that Bun; the build's lock records its version and digest, and the Python behind the venv (`runtimePython`).
- `install-prerequisites.sh` installs the shared package helper and no longer ships tools. It first checks root-owned Bun and Python 3.12 with `venv` at `/usr/local/bin` or `/usr/bin`, which the helper runs as root, and offers to install a missing one.

**Host and components**

- The Host moved all Bundle Memory code into its `extensions/bundle-memory` extension. The Host's own code no longer names it. The admission check moved with it, so the Kitchen plugin now names `extensions/bundle-memory/scripts/preflight-bundle-memory.ts`. The check and its answers are unchanged.
- The operator's handling of a held Review write is now two Web UI routes of the extension, `GET /ext/bundle-memory/review-holds` and `POST /ext/bundle-memory/review-reconcile`. They need the Web UI with basic authentication, which this template leaves off.
- The recipe drops options the Host retired: the plain rollover settings, the proactive Review, the fixed directory names, the signed-thinking witness, the pilot itinerary and the Gap Review of core.
- Components: Host `9e8c99c9`, Agent Framework `db6fbc22` (0.37.2), Context Manager `a9fa7e9f` (0.30.1, with the compaction chain), Chronicle 0.8.1, OKFy `d657c0ee`. Membrane (0.10.4 with the failed-tool-output fix), Shell (slimmed) and Telegram are unchanged. Profile version 5.

## What was tested

On the build machine (Ubuntu 24.04 x86-64, without a systemd user manager), the archive above passed its own `SHA256SUMS`. Its `agent.bundle` gave the media commit above, and every input matched its pin, including the decoded `host.gz` and `okfy.gz` trees. Kitchen `6542025` rebuilt byte for byte from its commit. Its test suite, run with Node's test runner, passed except for ten tests that also fail before this change on that machine (systemd, Git policy and terminal tests). Run with `bun test` on Bun 1.4.4, the tests of the offline form, the bootstrap, the prerequisite offers and the terminal questions passed; the failures left are tests of the Node-only archive reader and of the Git form (which runs Kitchen on Node), tests that assume Node's own behaviour, and the same machine failures.

Kitchen on Bun ran end to end with this archive in a private mount namespace with empty `/usr/local` and `/opt` and no `node` anywhere, so nothing on the machine changed, downloading from GitHub, the npm registry and nodejs.org. The agent account used Ubuntu's `python3.12` 3.12.3 with `python3.12-venv`, and had passwordless `sudo`.

- `kitchen-bootstrap.sh` with no Bun: declined at a terminal, it refused and wrote nothing; without a terminal it printed `install-bun.sh`'s commands and refused; with the downloaded zip altered on the way, it refused with a checksum mismatch and installed nothing. Accepted, it installed Bun 1.4.4 from its GitHub release (SHA-256 checked), root-owned as `/usr/local/bin/bun` through `sudo`, and installed Kitchen with a launcher that runs it on that Bun.
- `install-prerequisites.sh` without a terminal and without Bun refused with the commands. With Bun and `--codex` at a terminal it found Bun and Python, installed the Codex CLI 0.177.4 with Bun through `sudo`, and installed the package helper.
- `kitchen install --tui` with the Claude binding showed every prerequisite as OK, fetched and paused for the shared packages. The package helper, run as root on the root-owned Bun, installed `okfy.gz` from Kitchen's printed command and built its venv from the machine's Python. Resumed, install passed plan, prepare and verify (`host.runtime` Bun 1.4.4) and recorded `tools.bun` and `tools.python`. With the build's Bun and the release's mock provider, the admission-only and full preflights passed, including OKFy's 12-tool handshake, and one mock turn completed with the build's `run.sh` command line. `kitchen verify` passed with 32 checks.
- With the Codex binding and the CLI removed, install offered it once the route was chosen, installed it with Bun through `sudo`, recorded its native executable as `tools.codex`, passed plan, prepare and verify and stopped at the Codex login, which needs a real login.
- With the Telegram connector enabled, install without a terminal refused, naming Node 24.14.0 at `/usr/local/bin/node` for that connector, with the nodejs.org commands. At a terminal it offered Node, downloaded and checked the nodejs.org archive, installed it root-owned through `sudo` and went on to the connector's bot token, which was not supplied.

With the previous Kitchen build of this release, which ran on Node, install also refused before writing a build with Bun 1.1.0 first on `PATH`, with no Bun, with no Python, with only Python 3.11, with Python 3.12 without `ensurepip`, with a `python3.12` the agent account owns, and with Codex 0.150.0; the package helper refused a Python that is not root's, Python 3.11 and Python 3.12 without `ensurepip`; a venv built again without any network interface was identical file for file; and Kitchen's own offer of Bun, Ubuntu's Python packages and the Codex CLI (per tool and declined) worked at a terminal. Kitchen's unit tests cover these refusals and offers on Bun.

The recipe, unchanged by this, was also loaded by the Host's recipe loader and the extension's validator for the Claude and Codex bindings and for both cache lengths.

Not run for real: the Python installation itself (`apt-get` would change the machine; unit tests cover it with a mocked command runner), a `sudo` password prompt, Debian and other systems, a CPU without AVX2 (`install-bun.sh` then takes Bun's baseline build), and the Git-based form, which runs Kitchen on Node. These checks also did not cover a service under a real systemd user manager, the terminal user interface (`kitchen chat`, attach) on the slimmed Host, an update from an rc.2 installation, a Memory Review with a real model, real provider login, model responses, optional Shell or Telegram connections (the slimmed Shell package was not started), newer Node, Bun, Python or Codex releases than the minimums, Python 3.13 or later (this release ships wheels for 3.12 only), or long-term memory behavior.
