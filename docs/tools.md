# What the agent may use

The installer shows everything that the agent can have in eight categories: six are built into Connectome, and two are separate programs that it uses. Shell, for one, is such a program. Enter on "Go on with these" takes what is there, and Enter on a category opens it. Inside, up and down move, Space ticks a box, and Enter or the left arrow leads back. The row you stand on is explained. What works only with another box is dim until you tick that one, and goes off with it.

**Every single tool can be turned off.** The last row of a category, "Advanced", lists all its tools by the names that the agent has for them. A tool that is off is not shown to the agent, to its helpers or its copies, and a call of it is refused. A few say "always on" and why: without them the memory or a helper's report does not work. New agents have every single tool of what is ticked.

Facts by date and Rules over facts are asked about right after you choose Bundle Memory. In the list they are under "Memory and history", with what you answered, and there you can change them later.

For a new agent the boxes marked "on" are ticked already, and Enter alone takes them. An installation that nobody answers, with `--answers`, takes only what its file names, and beside that reminders and the search of its history. To change a choice later, for an agent called Mac:

```sh
~/.local/bin/connectome configure mac
```

It opens the same categories with what the agent has now, asks about nothing else unless you want that, and shows what changes before the agent restarts for a moment. The install command, run again, offers the same. In an answers file the tools that are off are one line, `settings.tools_off`, with commas between their names, or `none`. An update keeps what you chose, turns nothing on by itself, and names what is new. Only about "Its own settings and connectors" it asks, once, an agent that never had that choice.

## The boxes

### Built into Connectome

**Thinking and replies**

