# What the agent may use

The installer asks with two lists of boxes, first the tools and then the connectors. What belongs to the memory, Facts by date and Rules over facts, has a short list of its own right after you choose Bundle Memory. Up and down move, Space ticks, Enter goes on, and the row you stand on is explained. A tool that works only with another one is dim until you tick that one, and goes off with it.

For a new agent the boxes marked "on" are ticked already, and Enter alone takes them. An installation that nobody answers, with `--answers`, takes only what its file names, and beside that reminders and the search of its history. To change a choice later, run the install command again: it starts from what the agent has now. An update keeps what you chose, turns nothing on by itself, and names what is new. Only about "Its own settings and connectors" it asks, once, an agent that never had that choice.

## Tools

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Shell | Commands on this computer | on | [Before you leave Shell on](../README.md#before-you-leave-shell-on) |
| Files | One folder, `conversation/files` in its own folder, to keep files in, read, change and search | on | With these tools it reaches nothing else, but for its own settings where you let it change those. Pictures there can be looked at |
| Web pages | Opens an address and reads the page as text | on | Not a search engine, and it clicks nothing: that is the Browser, among the connectors. A page can hold words that try to steer the agent |
| Code | A short script that calls its other tools many times in one step | on | No files, network or programs: only the tools that it has anyway |
| Subagents | Helpers with a task and a conversation of their own | on | They search and read the memory and never write it. Each uses your model's limits |
| Quiet chats | Stops listening to a chat for a while. A copy of the agent reads what comes in there and reports | off | The copy posts nothing. Each look costs about one message |
| Chat rules | Which messages of a chat wake it, sleep, and the sign that it is writing | off | Without it every message that a connector brings wakes it |
| Outage notes | One line in the chat when it cannot answer | off | |
| Lessons | A second list of short rules with tags and a score | off | Not reviewed, and apart from its memory, which does the same work |
| Lesson recall | Fitting lessons before each answer | off | Up to two more requests to the model for every message. Needs Lessons |
| Instructions file | The text of `conversation/files/AGENTS.md` with every message | off | There is no such file at first: write it, or tell the agent to. Not part of the memory. Needs Files |
| Child agents | Starts and stops other agents from recipes, its own or from a web address | off | The same as Shell: a recipe can start any program with everything your account can do, and a child can reach the files of the memory. Text that the agent reads could talk it into that |
| Reminders | Reminders, and a look every four hours | on | |
| History search | Old messages word for word | on | |
| Facts by date | Values that change, as dated rows in its memory, and a search that says which one holds | off | [Facts](memory.md#facts-for-trying-out). Asked right after the memory, and only where Bundle Memory is its whole memory |
| Rules over facts | What follows from the facts and from what happened, and reminders that it works out | off | [Rules over facts](memory.md#rules-over-facts). Needs Facts by date |
| Its own settings and connectors | Changes both and restarts itself | on | [What the agent may change by itself](../README.md#what-the-agent-may-change-by-itself) |
| Its own program | Changes a copy of Connectome itself and, after your yes, runs on it | off | [When the agent changes its own program](../README.md#when-the-agent-changes-its-own-program). Needs Files or Shell to edit the copy |
| Its own program without asking | The same, and nobody is asked | off | Up to five times a day. You see a change only afterwards. Needs Its own program |

## Connectors

| Box | What the agent gets | New agent | Good to know |
| --- | --- | --- | --- |
| Telegram | A private chat with you through your own bot | off | Needs a bot token and your numeric ID |
| Web UI | A page in your browser | on | [What it does](web-ui.md) |
| Browser | A web browser of its own, to open, read and use pages in, with a window that you can watch | off | [The browser and Computer Use](browser-and-computer.md). You choose the browser: a separate Chromium, or your Google Chrome |
| Computer Use | Sees and works in the windows of programs that you allow | off | [The browser and Computer Use](browser-and-computer.md). It asks you about each program first |
| Identity | A key to prove who it is at Connectome services | off | Needs an invitation from whoever runs the identity server |

Always there: this chat, the memory with its search, a clock, a place to think and to write a private note, and the choice to say nothing.

## Subagents and copies beside the memory

The memory belongs to one agent. Only its conversation is reviewed and only its Reviews write notes. What a helper found gets into the memory through what it reports to the agent, not from the helper's own conversation.

- **A helper** (`subagent--spawn`) starts with the prompt and the task that the agent gives it, and with nothing of the conversation.
- **A fork** (`subagent--fork`) is a copy of the agent at that moment, with the same rules and the same conversation. It goes its own way, reports and ends.
- **A reader** (Quiet chats) is a fork as well, for one look into a chat that the agent does not want to be disturbed by. It has only the tools for its report.

None of them stops at the end of its room. Old results of tools are left out first, then the older messages become one summary, and the task stays word for word. That begins at the agent's own soft limit (`context_soft_limit`, see [memory.md](memory.md)), and no request goes past its hard limit. A fork starts with the agent's conversation, so where that is nearly as long already, it goes on until just under the hard limit. Until then its requests begin exactly like the agent's, and the provider can take that part from its cache.

## What is not on the list

- **A conversation of its own for each channel** (`conversations` in a recipe). The Host can give every channel a copy of the agent that forgets the others and ends when the channel is quiet for some hours. What is said to such a copy would never reach the memory, and Agent Framework is to drop this way of working. Here all channels are one conversation, and the agent knows where each message came from.
- **A voice** (`ttsRelay`) needs a speech server of your own and its key. A recipe of your own can have it.
- **Leaving idle channels** (`subscriptionGc`) is made for Discord, which has no connector here. A recipe of your own can have it.
- **Updating itself** (`selfUpdate`): connectome-kitchen updates the agent, with its memory and a way back.
