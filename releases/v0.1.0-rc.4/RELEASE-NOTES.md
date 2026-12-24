# Bundle Memory v0.1.0-rc.4 for Ubuntu 24.04 x86-64

> **Prerelease for testing.** Use a new agent or a copy of your data. Back up your agent before updating. See [the test results](#scope-of-verification).

The prebuilt Ubuntu archive contains the agent, Kitchen, the neutral memory seed and local installation tools. It runs on system Bun and Python. Building Kitchen from source still requires Node.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.4-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 34485076 |
| SHA-256 | `62499f19168c8f64faa355086c629bb95c7fcfeb73c8f2a6d8ab1970160758a7` |
| Media commit (bundle:main) | `3789bf7cc994178aad1b2641f6c9d8afd7eb816b` |
| Embedded template.yaml SHA-256 | `756e81102946436a0592f51004bfbee9de2259e4f928e4f18114e71fa24e1998` |
| Kitchen and its plugin | `a5f78a39a14dbae1f96e2e2d31acc24257a51d68`, the same executables as rc.3 |
| Host | `fb614bfa2b4e8451c99eceee3891e1a10beaac09` |
| Agent Framework 0.37.2 | `3e09d4015485a65becb76a5179c3a3cb2d5e7b71` |
| Context Manager 0.30.1 | `160e29f4e8e7e9d919526c40bafd94e26bf965a2` |
| OKFy 0.29.0 | `1b8362986bfc67f2277ab59cfc60e4df8793abbd` |

The GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository are the Git-based form of this release.

Agent Framework, Context Manager and OKFy keep the version numbers of rc.3 but have different content. Compare digests, not versions.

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
file=connectome-bundle-memory-v0.1.0-rc.4-ubuntu-24.04-x86_64.tar.gz
printf '%s  %s\n' 62499f19168c8f64faa355086c629bb95c7fcfeb73c8f2a6d8ab1970160758a7 "$file" | sha256sum -c -
```

Continue only if the result is OK.

```bash
base=/opt/connectome-bundle-memory-v0.1.0-rc.4
sudo mkdir -m 755 "$base"
sudo tar --no-same-owner -xzf "$file" -C "$base"
m="$base/connectome-bundle-memory"
(cd "$m" && sha256sum -c SHA256SUMS)
cat "$m/README.md"
```

## Install

For a new agent, follow **Prepare a fresh machine** and **Install as the agent account** in the extracted README. A package pause lets the administrator install the memory tools. Resume with your original declaration, then check the service and use `kitchen chat`. Leave with `/detach`.

## Upgrade from rc.3

Do not start rc.3 again on data that rc.4 has changed. The conversation after the upgrade exists only in the new data.

1. Wait until no turn and no Memory Review is running. Stop timers and every other writer, then stop the service.
2. Make a full cold copy: the memory pack with its `.git`, the agent's data directory with `sessions.json` and the Chronicle store, the declaration, login files and service settings. Check that the copy is readable.
3. Commit or remove uncommitted changes in the pack. A stray text file in `core/` stops the first confirmation of memory. A dot-named file such as `.DS_Store` is ignored.
4. In a Git-based or hand-kept declaration, set `gitPublication: true` and `nativeReview.compaction.enabled: true` in the `bundle-memory` config. **Without `gitPublication` the new Host silently keeps writing memory the old way.** The template in this release sets both.
5. For an install from the Ubuntu archive, follow **Update from v0.1.0-rc.3** in the extracted README. Preview the update with `--plan-only`, apply it, and check that the same conversation continues and the same core rules are active before you turn timers back on.

To go back, stop rc.4, set its data aside and start rc.3 on the cold copy.

## Changes since rc.3

**Memory is written as a whole.** Each Review plan becomes one Git commit, prepared in a temporary clone and switched on in one step. After an interruption the Host checks what happened and does not write the same plan twice. Notes are read from the committed branch, so the agent does not see an uncommitted edit.

**Fewer lost conversations.**
- The Host retries a failed or incomplete stretch after 24 hours, again after 24 hours and then every 7 days, at most four times a day. It does not retry once Git shows that notes from that stretch were already changed.
- A late Review reads omitted parts of long tool results by itself before it decides.
- A rejected plan gets up to two corrections for different reasons. A brief provider failure is retried within the same Review.
- A Review always gets the previous timeline record in full. If the model returns no record, the Host asks again and later restores it.
- An old gap no longer holds up ordinary Reviews.

**Smaller and better kept notes.** Idle Review splits a note over 8 KB into linked pages and checks that no line of the text is lost. It chooses which open timeline records to work on instead of always taking the oldest ten.

**Search.** Notes are ranked with BM25, and titles and descriptions count more. Search recognizes common Ukrainian word forms and apostrophe variants.

**Startup.** The Host does not begin an empty conversation when its store is missing and the pack already holds published memory. With exactly one intact store and a lost `sessions.json`, it selects that conversation again. `/session new` with Bundle Memory now explains that one pack supports one session and changes nothing.

**Cache on Claude.** The conversation, not only the tools and the system prompt, now carries cache markers. The model no longer sees the memory write tool on ordinary turns.

**Request size.** Review sizes on the Codex and Responses routes are no longer priced far above the provider's own count.

## Known limits

- One session per pack.
- Without Git, or with an older OKFy, there is no protection against writing the same plan twice after the conversation store is rolled back.
- While a late Review runs, another Review waits for it. Conversation continues.
- Git lock files left by a killed Git process still need the owner.
- Power loss was not tested.

## Scope of verification

Checks on this exact archive, in isolated Ubuntu 24.04 x86-64 systems with systemd and no network, with a scripted Gate model:

- **New install.** Terminal install, planned package pause, resume, start, a reply, a Memory Review that wrote one Timeline commit, `/detach`, local verification and a planned restart. The service then stayed up for 120 seconds with no unplanned restart.
- **Update from rc.3.** The commands in the archive's README, run on an rc.3 service that already had a conversation and a timeline page. The same conversation continued, the next Review added one Timeline commit, and local verification passed.

Checks on earlier builds of rc.4 with the same Host and the same packages:

- A clean install on KVM. In a second KVM run the Host was killed after a memory commit. One automatic restart followed, and the plan was not written twice.
- 554 Bundle Memory tests, and five tests against the real OKFy, passed.
- One long-lived agent completed its first Reviews on this Host with a real model. It used a hand-kept build, not this archive.

Not tested: restoring the rc.3 cold copy, power loss, the Git-based installation of this release, a real provider with this archive, and Shell or Telegram in this archive.