No boxes: each of its tools can be turned off [by itself](#every-single-tool).

**Memory and history**

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| History search | Old messages word for word | on | |
| Facts by date | Values that change, as dated rows in its memory, and a search that says which one holds | off | [Facts](memory.md#facts-for-trying-out). Asked right after the memory, and only where Bundle Memory is its whole memory |
| Rules over facts | What follows from the facts and from what happened, and reminders that it works out | off | [Rules over facts](memory.md#rules-over-facts). Needs Facts by date |
| Lessons | A second list of short rules with tags and a score | off | Not reviewed, and apart from its memory, which does the same work |
| Lesson recall | Fitting lessons before each answer | off | Up to two more requests to the model for every message. Needs Lessons |
| Instructions file | The text of `conversation/files/AGENTS.md` with every message | off | There is no such file at first: write it, or tell the agent to. Not part of the memory. Needs Files |

**Files, web and code**

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Files | One folder, `conversation/files` in its own folder, to keep files in, read, change and search | on | With these tools it reaches nothing else, but for its own settings where you let it change those. Pictures there can be looked at |
| Web pages | Opens an address and reads the page as text | on | Not a search engine, and it clicks nothing: that is the Browser. A page can hold words that try to steer the agent |
| Code | A short script that calls its other tools many times in one step | on | No files, network or programs: only the tools that it has anyway |

**Helpers**

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Subagents | Helpers with a task and a conversation of their own | on | They search and read the memory and never write it. Each uses your model's limits |
| Child agents | Starts and stops other agents from recipes, its own or from a web address | off | The same as Shell: a recipe can start any program with everything your account can do, and a child can reach the files of the memory. Text that the agent reads could talk it into that |

**Chats and wake-ups**

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Web UI | A page in your browser | on | [What it does](web-ui.md) |
| Reminders | Reminders, and a look every four hours | on | |
| Chat rules | Which messages of a chat wake it, sleep, and the sign that it is writing | off | Without it every message that a connector brings wakes it |
| Quiet chats | Stops listening to a chat for a while. A copy of the agent reads what comes in there and reports | off | The copy posts nothing. Each look costs about one message |
| Outage notes | One line in the chat when it cannot answer | off | |

**Changing itself**

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Its own settings and connectors | Changes both and restarts itself | on | [What the agent may change by itself](../README.md#what-the-agent-may-change-by-itself) |
| Its own program | Changes a copy of Connectome itself and, after your yes, runs on it | off | [When the agent changes its own program](../README.md#when-the-agent-changes-its-own-program). Needs Files or Shell to edit the copy |
| Its own program without asking | The same, and nobody is asked | off | Up to five times a day. You see a change only afterwards. Needs Its own program |
| Identity | A key to prove who it is at Connectome services | off | Needs an invitation from whoever runs the identity server |

### Separate programs

**This computer**

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Shell | Commands on this computer | on | [Before you leave Shell on](../README.md#before-you-leave-shell-on) |
| Browser | A web browser of its own, to open, read and use pages in, with a window that you can watch | off | [The browser and Computer Use](browser-and-computer.md). You choose the browser: a separate Chromium, or your Google Chrome |
| Computer Use | Sees and works in the windows of programs that you allow | off | [The browser and Computer Use](browser-and-computer.md). It asks you about each program first |

**Other chats**

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Telegram | A private chat with you through your own bot | off | Needs a bot token and your numeric ID |

Always there: this chat, the memory with its search, a clock, a place to think and to write a private note, and the choice to say nothing. The clock, the two places to write and the choice to say nothing can be turned off as single tools.

## Subagents and copies beside the memory

The memory belongs to one agent. Only its conversation is reviewed and only its Reviews write notes. What a helper found gets into the memory through what it reports to the agent, not from the helper's own conversation.

- **A helper** (`subagent--spawn`) starts with the prompt and the task that the agent gives it, and with nothing of the conversation.
- **A fork** (`subagent--fork`) is a copy of the agent at that moment, with the same rules and the same conversation. It goes its own way, reports and ends.
- **A reader** (Quiet chats) is a fork as well, for one look into a chat that the agent does not want to be disturbed by. It has only the tools for its report.

None of them stops at the end of its room. Old results of tools are left out first, then the older messages become one summary, and the task stays word for word. That begins at the agent's own soft limit (`context_soft_limit`, see [memory.md](memory.md)), and no request goes past its hard limit. A fork starts with the agent's conversation, so where that is nearly as long already, it goes on until just under the hard limit. Until then its requests begin exactly like the agent's, and the provider can take that part from its cache.

## Every single tool

What "Advanced" shows, for each category.

<!-- every tool: begin -->

### Thinking and replies

**Every agent has these:**

- `think`: a note to itself before it goes on, which nobody is sent
- `journal`: a longer private note, which stays in its conversation
- `skip_reply`: ends its turn without an answer
- `drafts`: looks through what it wrote and could not send, and sends it
- `time--now`: the time, to the second

### Memory and history

**Every agent has these:**

- `memory--search`: searches its notes. Always on: its memory is of no use to it without this.
- `memory--read`: reads a note. Always on: its memory is of no use to it without this.
- `memory--timeline`: what happened in a period. Always on: its memory tells it to look there.
- `memory--overview`: the list of its notes

**History search:**

- `history--search`: finds old messages by words
- `history--extract`: reads the messages of a day or a chat
- `history--overview`: what a stretch of time was about
- `history--stats`: how many messages each chat has

**Facts by date:**

- `memory--facts`: the values of a fact with their dates. Goes with its box.

**Rules over facts:**

- `memory--rules`: what follows from the facts. Goes with its box.

**Lessons:**

- `lessons--create`: adds a lesson
- `lessons--query`: finds lessons by words or tags
- `lessons--list`: all its lessons
- `lessons--update`: changes a lesson
- `lessons--deprecate`: marks a lesson as no longer true
- `lessons--boost`: trusts a lesson more
- `lessons--demote`: trusts a lesson less

### Files, web and code

**Files:**

- `workspace--read`: reads a file
- `workspace--write`: makes a file, or writes it anew
- `workspace--edit`: changes a part of a file
- `workspace--edit_many`: several changes at once, all or none
- `workspace--delete`: deletes a file
- `workspace--ls`: what is in a folder
- `workspace--glob`: finds files by their names
- `workspace--grep`: finds words in its files
- `read_image`: looks at a picture in its folder
- `workspace--read_image`: the same, for models that want it so
- `save_recent_image`: keeps a picture from the chat as a file
- `fetch_reference`: gets a file that a connector only named
- `workspace--status`: what is changed and not on the disk yet
- `workspace--materialize`: writes its changes to the disk
- `workspace--sync`: takes in what you changed on the disk

**Web pages:**

- `fetch--fetch`: reads a web page. Goes with its box.

**Code:**

- `code_execution`: runs a small script that calls its tools. Goes with its box.

### Helpers

**Subagents:**

- `subagent--spawn`: starts a helper with a task
- `subagent--fork`: starts a copy of itself with the same conversation
- `subagent--return`: a helper hands back what it found. Always on: without this a helper cannot hand back what it found.
- `subagent--list`: its helpers
- `subagent--peek`: looks at what a helper is doing
- `subagent--message`: tells a helper something
- `subagent--stop`: stops a helper
- `subagent--resume`: goes on with a helper that was cut off
- `subagent--adopt`: takes over a helper whose own caller ended
- `subagent--concurrency`: how many helpers work at once
- `subagent--hud`: shows it a line about its helpers all the time

**Child agents:**

- `fleet--launch`: starts an agent from a recipe
- `fleet--list`: the agents that it started
- `fleet--status`: how one of them is
- `fleet--send`: writes to one of them
- `fleet--command`: gives one of them a command such as /status
- `fleet--peek`: looks at what one of them is doing
- `fleet--await`: waits until they are done
- `fleet--relay`: passes on what one of them said to another
- `fleet--restart`: starts one of them again
- `fleet--kill`: stops one of them

### Chats and wake-ups

**Every agent has these:**

- `channel_list`: the chats that it has
- `channel_publish`: writes into another chat than the one it is in
- `channel_open`: starts to follow a chat
- `channel_close`: stops following a chat
- `channel_decline`: stays out of a chat that it was called into

**Reminders:**

- `heartbeat--reminder_add`: sets a reminder
- `heartbeat--reminder_list`: its reminders
- `heartbeat--reminder_cancel`: takes a reminder back
- `heartbeat--heartbeat_configure`: how often it looks around by itself
- `heartbeat--heartbeat_status`: when it does that next
- `heartbeat--heartbeat_trigger`: does that now

**Chat rules:**

- `channel-mode--set_channel_mode`: whether a chat wakes it with every message or only when it is named
- `sleep`: nothing wakes it for a while
- `wake`: ends that early
- `activity--show_in`: shows in a chat that it is writing
- `activity--hide_in`: no longer shows that
- `wake_add_rule`: adds a rule for what wakes it
- `wake_remove_rule`: takes a rule away
- `wake_accept_suggestions`: takes the rules that a connector suggests
- `wake_decline`: leaves those out
- `gate_status`: its rules, and how often each counted
- `event_tags`: what a rule can go by
- `suppression_stats`: how much its rules kept from it

**Chat rules and Files:**

- `dump_suppressed`: writes what its rules kept from it into a file

**Quiet chats:**

- `tune_out`: stops listening to a chat for a while
- `focus`: listens to one chat alone for a while
- `deliver_summary`: the copy that reads a quiet chat reports with it. Always on: without this the copy that reads a quiet chat cannot report.
- `cancel_tuneout`: that copy has it listen again. Always on: without this the copy cannot call it when something cannot wait.
- `note_disposition`: that copy notes how to treat a sender
- `speak_in_channel`: that copy writes into the chat, where it is allowed to

**Web UI:**

- `observers--get`: who else may look at its page
- `observers--grant`: lets somebody look at its page
- `observers--revoke`: takes that back

### Changing itself

**Every agent has these:**

- `agent_settings`: how much it carries and how hard it thinks, at once
- `settings--own`: its settings that count from the next start
- `about--versions`: which Connectome it runs on
- `toolsets--open`: opens its drawer of rarely used tools. Always on: its rarely used tools are reached through this.
- `toolsets--act`: uses a tool from there. Always on: its rarely used tools are reached through this.
- `toolsets--look`: what is in there. Always on: its rarely used tools are reached through this.
- `toolsets--close`: closes it. Always on: its rarely used tools are reached through this.

**Its own settings and connectors:**

- `mcpl-admin--mcpl_list`: its connectors
- `mcpl-admin--mcpl_deploy`: adds or changes a connector
- `mcpl-admin--mcpl_restart`: starts a connector again
- `mcpl-admin--mcpl_unload`: takes a connector away
- `lifecycle--restart`: starts itself again, for what counts only then

**Its own program:**

- `own-code--change`: changes a copy of its own program. Goes with its box.

**Identity:**

- `identity--status`: who it is at such a server
- `identity--request`: uses a service as itself
- `identity--accept_invite`: takes an invitation

### This computer

**Shell, on a Mac and on Ubuntu:**

- `shell--runCommand`: runs a command and gives back what it said
- `shell--launch`: starts a program that goes on running
- `shell--tailLogs`: the last lines of such a program
- `shell--searchLogs`: finds words in them
- `shell--sendInput`: types into it
- `shell--sendSignal`: interrupts it
- `shell--listSessions`: which of them run
- `shell--killSession`: ends one of them

**Shell, on Windows:**

- `powershell--run`: runs a command and gives back what it said. Goes with its box.

**Browser:**

- `browser--navigate`: opens an address
- `browser--back`: goes back a page
- `browser--snapshot`: reads the page
- `browser--find`: finds words in the page
- `browser--screenshot`: looks at the page as a picture
- `browser--click`: clicks
- `browser--type`: types into a field
- `browser--fill_form`: fills in several fields
- `browser--press_key`: presses a key
- `browser--select_option`: picks from a list
- `browser--hover`: holds the mouse over something
- `browser--drag`: drags something
- `browser--wait_for`: waits for the page
- `browser--upload`: gives a page a file from its folder
- `browser--dialog`: answers a question of the page
- `browser--tabs`: its tabs
- `browser--close`: closes the browser

**Computer Use:**

- `computer--apps`: the programs on this computer. Goes with its box.
- `computer--open`: starts to work in one of them. Goes with its box.
- `computer--use`: sees its window, clicks and types. Goes with its box.

### Other chats

**Telegram:**

- `telegram--send_message`: sends a message with buttons or its own format
- `telegram--reply_message`: answers one certain message
- `telegram--edit_message`: changes a message that it sent
- `telegram--set_buttons`: puts buttons under a message
- `telegram--add_reaction`: reacts with an emoji
- `telegram--remove_reaction`: takes that back
- `telegram--fetch_media`: gets a picture or a file that you sent
- `telegram--send_document`: sends a file
- `telegram--list_topics`: the topics of the chat

<!-- every tool: end -->

## What is not on the list

- **A conversation of its own for each channel** (`conversations` in a recipe). The Host can give every channel a copy of the agent that forgets the others and ends when the channel is quiet for some hours. What is said to such a copy would never reach the memory, and Agent Framework is to drop this way of working. Here all channels are one conversation, and the agent knows where each message came from.
- **A voice** (`ttsRelay`) needs a speech server of your own and its key. A recipe of your own can have it.
- **Leaving idle channels** (`subscriptionGc`) is made for Discord, which has no connector here. A recipe of your own can have it.
- **Updating itself** (`selfUpdate`): connectome-kitchen updates the agent, with its memory and a way back.
