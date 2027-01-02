# How this agent remembers

Bundle Memory is the working title of an experimental memory extension for Connectome. The strategy that Connectome uses by default, the autobiographical one, condenses a long conversation into summaries, then summaries of those, over several levels, and each level costs tokens to write. Bundle Memory tries to spend fewer: now and then the agent reviews a stretch of the conversation once and sorts what matters into short Markdown notes, which it can look up later. That is an aim and an experiment, not a measured result.

The notes are a folder with a Git history: `memory` in the agent's folder, for example `~/connectome/mac/memory`. Open it with any editor. An agent from v0.1.0-rc.5 or earlier has it in `~/.local/share/connectome-state/<name>/pack`.

## Three ways to remember

The installer asks first how the agent is to remember. Enter takes Bundle Memory. The rest of this page is about that, and says where the second way differs.

| Answer | What the agent keeps | What the model gets, in this order |
| --- | --- | --- |
| Bundle Memory | Notes by subject, and a timeline page for each stretch of conversation | The system's text, `core/`, the last timeline entry, the newest conversation |
| Bundle Memory with Autobiographical | The same notes. What happened is kept in summaries, and no timeline is written | The system's text, `core/`, the summaries, the newest conversation |
| Autobiographical alone | Summaries, in the conversation. No notes, no memory folder | A short system prompt, the summaries, the newest conversation |

- **Both together are not recommended.** They use a very large number of tokens, because each memory writes its own record of the same conversation. The installer warns of it above the question.
- **You choose once.** An agent stays as it was installed, and an update never asks. An agent from before the question has Bundle Memory. For another way, install another agent beside it.
- **What it costs.** A stand-in for a model was given the same conversation three times, 16 long answers with small limits, and the tokens sent to the model were counted at the price of an uncached one: 192000 for Bundle Memory, 341000 for Autobiographical alone, 496000 for both together. A real model and larger limits will give other figures. Summaries are requests of their own, and with both ways together a change of a core rule makes the next request pay for the summaries anew.
- **With both together** the soft limit is where the agent sorts the conversation into notes and folds the older part into summaries. The search of the timeline, `memory--timeline`, the handoff between windows and the settings `facts` and `rules` are not there. What was said word for word is found with the search of its history. There is no list of pages for Idle Review: the agent looks for what needs tidying itself.
- **With Autobiographical alone** there is one number for the size of the conversation, 160000 tokens unless you change it. There is nothing to back up with `connectome remote`. The agent's name and its first rules are in its system prompt, in the recipe.

## Organize your own notes

Edit the pack of your installed agent. The [starter tree](../seed/) is a reference. connectome-kitchen gives each new pack its own identity.

| Location | Use |
| --- | --- |
| `core/` | Short rules that should affect the next action. Host includes them in context. A new agent has one page there, with its name |
| [notes/](../seed/notes/) | Searchable evidence, project details, history and decisions |
| `notes/timeline/` | One page per reviewed stretch of conversation, written by the Host after each Memory Review |
| [meta/](../seed/meta/) and [protocols/](../seed/protocols/) | Bundle configuration, generated records and OKFy guidance |
| `dna/` | Your own fixed instructions, which no Review changes. They come first in every request. A new agent has none. A change that you commit is used from the agent's next window on |

What the memory itself needs the model to know is not in these files, so that no edit of yours can take it away: when to look things up, that an old approval permits nothing new, whom not to tell what, where to answer, and what core is. That text is in the recipe, as `prompts.corePreamble` in [recipe.json](../recipe.json) and [recipe-with-summaries.json](../recipe-with-summaries.json). It stands over core in every request and comes with each release.

### Who gave a rule

Under each rule in core stands one line in brackets:

```markdown
Push to `next`, never to `main`. Run the checks locally.
[said Ada 2026-12-31 · why: a release went out untested · only: project Harbor · recheck]
```

- **Who and when:** `said` and the name of the person or agent that wrote it, `own lesson` for a conclusion of the agent's own, or `source unknown`.
- **Why**, in a few words, and **only**, where the rule is not for everything.
- **How long:** `recheck` is the usual one, `until` and a date or an event for a rule that ends, `permanent` only where the person said so.

Idle Review goes through the rules that say `recheck`. What a person said changes only on newer words of that person. An own lesson that is over a week old and that nothing has confirmed since moves to a topic note. Where it cannot tell whether your rule still holds, the rule stays, the work goes on, and the agent asks you with its other questions when it writes to you anyway.

