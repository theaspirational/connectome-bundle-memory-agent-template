# Connectome agent v0.1.0-rc.7 for macOS (Apple silicon) and Ubuntu 24.04 x86-64

> **Prerelease for testing, and not a release of Anima Labs.** Back up your agent before updating.

This release is about how the agent remembers: when it sorts a conversation into its memory, what it may read and change while it does that, and what it says if something goes wrong. The installation is that of rc.6. Install it with one command, as in the [README](../../README.md#install).

## What is new

- **You choose how a new agent remembers.** With Bundle Memory, as until now and with Enter. With Bundle Memory and the autobiographical strategy together: the same notes, with layered summaries of the older conversation in place of the timeline. Or with the autobiographical strategy alone. Both together are not recommended: they use a very large number of tokens, and the installer warns of it. The choice is made once, at the installation. An agent you have keeps Bundle Memory. [The three ways, and what they cost](../../docs/memory.md#three-ways-to-remember).
- **You wait less for its memory.** When 60% of the conversation size you chose is used, the agent begins to sort the conversation into its memory in the background, and goes on answering. A message waits for that only when little more than one long reply still fits: from 135616 of the usual 160000 tokens. In rc.6 it waited at 70%, every time. With a small size, below about 65000, the two points lie close together, and a message can wait a little earlier than in rc.6.
- **The conversation goes on word for word** after such a review: the next window opens with the timeline entry and the last turns.
- **A review reads as much as it needs.** It no longer has a fixed number of searches, pages or rounds. When its room runs out, it sums up what it concluded and goes on.
- **It can change one line of a page** instead of writing the page anew, and a reply that cannot be used is answered with the exact page, field and reason.
- **One unusable page no longer costs the rest.** The other pages of a review are written, and that page's text waits on the timeline page for the next idle time.
- **Idle time is used in two steps.** First the agent records the conversation, then it tidies its notes. If the tidying fails, the record stays, and the tidying is tried again.
- **The timeline is in the agent's own words**, in the first person and only with what it knew then.
- **Facts with an end date are checked.** A page whose `expires` date has passed is put before the agent when it is idle.
- **Search finds more word forms**, in Ukrainian above all, and the agent and its reviews now search in the same way.
- **Search results can be read.** Each has the note's title and its text around the match, in whole words, with `…` where the note goes on. Until now it could hold nothing but the page's technical fields, cut in the middle of a word: the search read its budget of tokens as a number of characters.
- **Search results say how fresh they are**: when the note was last checked, and until when it holds, where the note says so.
- **It can open one section of a long note** instead of the whole of it.
- **A late review can bring a note up to date.** When a missed stretch of conversation says otherwise than a note, the agent compares when each became so. If the stretch is later, it adds what changed right after the older statement, with the date. It used to leave the note as it was, sometimes for good. Nothing is taken away then: the next idle time makes one statement of the two.
- **The agent knows which search to use when.** Its timeline tool is called `memory--timeline`, beside its other memory tools, and serves what happened between two dates. Its text filter is called `contains`, since it looks for exactly that text. `memory--search` with type `timeline` serves what happened at a time it does not know, and with `from` and `to` it looks by words among the records of those dates only. Each says when to use the other, and a search that finds nothing says to try the language the notes are written in.
- **The memory tools say what they do.** They are `memory--search`, `memory--read` and `memory--overview`, no longer `memory--okfy_query`, `memory--okfy_show` and `memory--okfy_overview`. An agent you have still sees the old names in its older conversation, and a call by them is answered. Its own rules in `core/` name the old tools unless you changed them. The new tools say which old name was theirs, and you can ask the agent to change the names in its rules.
- **The chat says when a message waits** for a Memory Review.
- **A conversation too long for one request** is read in parts and then remembered, where it used to be left unreviewed.
- **A review that was written counts.** What was reviewed is read from the memory's own history, so an interruption no longer costs a second review. If you put back an older copy of the memory, the agent reviews again what that copy lacks, and goes on.
- **`/session new` starts with a clean memory of its own**, in a folder beside the first one. The old conversation and its memory stay, and `/session switch` brings them back. The new memory has no backup until you set one.
- **An older agent can move here** with its conversation: [how](../../docs/moving.md).
- **No separate process stands by for the memory's search.** It starts when it is needed, so a crash of it cannot leave the agent without its memory tools.
- **A message that waited for a review is answered after a restart** too.
- **A late review uses the agent's own model** if you named no other, or if the one you named cannot be used.
- **With an OpenAI model the recipe says `cacheTtl: "30m"`**, which is how long OpenAI keeps a cached conversation by itself. Claude stays at `5m`, or `1h` if you chose it, and the value follows the model when you change it.
- **The recipe is shorter.** `v1PressureStartPercent` (60) is where a review begins in the background. Where a message waits, and the room that a review keeps for its own searches and reply, the Host computes from `contextBudgetTokens` and `maxTokens`.
- **Long results of tools are bounded together.** One result was cut at 24000 characters. Now all results of one round take at most about 100000 characters (`maxMessageTokens: 25000`), so one round cannot fill the conversation.
- **What is cut from a long result is no longer lost** when the agent has the shell. The whole result stays in a file that only your account can read, under `conversation/tool-results/` in the agent's folder. The agent can read the rest with a command. Past 200 MB the oldest files go.
- **A long review keeps more of what it concluded** when it sums itself up: up to 16000 tokens, where it was 2000.
- **The workspace module can be turned on** in your own copy of the recipe, with `true`: the agent then has file tools over two folders of its own, `workspace/input` and `workspace/output`. Kitchen takes no other folders there. The recipe of the release leaves it off.
- **An update that was cut off can be finished.** If the terminal closed while the new release was starting, the agent ran but could stay down after the next reboot. Running the installer again, or `kitchen start`, sets that right.
- **An agent can be deleted without a trace.** `kitchen delete NAME` deletes one agent with its memory, conversation, keys and background service. `kitchen uninstall` deletes every agent of your account, kitchen and Connectome. Both show first what would go, what stays, and what of a memory is in no backup, and ask you to type the name. A copy of the memory on a server is not touched. Until now you had to stop the agent and delete its folder yourself.
- **A ChatGPT subscription needs no Codex CLI.** The installer shows a page and a code, and the agent renews its sign-in itself. Until now the Codex CLI had to be there, and an update of yours could keep the agent from starting. An agent you have stays signed in. Your own Codex CLI and its sign-in are not touched.
- **The installer's usual answers follow the name you give.** The memory's history is written by `<name> agent`, with the address `<name>@agent.noreply`, and the model thinks with `medium` effort. An agent you have keeps its own settings.
- **Telegram can be turned on or off after the installation.** Run the install command again and answer yes to its question about settings. Until now that stopped with `E_SECRETS` once the agent was installed. The keys that stay are not asked for again, and the token of a connector that is turned off is deleted.
- **The agent can look after itself.** It can change its own settings and those of its connectors, add connectors and use them at once, take them away, and restart itself. All of it stays after a restart and an update. A connector that does not come up with new settings goes back to those that worked. The installer shows this as one ticked line, "Its own settings and connectors". It is on for a new agent. **It means that the agent can start programs on this computer with everything your account can do, also when Shell is off.** [What it may and may not do](../../README.md#what-the-agent-may-change-by-itself).
- **The agent can change its own program, if you let it.** With "Its own program" ticked it works on a copy of Connectome, and `connectome code NAME` shows you each change and asks. A changed program that does not work gives way to the one from the release by itself, and `connectome code NAME back` brings that back at any time. It is off. [How it works](../../README.md#when-the-agent-changes-its-own-program).
- **Telegram: files, reactions and "typing".** The agent can send you a file, up to 20 MB, and react to a message, and Telegram shows that it is typing while it works on an answer. The files that it sends from a command lie in `conversation/telegram-files/` in the agent's folder.
- **You choose what the agent may use.** The installer has two lists of boxes, one for the tools and, after it, one for the connectors. A tool that needs another one waits for it. For a new agent Shell, Files, Web pages, Code, Subagents, Reminders, History search, "Its own settings and connectors" and the Web UI are ticked, and Enter takes them. An agent you have keeps what it has. [What each box gives the agent](../../docs/tools.md).
- **A page for your browser.** With Web UI ticked, the installer shows the address, a login and a password, and opens the page. `kitchen web NAME` shows them again. The page is the Host's whole Web UI, listens on this computer only. For an agent you have it is off until you turn it on. Its buttons can hide or take back messages and change settings: [what that does to the memory](../../docs/web-ui.md).
- **A browser and Computer Use.** Two new boxes among the connectors, both off, also for an agent you have. With Browser the agent opens and uses web pages, in a Chromium of its own or in your Google Chrome. With Computer Use it works in programs on your screen, and asks you about each one first. What they drive is downloaded only when you tick them. [What they can do, and what is not protected](../../docs/browser-and-computer.md).
- **For trying out:** the setting `review_reasoning: on` lets a review keep the model's own reasoning between its rounds. It is off.
- **For trying out:** the setting `facts` keeps values that change, such as a contact, a plan or a deadline, as dated rows, one page for each subject. The search then says which value holds now, and `memory--facts` answers what held on a day. It is off, and then nothing changes for the agent. Turning it on takes [a few commands](../../docs/memory.md#facts-for-trying-out). No live model has worked with it yet.
- **Also for trying out:** the setting `rules`, over `facts`: dated events, rules in `prolog` blocks on pages by topic that say what follows from them (what is late, how much in all), and reminders at the time a rule gives, told once and after quiet hours. `memory--rules` answers questions and lists the reminders to come. Off unless you turn it on, and there with Bundle Memory alone. [How to turn it on](../../docs/memory.md#rules-over-facts).

## What changes for an agent you have

- **Nothing to do for most.** Its memory, conversation, name and settings stay. The new instructions for its memory come with the release. Its own rules in `dna` are not touched.
- **One question.** The update asks whether the agent may change its own settings and connectors, and says what that means. Until you say yes it is off. Your answer is kept, and you can change it with the install command.
- **Its next reviews start at other moments**: in the background from 60%, and before an answer only when little more than one long reply still fits.
- **A review before a full window** writes the timeline and rules only. Facts for topic notes wait on its timeline page, and the agent files them when it is idle.
- **Its rule about searching stays as it was.** An update never writes into the memory of an agent you have, so its `core/memory/recall.md` still says to search the timeline with type `timeline` for what happened in a period. The new descriptions of the tools say what serves what. To have the rule right as well, ask the agent to change it, or copy the text of [the new page](../../seed/core/memory/recall.md) into its own and commit it.
- **Your own edits.** A `core/` page that you change and commit becomes the agent's in its next window. What you have staged in Git stays staged.
- **New timeline pages** of such a review have `pressure` in their name, where they had `full`. Old pages keep their names and are read as before.
- **Your own copy of the recipe.** `maxReadCalls`, `maxRounds`, `maxCompactions` and `v1IdleReview.maxShowChars` are no longer read, and the log says so at the start. Compaction is on unless you turn it off. A larger `maxTokens` makes a message wait earlier. With 60% as the start it must stay below 35% of `contextBudgetTokens`.
- **The way back after `/session new`.** rc.6 does not start while a conversation with a memory of its own is selected. Switch to the first one before you go back, and do not switch to a newer one there: rc.6 would open it over the first memory.
- **The way back.** Once rc.7 has written to the memory or the conversation, rc.6 may not be able to read them. Stop the agent and copy its folder first if you may want to go back. If you turned `facts` on, turn it off and let one Review end before that.

## Files

The digests are added when the release is built.

## Scope of verification

Added when the release is built and tested.
