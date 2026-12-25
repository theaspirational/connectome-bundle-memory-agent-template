# Connectome agent v0.1.0-rc.6 for macOS (Apple silicon) and Ubuntu 24.04 x86-64

> **Prerelease for testing, and not a release of Anima Labs.** Back up your agent before updating.

The agent is the one of rc.5: the same Host, Agent Framework, Context Manager, OKFy and starting memory. This release is about the first time you meet it: what the install says, what it asks, where things go, and what you do next. Install it with one command, as in the [README](../../README.md#install).

## What is new

- **The install says what it is.** A Connectome agent, set up from a template by connectome-kitchen. Before anything is downloaded it lists the parts, what each is for, and where they go. Bundle Memory is named as what it is: a working title for an experimental memory extension that aims to cost fewer tokens.
- **Questions in plain words.** Any name in any language. Shell and Telegram are boxes to tick, with what they allow. The conversation size explains itself, and a size that cannot work is refused with the smallest that does.
- **One folder per agent**, `~/connectome/<name>`: its settings, its memory as a Git repository you can open, its conversation, its keys, and its own copy of its program. To delete a stopped agent, delete the folder.
- **It ends in the chat**, with the commands for later, each on its own line: `kitchen chat`, `kitchen stop`, `kitchen start`. An agent is named by its folder's name, and with one agent you can leave the name out.
- **macOS names the agent.** Its permission windows and Login Items say Connectome, not "bun" or "env", and an answer you gave stays after an update.
- **Settings can be changed later.** Turning Shell or Telegram on for an agent that was set up without them failed in rc.5. Run the install command again to do it.
- **Node's own settings in your shell** (`NODE_EXTRA_CA_CERTS`, `NODE_OPTIONS` and others) no longer stop the install.
- **The archives** are now called `connectome-agent-…`.

A new agent's memory begins with one more note, `core/identity/name.md`, with the name you gave it, so that it knows what it is called.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `connectome-agent-v0.1.0-rc.6-macos-arm64.tar.gz` | 32602968 | `74d38853719d1fb1c56cd11acfc55f84b74b2da746506e94de5a4523bb4c782b` |
| `connectome-agent-v0.1.0-rc.6-ubuntu-24.04-x86_64.tar.gz` | 34404275 | `a102e9b41f1976a964aa9b6fdbea3510bc3d5e6c00aa6616f30f6dbb3aeb07a7` |
| `install.sh` | 20344 | `9594cb33337a73db44756095cf360ed257f171abb454402b4cdceddab6216dca` |

| Verification | macOS | Ubuntu |
|---|---|---|
| Media commit (`COMMIT`, bundle:main) | `7a00a9dbe532f1e1ca78c3d8a5ee3821e9bcf281` | `42ed073a05def44dad1868d983bb0008387c4ab4` |
| Embedded template.yaml SHA-256 | `e755271fc6e9539cf4195b90aa41d7de60690ac481d5c753db7fb8108ec514c2` | `d91519091f1fda0a0efd52388abf4df89abc33c13150733d34b82bc3069a8d03` |

connectome-kitchen is commit `0e678ee8449dd79df5838790eeb3f8b6cfaf6a12` and Telegram `592ca2109eed6d2fc952c4d9541b89d7f6e71df5`, on both systems. Each archive's `RELEASE.json` names the rest.

## Update

Run the new `install.sh`: it shows what would change and asks. Memory, conversation and settings stay, and so does the place where the agent lives: an agent from rc.5 or earlier is not moved to the new folder. It gets a link in `~/connectome`, so that the short commands find it. From rc.3, first read [the rc.4 notes](../v0.1.0-rc.4/RELEASE-NOTES.md#upgrade-from-rc3).

On a Mac, macOS may ask once more for a permission you answered before, now under the name Connectome.

## Scope of verification

A test installs the release with the one command on clean GitHub machines with macOS 26, macOS 15 and Ubuntu 24.04, once as a new person and once over the published rc.5, with a stand-in for the model. It covers the chat that the install offers, the one folder, the short commands, Shell turned on later, the macOS window when a command asks for the music library, a killed agent, a changed release that must not start, updates that are cut off or fail, the way back, an update from rc.5 with memory and conversation kept, and removal.

Not tested: signing in with a real ChatGPT account, a network whose proxy replaces certificates, a conversation through a real Telegram bot on a Mac, and a login after a restart of the Mac.
