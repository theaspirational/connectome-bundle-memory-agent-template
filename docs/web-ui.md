# The Web UI

The agent has a page for your browser, off until you turn it on. It is the Host's own Web UI, whole: the conversation, what the agent is doing, its context, its memory's work, its connectors, its cost and its settings. Whoever has its password can do everything with the agent that you can, and through its connectors run programs as you on this computer, so it is for people who know what its buttons do.

## Turn it on and open it

Tick **Web UI** in the installer. For an agent you have, run the install command again, say yes to going through the questions, and tick it there. The installer makes a password, waits until the page answers, shows the way in and offers to open it:

```
Web UI:    http://127.0.0.1:7340
Login:     admin
Password:  xxxxx-xxxxx-xxxxx-xxxxx
```

To see this again, for an agent called Mac:

```sh
~/.local/bin/kitchen web mac
```

If you are at that computer over SSH, the page opens on yours after this command, which the installer shows with its address filled in. Leave it open while you use the page:

```sh
ssh -L 7340:127.0.0.1:7340 you@that-computer
```

To turn it off, take the tick away in the same way. The password goes with it, and turning it on again makes a new one.

## Settings

They are in `agent.yaml` in the agent's folder. After a change, run the install command again and go through the questions.

| Setting | What it is |
| --- | --- |
| `web` | `on` or `off` |
| `web_port` | The port, from 1024 to 65535. The installer writes 7340 there, or the next one that is free, so each agent has its own |
| `web_host` | Where the page listens. `127.0.0.1`, this computer only, unless you write another one |

The password is beside the agent's other keys in the file under `secrets`, as `WEBUI_PASSWORD`. To have one of your own, for an agent called Mac:

1. Stop the agent: `~/.local/bin/kitchen stop mac`
2. Write the password there. It has 8 characters or more, only letters, digits, spaces and hyphens, and is no word from the agent's settings, like its name.
3. Delete the copies of the old one: `rm ~/connectome/mac/system/program/mac/builds/*/secrets.env`
4. Start the agent, which makes that file anew: `~/.local/bin/kitchen start mac`

An update keeps it. If you give the keys by `--secrets-fd`, add a `WEBUI_PASSWORD` to them yourself.

If another program has the port when the agent starts, the agent runs without its page, and `kitchen web` says so. Once the port is free, the page comes up within half a minute.

## What its buttons do to the memory

- **Suppress** hides messages from the agent. If its memory has not taken them in yet, it never will.
- **Rollback** takes the conversation back. The memory stays as it is, with what it learned from the messages that are gone.
- **Settings** can make the conversation larger, and the agent then sorts it into its memory that much later, or not before you run out of the model's room. What you set on the page stays after a restart and wins over `agent.yaml`, unless the model or the waiting messages have no room for it.
- **`/quit`** stops the agent until you run `kitchen start`.
- **Connectors.** What you add or change there under the name of a connector that the agent has replaces that one whole, with its keys and settings. One called `memory` keeps the agent from its next start, and another can. Take it out of `conversation/mcpl-servers.json` then.

The agent's own tool for giving out read-only keys to its page is closed, so that nothing it reads can easily talk it into that. An agent with Shell, or with connectors that it added itself, runs programs as you, and so can still reach the password and the page.

## Who can reach it

- **The network.** With `web_host: 0.0.0.0` everyone who can reach the computer can reach the page. The password and the conversation then travel unencrypted. For access from elsewhere use the `ssh` command above, or put a proxy with HTTPS in front of the page.
- **Other accounts of the same computer** can reach the page too, and need the password. While the agent is stopped or runs without its page, one of them could listen on its port and be given the password by your browser. `kitchen web` sends the password only to the agent itself. If it says that another program has the port and you have signed in there since, turn the Web UI off and on again for a new password.
- **Other web pages** that you have open cannot connect to it. But the browser loads pictures that messages link to from where they are, so their owner can see that you looked.
- **Two agents in one browser** share the browser's cookies, since these do not tell ports apart. If one asks you to sign in again after you opened the other, do that, or open the second in another browser profile.