The agent is told to keep going while you are away: to choose where a detail is open and say what it chose, and to leave only a step that you forbade, or one that nobody allowed and that cannot be undone, costs money or reaches other people. No lesson of its own may hold up work that you allowed. And when its conversation is cut after a Review, it takes up work that it can go on with by itself, an open detail or not. All this is an instruction to the model: the Host does not check yet whether a name or a date is right. Rules from before get their line as Idle Review comes to them.

Choose your own topics and folders. A single file such as `notes/travel.md` works, as does a hierarchy such as `notes/projects/atlas/decisions/api.md`. Start each path component with a lowercase ASCII letter or digit. For pages the agent can write, use lowercase ASCII letters and digits, with single hyphens between words. Avoid underscores, repeated hyphens and trailing hyphens. Use Markdown with a lowercase `.md` extension. Titles and text can use your language.

For example, after adding `Decision` to the type list, the API note could contain

```markdown
---
type: Decision
title: Atlas API
description: Why Atlas uses GraphQL for the dashboard
---
The dashboard needs different fields on each screen. The project team chose GraphQL on 14 December 2026.
```

The default is `Memory`. The list in [meta/extraction-plan.md](../seed/meta/extraction-plan.md) also holds `timeline`, the type of the Host's timeline pages. To add a type, keep `Memory` and `timeline` in the YAML list, for example `types: [Memory, timeline, Decision, Runbook]`. Host can list up to 32 unique type names in Review guidance. Use names matching `[A-Za-z][A-Za-z0-9_-]{0,63}`. Direct updates preserve the existing type. A folder is enough if you only need to group related notes.

The ordinary agent searches and reads under `notes/`. A page elsewhere can appear in the standalone OKFy index and remain invisible to the agent. Ordinary Memory Review prioritizes rules that change the next action. Keep the cue, action, completion check and exceptions together in the most specific `core/` file. The line under the rule says who gave it and why. What else is worth keeping of it goes to its timeline entry, and Idle Review files that in a topic note. Reserve `notes/` for independently useful material. For example, an acknowledgment can leave a handoff pending until delivery is verified.

Aim for 8 KB or less per topic (`maxNoteBytes: 8192` in [recipe.json](../recipe.json)). Split larger pages by subject and link them. Existing long notes can shrink gradually. Late Gap Review does not grow a page past that size either.

## The two limits of the conversation

Two numbers size the conversation, both in tokens, and everything else follows from them:

- **The soft limit** (`context_soft_limit`, 160000 for a new agent) is where the agent starts sorting the conversation into its memory. Forks and subagents that work long sum up their older messages from the same size.
- **The hard limit** (`context_hard_limit`, 272000) is what no request to the model goes past, its reply included. OpenAI counts a request over 272000 tokens at a higher price.

What the model itself takes comes with the template, beside its models (`limits` in [template.yaml](../template.yaml)), and connectome-kitchen puts it into the recipe, also when you change the model. Those of the ChatGPT models are the `max_context_window` of the Codex client's own list, and those of Claude are from Anthropic's documentation, both read on 30 December 2026. A hard limit over it is lowered to it, and the soft one in proportion. For a model that is not in the list, your hard limit is the only limit.

With `pass_hard_limit: yes` a request may go past the hard limit, up to the context limit of the model at its provider (1000000 tokens for Claude Opus 5, for example; the installer names the number of the model that you chose), but only where the agent would otherwise have to stop in the middle of a task, or a Review could not be finished. The log and the agent's notices say each time that it did. A new agent does not, unless you say yes when you install it.

An agent from before these settings has 60% and 100% of its old size (`context_max`) as its two limits, and may pass the hard one. Before, only its Reviews could. Now a long task may too, where it would otherwise have to stop. An update at a terminal asks whether you want that, and says so where nobody can be asked.

A soft limit so close to the hard one that a Review could not end in time counts as a lower one. That is so from about 45000 tokens between them. With a hard limit of about 100000 or less a Review of a full conversation needs more room than that limit has. With the permission it takes that room past the limit, and without it Reviews start much earlier. So the installer takes a hard limit from 100000 and a soft one from 40000. Smaller ones that an agent has already stay.

## Timeline and Idle Review

Each credited Review writes one timeline page for the stretch it reviewed, under `notes/timeline/`. The Host sets its path, type, period and tags. The model writes only the text: what was decided, what is still open and the last exchange. After the window moves, the agent starts from the timeline entry for the last confirmed window when available. Topic searches leave timeline pages out. The agent finds them by searching with type `timeline`, among the records of some dates only if it gives `from` and `to`, and reads what happened between two dates with `memory--timeline`, which also lists what no Review went through.

