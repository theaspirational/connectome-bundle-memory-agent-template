> **Prerelease for testing, and not a release of Anima Labs.** Back up your agent before updating.

This release is about the first time you meet the agent: what the install says, what it asks, where things go, and what you do next. It also fixes two faults of the agent itself. Context Manager, OKFy and the starting memory are those of rc.5. Install it with one command, as in the [README](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.6/README.md#install).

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

## What is fixed in the agent

- **No red alert on the third message.** The Host asked a second model to name the session, and the memory extension refused that request with `bundle-request-dna-missing`. The session is now named from its own messages. Nothing was lost before, and routine alerts are now plain lines.
- **A Memory Review starts after a reply that went to Telegram or another channel.** The framework's own delivery receipt was taken for a message the agent had not read, so the review before the model's cache runs out never began. A new message or a failed delivery still holds it, and the log says once why it waits.
- **No false notice** to the agent that its reply in the terminal had no channel to go to.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `connectome-agent-v0.1.0-rc.6-macos-arm64.tar.gz` | 32603325 | `8d94cbe5415a786f627e34d7b151f0bcbec8d52731f90916f5a2166532143781` |
| `connectome-agent-v0.1.0-rc.6-ubuntu-24.04-x86_64.tar.gz` | 34212721 | `d01bf12719cdef1e359c0a83bb4317b89603f75096974bb818ea3f9d775659c8` |
| `install.sh` | 20344 | `73f04e6cd1f30c66d58bf9b97bba6746d1a8c507c1adca1b4396d6d5800bdd81` |

| Verification | macOS | Ubuntu |
|---|---|---|
| Media commit (`COMMIT`, bundle:main) | `bdc14378427152123e97393873d4b1d4cd0c955b` | `10144fa9968aa74a2b73d0e3a04fc2a673763ba3` |
| Embedded template.yaml SHA-256 | `0c6f242161be23dcd11472ba1a8770473c845bf027b9a279f5da16b3d7bae57e` | `9999c300e34d60b0f81d1ff9671e1b931cf6e1bb095c7de63ddb31fbee4a515a` |

The Host is commit `8fc10cba4450ce48c4d0968fe16343669e2f595f` and Agent Framework `83cb4be3958384b2a0bf4f4e4f45fa38fca13746`, on both systems. connectome-kitchen is commit `494e529d7e89bbb362e3267b99fd617824cab95c` and Telegram `592ca2109eed6d2fc952c4d9541b89d7f6e71df5`, on both systems. Each archive's `RELEASE.json` names the rest.

## Update

Run the new `install.sh`: it shows what would change and asks. Memory, conversation and settings stay, and so does the place where the agent lives: an agent from rc.5 or earlier is not moved to the new folder. It gets a link in `~/connectome`, so that the short commands find it. From rc.3, first read [the rc.4 notes](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.6/releases/v0.1.0-rc.4/RELEASE-NOTES.md#upgrade-from-rc3).

On a Mac, macOS may ask once more for a permission you answered before, now under the name Connectome.

## Scope of verification

A test installs the release with the one command on clean GitHub machines with macOS 26, macOS 15 and Ubuntu 24.04, once as a new person and once over the published rc.5, with a stand-in for the model. The test covers the chat that the install offers, the one folder, the short commands, Shell turned on later, the macOS window when a command asks for the music library, a killed agent, a changed release that must not start, updates that are cut off or fail, the way back, an update from rc.5 with memory and conversation kept, and removal.

The two fixes were tested in the Host's own tests, with a stand-in for the model and for the channel, and the alert also side by side in installed agents of both versions.

Not tested: signing in with a real ChatGPT account, a network whose proxy replaces certificates, a conversation, or a review after it, through a real Telegram bot, and a login after a restart of the Mac.
