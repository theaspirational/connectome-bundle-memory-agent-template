> **Prerelease for testing.** Back up your agent before updating.

One release for both systems, installed with one command (see the [README](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.5/README.md#install-v010-rc5-on-a-mac-or-on-ubuntu)). The agent is the one of rc.4: the same Host, Agent Framework, Context Manager, OKFy, seed and recipe. New is what runs around it.

- **macOS.** The agent runs in the background as a launchd agent with the checks it has under systemd: the launch check before every start, one process per agent, no secrets in the service file. `kitchen update`, Shell, Telegram and the Git backup work there too.
- **One command.** `install.sh` finds out which system it is on, takes that system's archive, checks it against the SHA-256 written into the script, and installs or updates. Other systems are refused by name.
- **Shell and Telegram** are the same packages, byte for byte, on both systems.
- **Going back.** `kitchen update --to` an earlier release works when an earlier Kitchen version had prepared it. rc.4 refused that.
- **Claude by API key** is a route of its own (`claude-api`), beside the subscription token.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `connectome-bundle-memory-v0.1.0-rc.5-macos-arm64.tar.gz` | 32586109 | `8bb017fcbee2667b2dacf9ca93d9466c8923b77c986aa9d08d63b746481099c2` |
| `connectome-bundle-memory-v0.1.0-rc.5-ubuntu-24.04-x86_64.tar.gz` | 34387525 | `e1bbcd74d322dcc3b7c2e35fdd12852f1197f6dc0eff20088742d2ab591dab76` |
| `install.sh` | 10779 | `e58e919bd8e26faa1746a0dfb54720f58fe8286171d938afb2121379016feb16` |

| Verification | macOS | Ubuntu |
|---|---|---|
| Media commit (`COMMIT`, bundle:main) | `f58aaff58712baf8b5a01b5d1e85e9b6a7040854` | `24f9fcd1b253b306070a5919b2ea485c7c8f8665` |
| Embedded template.yaml SHA-256 | `8d03927124b8f4fa6ac157a4ce344fbe27c11faface12424fd9e43b075bc0b1b` | `52e257a3f966558487dbb86c3eb2205b96eb8835395c032705615ad146d6ba96` |

Kitchen is commit `942b33564d218964f538b077fb3c575647761d70` and Telegram `592ca2109eed6d2fc952c4d9541b89d7f6e71df5`, on both systems. Each archive's `RELEASE.json` names the rest.

## Update

Run `install.sh` again: it shows what would change and asks. From rc.4 nothing else is needed. From rc.3, first read [the rc.4 notes](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.5/releases/v0.1.0-rc.4/RELEASE-NOTES.md#upgrade-from-rc3): rc.4 and newer store memory in a way that rc.3 cannot read. An update that is cut off can be run again. If the new agent does not stay up, Kitchen stops it and says so; the archive's README has the way back.

## What differs on a Mac

- The agent runs while its account is logged in at the Mac's screen, and not while the Mac sleeps. After a restart it starts at the login.
- `launchctl bootout` and a logout do not end background commands that Shell started. `kitchen remove` and an update do.
- An agent that keeps failing is started again every ten seconds, without systemd's limit.

## Scope of verification

A test installs the release with the one command on clean GitHub machines with macOS 26, macOS 15 and Ubuntu 24.04 (there over the published rc.4), with a stand-in for the model. It covers chat, a command through Shell, a killed agent, a changed release that must not start, updates that are cut off or fail, the way back, an update that succeeds with memory and conversation kept, removal, and a terminal agent that becomes a service. Telegram's private storage and uploads are tested on macOS, and its package starts there. A conversation through a real Telegram bot on a Mac, and a login after a restart of the Mac, were not tested.