The agent does not wait until its conversation is full. A Pressure Review starts in the background once the conversation reaches the soft limit, and you can go on talking. If the conversation grows so far that under the hard limit there is only room for one long reply and the Review itself, a new message waits until the Review has ended. With 272000 and a reply of 16384 tokens that is at 230544. The next window opens with the timeline entry and the last turns word for word.

One result of a tool stays in the conversation up to 24000 characters, and the results of one round up to about 100000 together (`maxMessageTokens: 25000`). The agent is told what was cut. With the shell on, the whole result stays in a file that only your account can read, under `conversation/tool-results/` in the agent's folder, and the agent can read the rest with a command. Past 200 MB the oldest files go. With the shell off, what was cut is not kept.

A Pressure Review changes core rules only. What belongs in topic notes goes on its timeline page under "For notes:", and Idle Review files it later.

Idle Review can run while nobody is waiting, early (at five sixths of the soft limit after a minute of quiet), before the prompt cache expires, and once a day after two quiet hours (`quietAfterMs` and `quietMinIntervalMs` in `nativeReview.v1IdleReview`). It has two steps, each with its own commit: the first records the stretch and changes core rules if needed, the second tidies the notes. The second runs only when there is something to tidy, and is tried again if it fails. Review can mark unfinished lessons for later with `"idle_work": true`. Routine summaries can close immediately. The second step also gets a list of topic pages whose `expires` date has passed, and checks them. Idle Review can turn open timeline entries into topic notes or rules, then mark the entries `folded: true`. It can split a page by subject, merge duplicates and move or delete ordinary topic notes. It cannot move or delete core rules, DNA or timeline records. Links in a timeline record can change when a linked note moves. No Review has a limit on how much it searches or reads. A conversation too long for one request is read in parts, the oldest first, and the last part word for word. The setting `review_reasoning` (`off` unless you turn it `on`) lets a Review keep the model's own reasoning from one of its rounds to the next. When a pass outgrows its room, the Host replaces its earlier rounds with a summary of what it concluded and the pass goes on. A plan can change part of a page or replace it whole. A note over the size limit is split into linked pages.

## How memory is written

Each Review plan becomes one Git commit. OKFy prepares it in a temporary clone and switches the branch in one step, so an interrupted Review leaves either the whole plan or none of it (`gitPublication`). After an interruption the Host checks what happened and does not write the same plan twice. The agent reads notes from the committed branch. It does not see a manual edit until you commit it. A `core/` edit that you commit becomes the agent's core in its next window.

If the conversation store is missing while the pack already holds published memory, the agent does not start an empty conversation. It stops and tells you to restore the store.

## Facts, for trying out

A fact here is a value that changes: who is the contact, which plan is paid, when something is due. On a topic page an old value can stay beside the new one, and the agent may take the wrong one. With the setting `facts` on, the Reviews give such values as dated rows, and the Host keeps them in tables, one page for each subject under `notes/facts/`. The agent's search says which value holds now, and `memory--facts` answers what held on a day and shows the whole history. You can read and edit the pages like any other.

It is off, and then nothing of it is asked, written or offered. No live model has worked with it yet. To turn it on for an agent, run `connectome configure`, open "Memory and history" and tick "Facts by date". A new agent is asked about it right after you choose Bundle Memory. That is all: the first start with it declares the type of these pages in `meta/extraction-plan.md` of the memory, in a commit of its own. A conversation begun with `/session new` has a memory of its own beside the first, and it gets the same when you go back to it.

If you have changed `meta/extraction-plan.md` by hand and not committed that, the agent does not start with facts on, and its log names the file: commit it, or take it back, and start the agent again. Should `connectome stop` be refused then, the system has not given up on starting it yet, a few seconds on Linux: run it again.

To turn it off, take the tick away in the same place. The pages stay and are searched as notes. Before you go back to an earlier build, turn it off and let one Review end. With rules on too, also delete `core/memory/facts-and-rules.md` from the memory and commit that: an earlier build shows the agent that page, and has not the tools it speaks of.

### Rules over facts

With the setting `rules` on as well, the Reviews also give events, dated rows of what happened, and rules that say what follows from facts and events: what is late, how much there was in all, what to remind you of and when. The Host works them out each time it is asked. The agent's search says what follows from them about what it is asked for, and `memory--rules` answers a question of its own and lists the reminders to come.

Rules stand on pages by topic under `notes/rules/`, in code blocks marked `prolog`, which GitHub and most viewers color. Any text may stand between the blocks, and you can write and edit both:

