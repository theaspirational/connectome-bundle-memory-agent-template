# Bundle Memory v0.1.0-rc.3 for Ubuntu 24.04 x86-64

> **Prerelease for testing.** We tested Ubuntu 24.04 x86-64 on KVM and observed instability under QEMU TCG. Use a new agent or a copy of your data. Back up your agent before updating. See [the test results](#scope-of-verification).

The prebuilt Ubuntu archive contains the agent, Kitchen, the neutral memory seed and local installation tools. It runs on system Bun and Python. Building Kitchen from source still requires Node.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.3-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 34082231 |
| SHA-256 | `d00440f260edf724f46b95c6749a7b3b8d79f2c444161bab746e8f53d9f1626c` |
| Media commit (bundle:main) | `776a8546c38ed96e628936354a9b8a946bb2ae23` |
| Embedded template.yaml SHA-256 | `00f1a3d2b0d8c5521c8d222462d088f729b607b7d23403036c4657462cccb411` |
| Kitchen | `978b135f3f01d56cf391410766a7bb689b0663c4`, CLI SHA-256 `d42ce719b84e28ebe3b2d440419a312d3dde948382ccac51e2ead87d2da7ba3e` |
| Kitchen plugin (`bundle-memory.mjs`) | `978b135f3f01d56cf391410766a7bb689b0663c4`, SHA-256 `4f9eb5931e8155383bb269314cf1fadd41fbe1f06a90b72db0b630bf5d6c13ab` |
| Agent Framework 0.37.2 | `b6095cf6eeb08af73b976b5e7b86922b4f34f7f5` |
| Host | `0ff7bc285e352197783a6d6be3c02e7c797fa46d` |

The GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository are the Git-based form of this release.

**Kitchen source correction.** The two Kitchen branch labels in the archive’s `RELEASE.json` still say `main`. Use [`bundle-memory`](https://github.com/theaspirational/connectome-kitchen/tree/bundle-memory) for Kitchen and its plugin at the exact commit above. The commit, tree and executable checksums are unchanged. Keep `bundle:main` for installation. It refers to the branch inside `agent.bundle`.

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

For an existing stable service, follow **Update from rc.2** in that README. Stop all writers and back up your data, including the pack's Git history. Keep your pack. Add `timeline` to the types in `meta/extraction-plan.md` and commit the file. Remove the retired `gap_core` setting from the declaration if present. Check the update plan and rebuild the index with the new OKFy. Foreground and Git installs need separate migration plans.

## Changes since rc.2

- After a confirmed send, ending the turn with `skip_reply` can still allow Memory Review. When the reply opens a channel, the agent checks the opening notice against the delivery record. A new message still makes Review wait.
- Terminal chat waits for the service socket during startup. If chat fails, check whether the service is running and whether your message was answered before you try again.
- Idle Review can ask the model to search for existing notes and reconsider a plan once before any write. The original read and round limits still apply. If you customize the prompt, the text for this correction also uses `corrections.late` and `corrections.lateWhy.plan-search-required`.
- Each successful Review writes a timeline page in `notes/timeline/`. The agent can use it when the conversation window moves. Search explicitly for type `timeline` to look back through these summaries.
- Ordinary Review prioritizes rules in core. A late Gap Review can leave a suggested rule for Idle Review. Idle Review can organize topic pages and process outstanding timeline entries. It can run after two quiet hours, at most once a day on that schedule.
- Kitchen checks the pack for the timeline type before the new profile starts. Both optional connectors use system Bun in `/usr/local/bin` or `/usr/bin`.
- Bun, Python and the optional Codex CLI come from the machine. The archive includes prebuilt wheels for OKFy and its dependencies.

## Scope of verification

**Ubuntu 24.04 x86-64 on KVM.** We tested the archive above with Bun 1.5.0 and a simulated model provider. We used two separate virtual machines on one physical host.

- **Fresh install without Node.js.** The first `prepare` after the package pause succeeded. Kitchen started the service and passed `verify --local`. Both launches passed all 24 startup checks, including Host admission. Chat and `/detach` worked before and after a planned service restart.
- **Upgrade from rc.2.** We added the `timeline` type, kept the old Node.js installation and backed up the previous tools. The plan, update and local verification passed. The session, the original 7,921 bytes of history, the pack identity, DNA and core files were preserved. Both chat sessions closed normally.

In each VM, 25 observations over 120 seconds after the last disconnect showed the same service PID and zero automatic restarts. We did not test rollback, a bare-metal installation or long-term stability.

**Instability under QEMU software emulation (TCG).** In a separate fresh install, the first `prepare` after the package pause stopped with `E_CHECK` and `preflight-child-failed`. The service stayed inactive. The receipt does not distinguish a signal from a nonzero exit. One manual resume with the same archive and declaration succeeded. The cause remains unknown. Preserve the receipt and investigate any refusal before retrying. Keep all admission checks enabled.

Earlier builds had intermittent client and service crashes under emulation. One local verification also crashed. This release limits a Baseline JIT workaround to the prebuilt chat client on the specific TCG CPU model and Bun binary we tested. The service and local verification keep their normal settings. If chat closes unexpectedly, reconnect and check your conversation before sending the same request again.

Separate offline tests confirmed that Shell preserved session state and returned Unicode text with both supported Bun paths. Telegram refused to start without configuration. These tests did not use a live Telegram account or a live model provider.
