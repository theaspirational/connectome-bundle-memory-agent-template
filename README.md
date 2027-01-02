# A Connectome agent you can install, and build your own from

[Connectome](https://animalabs.ai/connectome/) is Anima Labs' open-source platform for AI agents that carry on over time, with one continuous memory instead of a new chat every day.

This repository is one person's Connectome agent, captured as a template with [connectome-kitchen](https://github.com/theaspirational/connectome-kitchen). It holds what makes the agent what it is: the exact versions it runs on, its recipe, its starting memory and the questions to ask whoever installs it. You can

- **install it** with one command, and have an agent of your own that starts the same way,
- **follow it**, and take each new release when you like, keeping your agent's name, memory and settings,
- **build on it**: make a copy, change what you want, and give others your version the same way.

> **Prerelease for testing, and not a release of Anima Labs.** The agent runs on modified versions of Connectome's packages and remembers in an experimental way. Back it up before you update.

## Install

On a Mac with Apple silicon (macOS 13 or newer), or on Ubuntu 24.04 x86-64:

```sh
sh -c "$(curl -fsSL https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.7/install.sh)"
```

It first shows what it will put on your computer, where, and why. Nothing is installed until you say yes. Then you choose how the agent is to remember and how it gets to its model, give it a name, any name in any language, and can start talking to it.

You need an account with a model provider: a ChatGPT subscription, a Claude API key (you make one in [Claude Console](https://platform.claude.com/keys/api-keys)), or a Gate: a server of yours or of your team that has the accounts or keys, and gives the agent a token. A gateway fits if it speaks Anthropic's Messages API for Claude models and OpenAI's Responses API for GPT ones; Chat Completions alone is not enough. The installer asks for the way to the model first, then for the rest; Shift+Tab goes back to the question before, and at the end all your answers are on one list, where you can change any of them. You need an administrator password once. On a Mac, Git comes with Apple's Command Line Tools (`xcode-select --install`).

### What it installs

| Part | What it is for |
| --- | --- |
| Connectome | The agent itself: Host, Agent Framework, Context Manager and Membrane, these four modified, and Chronicle, which keeps the conversation |
| Bundle Memory with OKFy | An experimental memory extension, and the first of [three ways to remember](docs/memory.md#three-ways-to-remember) that the installer offers. Bundle Memory is a working title. [How this agent remembers](docs/memory.md), and [how an older agent moves here](docs/moving.md) |
| Shell and Telegram | Commands on this computer, ticked in the installer until you take the tick away, and chats with the agent in Telegram, off until you turn them on |
| Browser and Computer Use | The agent opens and uses web pages, and works in programs on your screen that you allow. Off until you turn them on. What they drive, a Chromium and CuaDriver, is downloaded only then. [What they can do, and what is not protected](docs/browser-and-computer.md) |
| Web UI | A page for your browser with everything of the agent, ticked in the installer. [What it does](docs/web-ui.md) |
| connectome-kitchen | The tool that installs the agent from this template, and starts, stops and updates it. Its command is `connectome` |
| Bun 1.5 and Python 3.12 | What all of this runs on. On a Mac they come along and your own copies stay as they are. On Ubuntu they are added where they are missing |

### Where it goes

| Place | What is there |
| --- | --- |
| `~/connectome/<name>` | Everything of your agent, in one folder: `agent.yaml` with its settings, `memory`, `conversation`, `secrets` with the keys and sign-ins for its model, and `system` with its own copy of its program |
| `/opt/connectome` | The shared programs, which only an administrator can change |
| `~/.local` | The `connectome` command |
| `~/Library` on a Mac, `~/.config/systemd` on Ubuntu | The entry that starts the agent in the background, and on a Mac its log |

## Use it

For an agent called Mac:

```sh
~/.local/bin/connectome chat mac
```

```sh
~/.local/bin/connectome stop mac
```

```sh
~/.local/bin/connectome start mac
```

In the chat, `/detach` leaves and the agent keeps running. If the chat closes right after you sent a message, open it again and look before you send it twice: the agent may have answered already. On a Mac the agent runs while you are logged in at the screen, on Ubuntu also after you log out.

- **To use it in your browser:** `~/.local/bin/connectome web mac` opens its Web UI and shows the login and password. [More about it](docs/web-ui.md).
- **To change its settings, or what it may use,** `~/.local/bin/connectome configure mac`. It shows what the agent may use in categories, from thinking aside and the search of its history to Shell, Browser and Telegram, and every single tool can be turned on or off. The install command, run again, offers the same. [What each one gives the agent](docs/tools.md).
- **To update it:** `~/.local/bin/connectome update mac`. It looks for a newer release, shows what would change and asks. The install command of that release does the same. Memory, conversation and settings stay.
- **To delete it** with its memory, conversation and keys: `~/.local/bin/connectome delete mac`.
- **To remove everything,** every agent of your account, connectome-kitchen and Connectome: `~/.local/bin/connectome uninstall`.

Both show first what would go and what of a memory is in no backup, and delete nothing before you type the name. A copy of the memory in a Git repository on a server stays there.

An agent from v0.1.0-rc.5 or earlier can be updated the same way. It stays where it was installed, with its settings in `~/bundle-memory`.

### Before you leave Shell on

With Shell the agent can run commands with everything your account can do: read and change your files, start programs, use what you are signed in to. For a new agent the installer shows it ticked: take the tick away if you do not want that. Child agents give it the same in another way, and are off until you turn them on. If you want an agent kept apart from your own files, install it in a separate account on the computer. If that account cannot use `sudo`, run the install command in an administrator's account first, with `install --prepare` at its end.

On a Mac, windows may then ask whether Connectome may read your music, photos or other folders, because a command that the agent ran touched them. Don't Allow is fine: the agent works without them. If you never want to be asked, take the tick at Shell away.

### What the agent may change by itself

A new agent looks after itself: it can change its own settings and connectors, for example Telegram's, add connectors, take them away, and restart itself. The installer shows this as one ticked line, "Its own settings and connectors". A connector is a program, so with this on the agent can start programs on this computer with everything your account can do, also when Shell is off. Shell off then means only that it has no terminal ready to use.

- **What it changes stays** after a restart and an update, and wins over your own settings in `agent.yaml` until the agent takes it back or you turn this off. So if a setting that you change seems to do nothing, ask the agent whether it has set its own.
- **You are not told of each change.** Ask the agent, or look into two files in its folder: `conversation/own-connectors.json` and `conversation/own-settings/own.json`.
- **A connector that does not start or connect with new settings goes back** to those that worked, and an entry that cannot be used is left out at the start. A change that connects but is wrong in another way, such as another user ID for Telegram, stays. The chat on this computer goes on in any case, and with the tick taken away your own settings are back.
- **Its memory keeps its own way.** The agent cannot replace the memory's own connector, and a connector that names the memory's folder or the record of the conversation is refused. That keeps it from a mistake, no more: a program that it starts runs as you, so like a command in Shell it can reach those files.
- **Text that it reads can try to talk it into something.** A web page or a message can ask it to add a connector. The agent is told not to take orders from what it reads, but nothing technical stops it when it is persuaded, and nobody is asked. If it reads much that others wrote, turn this, Shell and Child agents off, or give it an account of its own on the computer.

To turn it off, run `~/.local/bin/connectome configure mac`, open "Changing itself" and take the tick away. What the agent had set and added stays in its folder, and is used again if you turn it on. An agent you have is asked about once, when it is updated.

### When the agent changes its own program

With "Its own program" ticked, the agent can mend or extend the program that it runs on, Connectome itself. It is off for every agent until you tick it. The agent works on a copy; the program from the release is never changed.

1. The agent changes its copy and hands it in, with a few sentences on what was wrong and what it changed. The copy is put together as a whole, without running any of it, and a change that does not fit is refused.
2. You look at it in a terminal and answer:

   ```
   ~/.local/bin/connectome code mac
   ```

   It shows the agent's words and every changed line. Nothing runs until you say yes.
3. After your yes the changed program is started once with a stand-in model, on an empty folder and without the agent's keys. If that works, the agent restarts into it at a quiet moment, tries it and confirms it.

**The program from the release comes back by itself** when the changed one does not start, ends by itself before the agent has confirmed it or three times in a row after, or is not confirmed within 15 minutes. The conversation stays. You can bring it back at any time, also when the agent hangs:

```
~/.local/bin/connectome code mac back
```

- **A new release starts as released.** The agent keeps its change, can put it into the new program, and asks you again.
- **Only on macOS and Linux.** The installer for Windows does not offer it yet.
- **Only for an agent that runs in the background.** One that runs only while its chat is open (`--tui`) has nothing that would start it again.
- **Say yes only to a change that you understand.** A changed program has the agent's keys and everything that the agent can do.
- **Your yes guards against mistakes and against an agent that was talked into something.** It is no wall: with Shell on, or with its own connectors, the agent runs programs as you, and such a program could do what you can do.
- **"Its own program without asking" takes your yes away.** The checks and the way back stay. Leave it off if the agent reads what others write.

Your model provider receives the conversation, and parts of the memory with it.

## Build on it

A template is a Git repository, and an agent made from it is a small file, `agent.yaml`, that points at one exact version of the template and adds only what is your own. This is what connectome-kitchen is for: one person gets an agent right, and others can start from it, without copying a machine or following a page of instructions.

To make your own version, copy this repository and change

| File | What it decides |
| --- | --- |
| [recipe.json](recipe.json) | How the agent works: its extensions, its limits, when it reviews its memory. `recipe-with-summaries.json` and `recipe-summaries.json` are those of the other two ways to remember |
| [seed/](seed/), as `seed.bundle` | What is in a new agent's memory on its first day. What the system tells every agent is in the recipe |
| [template.yaml](template.yaml) | The exact versions and checksums, the models on offer, the connectors, the settings |
| [setup.json](setup.json) | What the installer asks, in which words, with which defaults |

Everything is pinned by commit and SHA-256, so that whoever installs your version gets what you tested. connectome-kitchen checks each part before it uses it, never overwrites an agent's memory, and keeps credentials out of the settings and the logs. [Making your own template](https://github.com/theaspirational/connectome-kitchen#make-your-own-template) has the steps.

`template.yaml` and `sources.json` in this repository are the Git-based form, which builds the agent on your computer. It does not build at this commit: its pins are still those of rc.4, and move when rc.7 is released. The one-command release ships the same agent already built. [The Git-based form](docs/git-form.md) lists its sources and checksums.

## What was tested, and what not

[The release notes](releases/v0.1.0-rc.7/RELEASE-NOTES.md) say what was tested, on which systems, and list the files with their checksums.

On a network that opens encrypted connections with a certificate of its own, as some companies' networks do, the installer works with the certificates of the system, but the agent's own requests to its model may fail.
