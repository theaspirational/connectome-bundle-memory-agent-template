# Bundle Memory v0.1.0-rc.3 for Ubuntu 24.04 x86-64

One archive contains the prebuilt agent, Kitchen, the neutral memory seed and local installation tools. Download the named asset from the [rc.3 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.3). GitHub's automatic source archives do not include it.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 403978210 |
| SHA-256 | `16fd80829cdad21c6b738627b36cf2e91f06882c5143007df11c17ab60c3d5c5` |
| Media commit (bundle:main) | `b7a290391d698337f55ddbd97d912a06f49519e3` |
| Embedded template.yaml SHA-256 | `8834a8af618c7a27960d4d0de15e602628d4d65f0fe6b0f629639480a3a5ff9f` |
| Kitchen | `5287078886b4b6c2bb2ece193e1f182974fa8266` |
| Kitchen plugin (`bundle-memory.mjs`) | `eed503e5220ec7f6946cd00a60928188ba204659`, SHA-256 `b1ba2978ce649b7eadd50d419367211692f6a305127932c090f3d44ba8a29bbc` |
| Host | `9e8c99c9f7e45897febd5a7bdcc690b4d40ab326` |

The GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository are the Git-based form of this release.

## Verify and unpack

Compare the archive digest before extracting. Use Bash from the download directory with administrator help. Stop if any command fails. Use a new directory for the release.

```bash
file=connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz
printf '%s  %s\n' 16fd80829cdad21c6b738627b36cf2e91f06882c5143007df11c17ab60c3d5c5 "$file" | sha256sum -c -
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

For a new agent, continue at **Install the service** in the extracted README with the same shell and a dedicated Linux account with a systemd user session. The installer can pause for an administrator to install OKFy from local media. Resume with the generated declaration. Keep the default stable service mode, connect with `kitchen chat` and type `/detach` to leave the agent running.

To update an agent installed from the rc.2 archive, follow **Update from rc.2** in the extracted README. In short:

1. Back up the memory pack (with its `.git`) and the agent's data directory. Keep the rc.2 media.
2. Before the update, add `timeline` to the `types` list in the pack's `meta/extraction-plan.md`, keeping `Memory`, and commit that file. Without it, every Review fails to write its timeline page and credits nothing.
3. Before the update, delete `gap_core` from the declaration's `settings` if you set it. Kitchen refuses a setting the template no longer declares.
4. Update with `--plan-only` first, then apply.
5. After the update, rebuild the pack's OKFy index with the bundled OKFy (`okfy index`, then `okfy validate`). Its format is now `okfy-index@2`. Record any retrieval evals of the pack again, because they were measured on the old index.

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

**Host and components**

- The Host moved all Bundle Memory code into its `extensions/bundle-memory` extension. The Host's own code no longer names it. The admission check moved with it, so the Kitchen plugin now names `extensions/bundle-memory/scripts/preflight-bundle-memory.ts`. The check and its answers are unchanged.
- The operator's handling of a held Review write is now two Web UI routes of the extension, `GET /ext/bundle-memory/review-holds` and `POST /ext/bundle-memory/review-reconcile`. They need the Web UI with basic authentication, which this template leaves off.
- The recipe drops options the Host retired: the plain rollover settings, the proactive Review, the fixed directory names, the signed-thinking witness, the pilot itinerary and the Gap Review of core.
- Components: Host `9e8c99c9`, Agent Framework `db6fbc22` (0.37.2), Context Manager `a9fa7e9f` (0.30.1, with the compaction chain), Chronicle 0.8.1, OKFy `d657c0ee`. Membrane (0.10.4 with the failed-tool-output fix), Shell, Telegram, Node 24.14.0, Bun 1.4.4 and Codex 0.177.4 are unchanged. Profile version 5.

## What was tested

On the build machine (Ubuntu 24.04 x86-64, as root, without a systemd user manager), the archive above passed its own `SHA256SUMS`. Its `agent.bundle` gave the media commit above, and every input matched its pin, including the decoded `host.gz` and `okfy.gz` trees. A fresh pack from the seed got its own OKFy identity, and its DNA digest matched the template default. With the packaged Host, a mock provider and that pack, the admission-only preflight and the full preflight passed, including OKFy's 12-tool handshake. One mock turn completed. The recipe was also loaded by the Host's recipe loader and the extension's validator for the Claude and Codex bindings and for both cache lengths.

These checks did not cover Kitchen's installation, update or service steps, an update from an rc.2 installation, a Memory Review with a real model, real provider login, model responses, optional Shell or Telegram connections, the Git-based form, or long-term memory behavior.
