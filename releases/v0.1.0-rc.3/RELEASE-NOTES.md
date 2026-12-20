# Bundle Memory v0.1.0-rc.3 for Ubuntu 24.04 x86-64

> **Unpublished test build.** Download links are reserved for the proposed release. Try this version with a new agent or a copy of your data. Back up your existing agent before you update. See [the test results](#scope-of-verification).

The private Ubuntu archive contains the agent, Kitchen, the neutral memory seed and local installation tools. It runs on system Bun and Python. Building Kitchen from source still requires Node.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 34082231 |
| SHA-256 | `d00440f260edf724f46b95c6749a7b3b8d79f2c444161bab746e8f53d9f1626c` |
| Media commit (bundle:main) | `776a8546c38ed96e628936354a9b8a946bb2ae23` |
| Embedded template.yaml SHA-256 | `00f1a3d2b0d8c5521c8d222462d088f729b607b7d23403036c4657462cccb411` |
| Kitchen | `978b135f3f01d56cf391410766a7bb689b0663c4` (local commit), CLI SHA-256 `d42ce719b84e28ebe3b2d440419a312d3dde948382ccac51e2ead87d2da7ba3e` |
| Kitchen plugin (`bundle-memory.mjs`) | `978b135f3f01d56cf391410766a7bb689b0663c4`, SHA-256 `4f9eb5931e8155383bb269314cf1fadd41fbe1f06a90b72db0b630bf5d6c13ab` |
| Agent Framework 0.37.2 | `b6095cf6eeb08af73b976b5e7b86922b4f34f7f5` |
| Host | `0ff7bc285e352197783a6d6be3c02e7c797fa46d` |

The proposed GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository are the Git-based form of this release.

## Prerequisites

The administrator checks system tools before installing the package helper. Review the proposed commands before approving any downloads. For an offline install, prepare these tools first.

| Tool | Minimum version | Needed for | Install from |
|---|---|---|---|
| Bun | 1.5.0 | Kitchen, Host, terminal chat, the package helper, Shell and Telegram | [bun.com](https://bun.com) |
| Python | 3.12 (CPython 3.12.x, with `venv`) | OKFy, the memory tools: the package helper builds their venv from the wheels in `okfy.gz`, offline | Ubuntu 24.04: `sudo apt install python3.12 python3.12-venv` ([python.org](https://www.python.org/downloads/) elsewhere) |
| Codex CLI (`@openai/codex`) | 0.177.4 | Only the local Codex subscription route. Claude and Gate do not use it | [github.com/openai/codex](https://github.com/openai/codex), for example `npm install -g @openai/codex` |

Use Ubuntu 24.04 x86-64 with a systemd user session, Git, sudo, loginctl, GNU tar, gzip, coreutils and flock. The package helper uses root-owned Bun and Python from `/usr/local/bin` or `/usr/bin`.

## Verify and unpack

Compare the archive digest before extracting. Use Bash from the download directory with administrator help. Stop if any command fails. Use a new directory for the release.

```bash
file=connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz
printf '%s  %s\n' d00440f260edf724f46b95c6749a7b3b8d79f2c444161bab746e8f53d9f1626c "$file" | sha256sum -c -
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

For a new agent, follow **Prepare this machine** and **Install the service** in the extracted README. A package pause lets the administrator install the memory tools. Resume with your original declaration, then check the service and use `kitchen chat`. Leave with `/detach`.

For an existing stable service follow **Update from rc.2** in that README. Stop all writers and back up your data, including the pack's Git history. Keep your pack. Add `timeline` to the types in `meta/extraction-plan.md` and commit the file. Remove the retired `gap_core` setting from the declaration if present. Check the update plan and rebuild the index with the new OKFy. Foreground and Git installs need separate migration plans.

## Changes since rc.2

- After a confirmed send, ending the turn with `skip_reply` can still allow Memory Review. When the reply opens a channel, the agent checks the opening notice against the delivery record. A new message still makes Review wait.
- Terminal chat waits for the service socket during startup. If chat fails, check whether the service is running and whether your message was answered before you try again.
- A specific internal status after an explicit send no longer blocks scheduled Review. Pending human messages and uncertain deliveries still need attention.
- Idle Review can ask the model to search for existing notes and reconsider a plan once before any write. The original read and round limits still apply. If you customize the prompt, the text for this correction also uses `corrections.late` and `corrections.lateWhy.plan-search-required`.
- Each successful Review writes a timeline page in `notes/timeline/`. The agent can use it when the conversation window moves. Search explicitly for type `timeline` to look back through these summaries.
- Ordinary Review prioritizes rules in core. A late Gap Review can leave a suggested rule for Idle Review. Idle Review can organize topic pages and process outstanding timeline entries. It can run after two quiet hours, at most once a day on that schedule.
- Kitchen checks the pack for the timeline type before the new profile starts. Both optional connectors use system Bun in `/usr/local/bin` or `/usr/bin`.
- Bun, Python and the optional Codex CLI come from the machine. The archive includes prebuilt wheels for OKFy and its dependencies.

## Scope of verification

**Installation issue under QEMU software emulation (TCG).** On a clean Ubuntu guest without Node, the first attempt to resume after the package pause stopped during `prepare`. Kitchen reported `E_CHECK` and `preflight-child-failed` and left the service inactive. The receipt cannot distinguish a nonzero exit from a signal. We saved the receipt and resumed once with the same archive and declaration. The service started and `verify --local` succeeded. Investigate any refusal before retrying. Keep the admission checks enabled.

After recovery, the service passed all 24 startup checks on both launches. Three terminal sessions closed with `/detach`. We used a simulated provider and observed each of the two test replies once. After a planned restart and the last disconnect, the same service process stayed up for 120 seconds with zero automatic restarts. This run does not explain the first refusal or establish long-term stability.

**Known risk under emulation.** Earlier builds with Bun 1.5.0 had intermittent chat failures and one crash during local verification. Earlier service crashes remain unexplained. The prebuilt chat client now disables Baseline JIT only for the tested Linux x86-64 CPU model and Bun binary. This change does not apply to the service or to local verification. If chat closes unexpectedly, reconnect and check the conversation before sending a request again.

In separate offline tests with each supported system Bun path, Shell preserved session state and returned Unicode text. Telegram refused to start without configuration. These tests did not use a live Telegram account or a live model provider.

This is a prerelease for testing with a new agent or a copy of your data. Back up your agent before any update. Do not rely on this build for unattended work.