````
```prolog
% a medicine is taken until it is called off
starts active(T) on D :- takes(T) on D.
ends active(T) on D :- stopped(T) on D.
expects stopped(medicine).
remind("take", T, Dose) on time(today, C) :- active(T), value(T, "hour", C), value(T, "dose", Dose).
```
````

Events stand on the page of their subject under `notes/facts/`, in a table of their own. A name that no row and no rule has is an error that names the nearest one, until a line `expects` it; the rules that rest on it then say nothing, and nothing else changes.

At the time of a `remind` the agent is woken and tells you in the place where you talk with it. What fell due while it was off is told once when it is back, with the time it was due, for the last day. `remind` waits for the end of quiet hours, which you tell the agent in words and it keeps as the fact `reminders`, `quiet hours`, `22:00-08:00`; an `alarm` does not wait. A reminder that an edit broke is told to you once. Of medicines the agent repeats what you said and gives no advice on a dose: do not rely on it alone for one that must not be missed.

Two pages tell the agent how to use all this: a few lines in `core/memory/facts-and-rules`, about 170 tokens in each request, say when to ask the facts and rules and when a search will do, and `notes/memory/facts-and-rules` shows a fact, an event, a rule, a question and a reminder with their answers, and what to do with an error. They are ordinary pages in the Git of the same memory. You and the agent may change them, and nothing writes over that; one that you delete stays deleted. When you turn `rules` off again they stay in Git, and the agent is not shown them.

Rules need facts, so they too are there with Bundle Memory alone, and not with both memories together or Autobiographical alone. To turn them on, tick "Rules over facts" under "Facts by date". The same commit then declares their type too and adds the two pages above.

## A new conversation

`/session new` starts a new conversation with a clean memory of its own: a folder `memory-<session>` beside the first one, filled from the same start set. The old conversation and its memory stay as they are, and `/session switch` brings both back. The new memory has no remote and no backup until you give it one with `connectome remote`. Leave the first memory folder where it is, also when you no longer use it.

While the other conversation is in use, the rules of this one remind you of nothing: reminders by rules come only from the memory in use. When you go back, what fell due in the last day is told, and what is older is not.

To begin a new topic in the same conversation and the same memory, write `/newtopic` in the terminal or the Web UI, with a few words on what comes next if you like. The old topic is written into the memory at once, and the next window opens without it. It does not work from Telegram.

## Late review of missed conversations

A late Gap Review covers a stretch that no Review could credit in time. It uses the agent's own model, unless your recipe names another one for it; if that one cannot be used, the agent's own model takes over. The Host retries an open gap after 24 hours, again after 24 hours and then every 7 days. It does not retry a gap once Git shows that its notes were already changed. A late Review writes one timeline page. It can add to topic pages that exist, and creates none. Where the stretch differs from a page, the later of the two counts, by the date of what happened: the agent adds what changed right after the older statement, with its date, and Idle Review later makes one of the two. The older text is never taken away by a late Review. What has no page yet stays on its timeline page for Idle Review. It never changes core rules: where the stretch shows a new or corrected rule, it quotes it in its timeline page under "For core:", with who said it and when, and a later Idle Review can check that against the current core. Review does not grant new permissions.

For manual maintenance, pause writers and start from the latest clean pack. Keep the pack UID and ledger intact. Check changes with `okfy index <pack>` and `okfy validate <pack>` and commit the intended changes before resuming.

### Your own edits

Edit `core/`, `notes/` or `dna/` in the agent's memory folder and commit. That is all: no command, no restart and no change of a recipe.

| | When the agent has your commit | An edit that isn't committed |
| --- | --- | --- |
| `notes/`, facts, rules in `notes/` | At its next search or read | Not read. A Review leaves that page alone until you commit or undo it |
| `core/` | From its next window on | Not read. Reviews record nothing until you commit or undo it, so that they never write over your draft; the agent goes on answering |
| `dna/` | From its next window on | Not read, and it holds nothing up. You are told once that it waits for a commit |

The next window begins after a Review, manual or automatic, and with `/newtopic`. Only the late review described above begins none. Until then the agent works with what it began the window with, also over a restart.

DNA files are called `NN-name.md`, for example `dna/10-style.md`: two digits, a hyphen, small letters, digits and hyphens. They hold plain UTF-8 text and are no links. Together they may take about a quarter of the model's context. When new DNA is in use, you get one line with the commit, its author and the files. If a file can't be used, the agent keeps the DNA that it had, and you are told which file it is and why. To take the DNA away, delete the files and commit.
