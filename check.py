"""Check the tracked seed and template. Use --release to check remote inputs too."""
import argparse
import hashlib
import http.client
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request

root = Path(__file__).resolve().parent
template = json.loads((root / "template.yaml").read_text())
sources = json.loads((root / "sources.json").read_text())
recipe = json.loads((root / "recipe.json").read_text())

VERSION = "v0.1.0-rc.4"
# This release publishes only the inputs that changed. The others keep their rc.3 URLs and digests.
REUSED = "v0.1.0-rc.3"
CHANGED = {"okfy.gz", *(template["pins"]["packages"][name]["input"] for name in ("agent-framework", "context-manager"))}
TRACKED = {"recipe.json", "recipe-with-summaries.json", "recipe-summaries.json", "seed.bundle", "seed-with-summaries.bundle"}
PUBLIC_BRANCHES = {"kitchen": "main", "kitchen plugin": "main", "membrane": "bundle-memory",
                   **dict.fromkeys(("memory", "host", "agent-framework", "context-manager"), "release/" + VERSION)}


def git(directory, *args):
    return subprocess.check_output(["git", "-C", directory, *args], text=True).strip()


def require(condition, label):
    if not condition:
        raise SystemExit(f"Mismatch in {label}")


def verify_seed():
    pin = template["state"]["pack"]["seed"]
    with tempfile.TemporaryDirectory() as tmp:
        git(root, "clone", "--quiet", "--bare", "--", str(root / pin["input"]), tmp)
        require(git(tmp, "rev-parse", "refs/heads/main") == pin["commit"], "seed commit")
        require(git(tmp, "rev-parse", pin["commit"] + "^{tree}") ==
                git(root, "rev-parse", "HEAD:seed"), "seed tree")
        head = {path: git(root, "rev-parse", "HEAD:seed/" + path) for path in git(root, "ls-tree", "-r", "--name-only", "HEAD:seed").splitlines()}
    # The seed of the agent that keeps summaries too: the same but for the pages in seed-with-summaries/.
    changed = git(root, "ls-tree", "-r", "--name-only", "HEAD:seed-with-summaries").splitlines()
    require(set(changed) <= head.keys(), "the pages of seed-with-summaries")
    pin = template["variants"]["of"]["bundle-memory-with-summaries"]["seeds"]["pack"]
    with tempfile.TemporaryDirectory() as tmp:
        git(root, "clone", "--quiet", "--bare", "--", str(root / pin["input"]), tmp)
        require(git(tmp, "rev-parse", "refs/heads/main") == pin["commit"], "seed commit with summaries")
        have = {path: git(tmp, "rev-parse", pin["commit"] + ":" + path) for path in git(tmp, "ls-tree", "-r", "--name-only", pin["commit"]).splitlines()}
        require(have == {**head, **{path: git(root, "rev-parse", "HEAD:seed-with-summaries/" + path) for path in changed}}, "seed tree with summaries")
        for path in have:
            text = git(tmp, "show", pin["commit"] + ":" + path)
            require(path == "protocols/memory.md" or "timeline" not in text, "no timeline in the seed with summaries: " + path)
    require("bundle_uid:" not in (root / "seed/meta/purpose.md").read_text(), "fresh UID")
    # What the system tells the agent is in the recipe, so that no edit of the person's takes it away. The memory begins without DNA and without a rule.
    require(not [path for path in {**head, **dict.fromkeys(changed)} if path.startswith(("dna/", "core/"))], "no words of the system in the files of a new agent")
    none = hashlib.sha256(b"connectome.bundle-memory.dna.manifest.v1\0" + bytes(4)).hexdigest()  # the Host's digest of no DNA at all
    require(template["parameters"]["dna_sha256"]["default"] == none and "frozen" not in template["state"]["pack"], "the digest of a new agent's DNA")
    require("ownerAdoption" not in recipe["extensions"]["bundle-memory"]["config"], "fresh pack")


def check_review_timing():
    """The cache lifetime of each route, and Idle Review scheduled by it."""
    agent = template["agent"]
    require(template["parameters"]["cache_ttl"]["default"] == "5m", "cache_ttl default")
    review = "/extensions/bundle-memory/config/nativeReview/"
    for name in ("codex", "gate", "claude"):
        route = agent["model_bindings"][name]
        slots = agent["bindings"] + route["bindings"]

        def check_slot(pointer, **options):
            matches = [slot for slot in slots if slot["at"] == pointer]
            require(matches == [{"at": pointer, "value": "parameters.cache_ttl", **options}],
                    name + " " + pointer)

        if name == "claude":
            check_slot("/agent/cacheTtl", map={"5m": "5m", "1h": "1h"})
            check_slot(review + "cacheTtlMs", map={"5m": 300000, "1h": 3600000})
            check_slot(review + "cacheTtlMarginMs", map={"5m": 30000, "1h": 900000})
        else:
            check_slot("/agent/cacheTtl", map={"5m": "30m", "1h": "30m"})  # OpenAI's own lifetime, whatever the setting says
            check_slot(review + "cacheTtlMs", map={"5m": 1800000, "1h": 1800000})
            check_slot(review + "cacheTtlMarginMs", map={"5m": 300000, "1h": 300000})


def check_questions():
    """The one-command release asks in setup.json's words; the Git form's own questions are to say the same."""
    asked = json.loads((root / "setup.json").read_text())["install"]["prompts"]
    for key, prompt in template["install"]["prompts"].items():
        require(all(len(each["help"]) <= 400 for each in (prompt, asked[key])), "the length of the help of " + key)  # connectome-kitchen takes no more
        require(key == "name" or (prompt["label"] == asked[key]["label"] and prompt["help"].startswith(asked[key]["help"])),
                "the words of " + key)


def check_defaults():
    """Enter alone answers every question: its default passes its own validation, for a model of any window that the template names too."""
    asked = json.loads((root / "setup.json").read_text())["install"]["prompts"]
    windows = sorted({size for route in template["agent"]["model_bindings"].values() for size in route["limits"].values()})
    require(windows[0] == 200000, "the smallest window of a model")
    for form in (template["install"]["prompts"], asked):
        for key, prompt in form.items():
            default, rules = prompt.get("default"), prompt.get("validation", {})
            if default is None:
                continue
            require("choices" not in prompt or default in prompt["choices"], "the default of " + key + " is one of its answers")
            require("pattern" not in rules or re.search(rules["pattern"], default), "the default of " + key + " passes its pattern")
            if "min" not in rules:
                continue
            require(rules["min"] <= int(default) <= rules["max"], "the default of " + key + " is within its bounds")
            for window in windows if rules.get("model") is True else ():
                size = min(int(default), window)  # connectome-kitchen offers no more than the model takes
                require(rules["min"] <= size, f"the default of {key} for a model of {window}")
                for other, below in form.items():
                    bound = below.get("validation", {}).get("below", {})
                    if "settings." + bound.get("setting", "") == key:
                        most, start = size - bound["by"], size * bound["start"] // 100
                        offered = int(below["default"]) if int(below["default"]) <= most else min(start, most)
                        require(below["validation"]["min"] <= offered <= most, f"the default of {other} for a model of {window}")


def check_self_manage():
    """A new agent may change its own settings and connectors. One from before the setting may not until its person says so."""
    require(template["parameters"]["self_manage"] == {"kind": "toggle", "default": "off"}, "self_manage of an agent without it")
    for form in (template, json.loads((root / "setup.json").read_text())):
        prompt = form["install"]["prompts"]["settings.self_manage"]
        require(prompt["default"] == "on" and "required" not in prompt and "also when Shell is off" in prompt["help"], "the question about self_manage")
    slots = {slot["at"]: slot.get("map") for slot in template["agent"]["bindings"] if slot["value"] == "parameters.self_manage"}
    require(slots == {"/modules/mcplAdmin": {"off": False, "on": True}, "/modules/selfRestart": {"off": False, "on": True},
                      "/ownSettings": {"off": "read", "on": "all"}}, "what self_manage turns on")


def check_own_code():
    """The agent's own program: off for everyone, each change asked about, and the box that takes the asking away only after it."""
    require(template["parameters"]["own_code"] == {"kind": "toggle", "default": "off"}, "own_code")
    require(template["parameters"]["own_code_alone"] == {"kind": "toggle", "needs": "own_code", "default": "off"}, "own_code_alone")
    for form in (template, json.loads((root / "setup.json").read_text())):
        for name in ("own_code", "own_code_alone"):
            require(form["install"]["prompts"]["settings." + name]["default"] == "off", "the question about " + name)
    slots = {slot["at"]: (slot["value"], slot.get("map")) for slot in template["agent"]["bindings"] if slot["at"].startswith("/modules/ownCode")}
    require(slots == {"/modules/ownCode/on": ("parameters.own_code", {"off": False, "on": True}),
                      "/modules/ownCode/alone": ("parameters.own_code_alone", {"off": False, "on": True})}, "what own_code turns on")


def check_facts():
    """Facts by date and the rules over them: two boxes, off for everyone, asked right after the memory, and there only where Bundle Memory is the whole memory."""
    require(template["parameters"]["facts"] == {"kind": "toggle", "default": "off"}, "facts")
    require(template["parameters"]["rules"] == {"kind": "toggle", "needs": "facts", "default": "off"}, "rules")
    asked = json.loads((root / "setup.json").read_text())["install"]["prompts"]
    for name in ("facts", "rules"):
        prompt = template["install"]["prompts"]["settings." + name]
        require(prompt == asked["settings." + name] and prompt["default"] == "off" and prompt["menu"] == "memory", "the question about " + name)
        for variant in template["variants"]["of"].values():
            require("settings." + name in variant["without"]["prompts"], name + " is not offered beside summaries")
    slots = {slot["at"]: (slot["value"], slot.get("map")) for slot in template["agent"]["bindings"] if slot["at"].endswith(("/config/facts", "/config/rules"))}
    require(slots == {"/extensions/bundle-memory/config/" + name: ("parameters." + name, {"off": False, "on": True}) for name in ("facts", "rules")}, "what facts and rules turn on")


def check_tools():
    """What the agent may use: off for an agent from before the box, except what every agent had, and each on a slot of its own."""
    parameters, prompts = template["parameters"], template["install"]["prompts"]
    had = {"reminders": "/modules/heartbeat", "history_search": "/modules/history"}
    bound = {}
    for slot in template["agent"]["bindings"]:
        bound.setdefault(slot["value"], []).append(slot["at"])
    boxes = [name for name, spec in parameters.items() if spec["kind"] == "toggle"]
    # What the installer shows ticked for a new agent. The Git form has two lists of boxes, a release has categories (check_categories).
    ticked = {"shell", "files", "web_pages", "code", "subagents", "reminders", "history_search", "self_manage", "web"}
    for form in (template, json.loads((root / "setup.json").read_text())):
        asked = form["install"]["prompts"]
        of = {name: asked["settings." + name] for name in boxes + ["telegram_owner"]}
        require({name for name, each in of.items() if each["default"] != "off"} == ticked, "the boxes of a new agent")
        order = [key.removeprefix("settings.") for key in asked if key.removeprefix("settings.") in of]
        require(order[-3:] == ["telegram_owner", "web", "identity"], "the connectors, after the tools")
        require([name for name in order if of[name].get("menu") == "connectors"] == (order[-3:] if form is template else []), "the lists of the boxes")
        # An update asks about this one alone. Every other new box is named there and stays off.
        require([name for name, each in of.items() if each.get("askOnUpdate")] == ["self_manage"], "what an update asks about")
        require(all(parameters[name]["needs"] not in ticked or name not in ticked for name in boxes if "needs" in parameters[name]), "a ticked box that waits for another")
    for name in boxes:
        spec = parameters[name]
        require(spec["default"] == ("on" if name in had else "off"), "an agent without an answer to " + name)
        require(prompts["settings." + name]["choices"] == ["off", "on"], "the answers of " + name)
        require(f"| {prompts['settings.' + name]['label'].split(': ')[0]} |" in (root / "docs/tools.md").read_text(), "docs/tools.md: " + name)
        require("connector" in spec or "module" in spec or "parameters." + name in bound, "what turns " + name + " on")
        if "module" in spec:
            require(isinstance(recipe["modules"][spec["module"]], dict), "the settings of the module of " + name)
    for name, at in had.items():
        require(bound["parameters." + name] == [at], name)
    # What asks the model beside the conversation asks the agent's own.
    require(sorted(bound["agent.model"]) == ["/modules/fetch/model", "/modules/retrieval/model", "/subconscious/model"], "the model of the tools")
    require(recipe["modules"]["instructions"]["position"] == "afterUser", "instructions outside the memory's own text")
    require("conversations" not in recipe, "one conversation")


def check_categories():
    """Everything that an agent of a release can have, in categories: each box and each single tool once, and every one of them in the docs."""
    setup, page = json.loads((root / "setup.json").read_text()), (root / "docs/tools.md").read_text()
    prompts, categories = setup["install"]["prompts"], setup["install"]["tools"]
    parameters = {**template["parameters"], **setup["parameters"], **{key: each for one in setup["connectors"].values() for key, each in one["parameters"].items()}}
    boxes = {key for key in prompts if key.startswith("settings.") and parameters[key[9:]]["kind"] in ("toggle", "optional_id")}
    rows, tools = [row for each in categories for row in each["rows"]], [(name, tool) for each in categories for name, tool in each["tools"].items()]
    names = [name for name, _ in tools]
    require({row for row in rows if row.startswith("settings.")} == boxes and len(rows) == len(set(rows)), "each box in one category")
    require(len(names) == len(set(names)), "each tool in one category")
    require(setup["parameters"]["tools_off"] == {"kind": "tools", "default": "none"} and prompts["settings.tools_off"]["default"] == "none", "an agent without an answer about single tools")
    require({"at": "/agent/withheldTools", "value": "parameters.tools_off"} in setup["bindings"], "what turns a single tool off")
    for name, tool in tools:
        require(len(tool["label"]) <= 120 and not tool["label"].endswith("."), "the words of " + name)
        require(all("settings." + need in boxes for need in tool.get("needs", [])), "what has to be on for " + name)
        require(f"- `{name}`: {tool['label']}" in page, "docs/tools.md: " + name)
        require("always" not in tool or tool["always"].endswith("."), "why " + name + " stays on")
    require(all(f"### {each['title']}\n" in page for each in categories), "docs/tools.md: the categories")
    for each in categories:
        part = page.split(f"**{each['title']}**\n", 1)[-1].split("\n**", 1)[0].split("\n#", 1)[0]
        for row in each["rows"]:
            label = "Telegram" if row == "settings.telegram_owner" else prompts[row]["label"].split(": ")[0] if row in prompts else None
            require(label is None or f"| {label} |" in part, "docs/tools.md: " + row + " under " + each["title"])
    # Without these the memory, a helper's report or the way to the rarely used tools would be gone.
    require({name for name, tool in tools if "always" in tool} == {"memory--search", "memory--read", "memory--timeline", "subagent--return", "deliver_summary", "cancel_tuneout",
            *("toolsets--" + each for each in ("open", "act", "look", "close"))}, "what stays on")
    require(set(setup["without_tools"]) <= set(template["variants"]["of"]) and all(set(each) <= set(names) for each in setup["without_tools"].values()), "the tools that a kind of memory lacks")


def check_release_connectors():
    """The browser and Computer Use, which only a release has: off for everybody, asked about in the installer alone, and named in the docs."""
    setup, page = json.loads((root / "setup.json").read_text()), (root / "docs/browser-and-computer.md").read_text()
    prompts, connectors = setup["install"]["prompts"], setup["connectors"]
    require(list(connectors) == ["browser", "computer"], "the connectors of a release")
    for name, each in connectors.items():
        require(each["parameters"][name] == {"kind": "toggle", "connector": name, "default": "off"}, "an agent without an answer to " + name)
        box = prompts["settings." + name]
        require(box["default"] == "off" and "menu" not in box and "askOnUpdate" not in box, "the box of " + name)
        require(name not in template["parameters"] and name not in recipe["mcpServers"], name + " is not in the Git form")
        label = box["label"].split(": ")[0]
        require(f"| {label} |" in (root / "docs/tools.md").read_text() and f"## {label}" in page, "the docs about " + name)
        # Each empty slot of its server is filled once, and nothing else.
        server, slots = each["server"], sorted(slot["at"] for slot in each["bindings"])
        empty = ["command"] + [f"args/{i}" for i, arg in enumerate(server["args"]) if arg is None] + ["env/" + key for key in server["env"]]
        require(server["command"] is None and set(server["env"].values()) == {None} and slots == sorted(f"/mcpServers/{name}/{at}" for at in empty), "the slots of " + name)
        require(server["requestTimeoutMs"] >= 180000, "time for the person to answer")
    which = prompts["settings.browser_profile"]
    require(connectors["browser"]["parameters"]["browser_profile"] == {"kind": "word", "needs": "browser", "default": which["default"]} and which["default"] == "chromium"
            and which["choices"] == ["chromium", "chrome", "mine"] and "own profile" in which["warning"], "the question about the browser")
    require(list(prompts).index("settings.browser") < list(prompts).index("settings.browser_profile"), "the order of the two questions")


def check_web():
    """The Web UI: ticked for a new agent, off for one that has no answer, on this computer only, and with the password by its name."""
    parameters = template["parameters"]
    require(parameters["web"] == {"kind": "toggle", "module": "webui", "default": "off"}, "web")
    require(parameters["web_host"] == {"kind": "word", "default": "127.0.0.1"} and parameters["web_port"]["kind"] == "port", "web_host and web_port")
    for form in (template, json.loads((root / "setup.json").read_text())):
        require(form["install"]["prompts"]["settings.web"]["default"] == "on", "the question about web")
    secret = template["module_secrets"]["webui"]
    require(recipe["modules"]["webui"] == {"host": None, "port": None, "basicAuth": {
        "username": secret["username"], "password": "${" + secret["password"] + "}"}}, "the recipe's Web UI")
    require({slot["at"]: slot["value"] for slot in template["agent"]["bindings"] if slot["at"].startswith("/modules/webui")} ==
            {"/modules/webui/host": "parameters.web_host", "/modules/webui/port": "parameters.web_port"}, "what binds the Web UI")


def check_context_size():
    """The Host has to take every pair of limits that is offered: a message waits for a Review where the hard limit leaves only the
    longest reply and what a Review needs beside it (v1OrdinaryAdmissionCap in the extension's review-room.ts), and the soft limit,
    where a Review starts, has to lie below that (refuseV1StartsOverHold in recipe-checks.ts)."""
    parameters, prompts = template["parameters"], template["install"]["prompts"]
    reply, beside_review = int(parameters["max_output"]["default"]), 25072
    asked = json.loads((root / "setup.json").read_text())["install"]["prompts"]
    keys = ["settings.context_hard_limit", "settings.context_soft_limit", "settings.pass_hard_limit"]
    for key in keys:
        require(prompts[key] == asked[key], "the question about " + key)
        require(parameters[key.removeprefix("settings.")]["default"] == prompts[key]["default"], "the default of " + key)
    hard, soft = (prompts[key]["validation"] for key in keys[:2])
    room = lambda size: size - reply - max(beside_review, size // 20)
    require(hard["model"] is True and soft["below"]["setting"] == "context_hard_limit", "what bounds the limits")
    for size in (soft["min"] + soft["below"]["by"], int(prompts[keys[0]]["default"]), soft["max"] + soft["below"]["by"], hard["max"]):
        require(min(soft["max"], size - soft["below"]["by"]) < room(size), f"the largest soft limit under {size}")
    require(hard["min"] >= soft["min"] + soft["below"]["by"], "a soft limit for the smallest hard one")
    require(int(prompts[keys[1]]["default"]) <= int(prompts[keys[0]]["default"]) * soft["below"]["start"] // 100, "the two defaults")
    # An agent from before them goes on as it was: 60% and all of its size, and past it where nothing else helps, as its Reviews went.
    require([parameters[key.removeprefix("settings.")]["from"] for key in keys] == [
        {"setting": "context_max", "percent": 100}, {"setting": "context_max", "percent": 60}, {"setting": "context_max", "answer": "yes"}], "an agent from before the limits")
    require(prompts[keys[2]]["default"] == "no" and prompts[keys[2]].get("alone") is True, "the permission is asked for by itself, and not given")
    slots = {slot["at"]: slot["value"] for slot in template["agent"]["bindings"]}
    require([slots.get("/agent/" + name) for name in ("contextSoftLimit", "contextHardLimit", "providerModelLimit", "mayPassHardLimit")] ==
            ["parameters.context_soft_limit", "parameters.context_hard_limit", "agent.model_limit", "parameters.pass_hard_limit"], "what binds the limits")
    routes = template["agent"]["model_bindings"]
    require(routes["codex"]["limits"] == routes["gate"]["limits"], "one list of ChatGPT models")
    for name, route in routes.items():
        require(all(model.endswith("*") or any(model == each or (each.endswith("*") and model.startswith(each[:-1])) for each in route["limits"])
                    for model in route["models"]), "the limits of the models of " + name)
    native = recipe["extensions"]["bundle-memory"]["config"]["nativeReview"]
    require(not {"v1PressureStartPercent", "v1EarlyStartPercent", "reviewCeilingTokens"} & native.keys(), "figures that follow from the limits")


def differences(one, other, at=""):
    """The slots, as JSON pointers, in which two recipes differ."""
    if isinstance(one, dict) and isinstance(other, dict):
        return {each for key in one.keys() | other.keys() for each in
                (differences(one[key], other[key], at + "/" + key) if key in one and key in other else {at + "/" + key})}
    return set() if one == other else {at}


def check_kinds():
    """How the agent remembers is one question. An agent without an answer has Bundle Memory alone, as before the question, and the
    recipes of the other two are that recipe but for what makes the difference."""
    kinds = template["variants"]["of"]
    require(template["variants"]["setting"] == "memory" and template["parameters"]["memory"] == {"kind": "word", "default": "bundle-memory"}, "an agent without an answer to memory")
    setup = json.loads((root / "setup.json").read_text())
    for form in (template, setup):
        prompt = form["install"]["prompts"]["settings.memory"]
        require("required" not in prompt and "NOT RECOMMENDED" in prompt["warning"] and "NOT RECOMMENDED" in prompt["labels"][1] and prompt["default"] == "bundle-memory" and prompt["choices"] == ["bundle-memory", *kinds] and len(prompt["labels"]) == 3, "the question about memory")
        require(all(key in form["install"]["prompts"] for each in kinds.values() for key in [*each["without"].get("prompts", []), *each["prompts"]]), "the questions of the other kinds")
    require(all(len(prompt.get("help", "")) <= 400 for each in kinds.values() for prompt in each["prompts"].values()), "the length of a help")
    require(len({"bundle-memory", *(each["profile"] for each in kinds.values())}) == 3, "a profile of its own for each kind")
    of = {kind: json.loads((root / each["recipe"]["input"]).read_text()) for kind, each in kinds.items()}
    config, native = "/extensions/bundle-memory/config", "/extensions/bundle-memory/config/nativeReview"
    both, alone = of["bundle-memory-with-summaries"], of["summaries"]
    timeline = ["v1Handoff", "v1HandoffWake", "v1TimelineTool", "v1TimelineFiles", "v1LatestTimelineEntry", "v1TimelineHandoffInstructions"]
    require(differences(recipe, both) == {"/name", "/agent/strategy/type", config + "/facts", config + "/rules", config + "/prompts/corePreamble", config + "/prompts/needWake", config + "/prompts/handoffWake", config + "/reviewInstructions", native + "/v1IdleReview/instructions",
                                          native + "/v1IdleReview/fold", *(native + "/" + key for key in timeline)}, "the recipe with summaries")
    require(both["agent"]["strategy"]["type"] == "bundle-memory-autobiographical", "the strategy with summaries")
    words = both["extensions"]["bundle-memory"]["config"]
    for each in (recipe, both):
        text = each["extensions"]["bundle-memory"]["config"]["prompts"]["corePreamble"]
        require(text.startswith("# How you work\n") and "\n\n# Core memory\n" in text and text == text.strip(), "the system's text over core")
        # The same but for how things are looked up.
        text = text.splitlines()
        require([line for line in text if not line.startswith("- Looking things up: ")] == [line for line in
                recipe["extensions"]["bundle-memory"]["config"]["prompts"]["corePreamble"].splitlines() if not line.startswith("- Looking things up: ")], "one text of the system")
    # An agent goes on while its person is away (docs/memory.md): each way to remember says so, in the same words.
    told = [line.partition("our person ")[2] for each in (words["prompts"]["corePreamble"], alone["agent"]["systemPrompt"]) for line in each.splitlines() if "our person may be away" in line]
    require(len(told) == 2 and told[0] == told[1], "what an agent does while its person is away")
    require(not re.search("timeline|idle_work|open record|host's list|host lists", words["prompts"]["corePreamble"] + words["reviewInstructions"] + words["nativeReview"]["v1IdleReview"]["instructions"]), "no timeline in the instructions with summaries")
    require(differences(recipe, alone) == {"/name", "/extensions", "/mcpServers/memory", "/subconscious/voice", "/agent/systemPrompt", "/agent/strategy/type",
                                           "/agent/strategy/maxMessageTokens", "/agent/contextSoftLimit", "/agent/mayPassHardLimit"}, "the recipe of summaries alone")
    require(alone["agent"]["strategy"] == {"type": "autobiographical"} and "emory" not in json.dumps(alone), "summaries alone")
    named = setup["name_in_prompt"]
    require(named["variant"] == "summaries" and named["parameter"] == "display_name" and named["text"] == setup["first_note"]["lines"][-1], "the name of an agent without notes")
    # Enter alone answers their questions too.
    asked = kinds["summaries"]["prompts"]["settings.context_hard_limit"]
    require(asked["validation"]["min"] <= int(asked["default"]) <= asked["validation"]["max"] and asked["validation"]["model"] is True, "the size of a conversation without notes")


def check_docs():
    """The digests that docs/git-form.md lists, and that it and the README say so while the pins are of an older release than the recipe."""
    text = (root / "docs/git-form.md").read_text()
    for pin in inputs():
        require(f"| `{pin['input']}` | `{pin['sha256']}` |" in text, "docs/git-form.md: " + pin["input"])
    behind = VERSION != max((d.name for d in (root / "releases").iterdir()), key=lambda name: int(name.rsplit(".", 1)[1]))
    for name, words in (("docs/git-form.md", text), ("README.md", (root / "README.md").read_text())):
        require(("does not build at this commit" in words) == behind, name + ": whether the Git form builds")
    return behind


def check_prerequisites():
    """Node, Bun and Python are the machine's own: minimum versions, not shipped inputs."""
    pins = template["pins"]
    for name in ("node", "bun"):
        require(pins[name] == {"min_version": sources[name]["min_version"]}, "system " + name)
    # OKFy ships wheels for these CPython tags; kitchen-store builds its venv from the machine's Python.
    require(pins["python"] == {"min_version": sources["python"]["min_version"], "tags": sources["python"]["tags"]},
            "system Python")
    tree = template["externals"]["memory"]["package"]["tree_sha256"]
    store, venv = "/opt/connectome/store/sha256/" + tree, "/opt/connectome/venv/sha256/" + tree
    require(template["state"]["pack"]["init"]["okfy"] == {
        "runtime": store, "venv": venv, "command": store + "/bin/okfy", "sha256": tree,
        "commit": sources["memory"]["commit"]}, "OKFy state init in the shared venv")
    require(template["externals"]["memory"]["command"] == store + "/bin/okfy-mcp", "OKFy launcher")
    for name in ("shell", "telegram"):
        ext = template["externals"][name]
        base = "/opt/connectome/store/sha256/" + ext["package"]["tree_sha256"] + "/"
        require(ext["command"] == base + sources[name]["launcher"]["path"], name + " launcher")
        require(ext["script"].startswith(base), name + " script")
    # The Host signs in to a ChatGPT subscription itself.
    require(not any("agent_clis" in binding for binding in template["agent"]["model_bindings"].values()), "no Codex CLI")


def inputs():
    pins = template["pins"]
    host = sources["host"]
    require(pins["host"] == {"git": host["repository"], "commit": host["commit"],
                             "tree": host["tree"]}, "Host Git pin")
    require(pins["cook"]["commit"] == sources["cook"]["commit"], "Cook pin")
    yield pins["cook"]
    yield from pins["packages"].values()
    yield template["agent"]["recipe"]
    yield template["state"]["pack"]["seed"]
    for kind in template["variants"]["of"].values():
        yield kind["recipe"]
        yield from kind.get("seeds", {}).values()
    for binding in template["agent"]["model_bindings"].values():
        yield binding["plugin"]
    for name, external in template["externals"].items():
        require(external["commit"] == sources[name]["commit"], name)
        yield external["package"]


def remote_hash(url):
    require(url.startswith("https://"), url)
    with urllib.request.urlopen(url, timeout=60) as response:
        require(response.geturl().startswith("https://"), url)
        return hashlib.file_digest(response, "sha256").hexdigest()


def check_download(name, url, sha, failed):
    try:
        digest = remote_hash(url)
    except urllib.error.HTTPError as error:
        failed.append(f"{name} (HTTP {error.code})")
    except (OSError, EOFError, http.client.HTTPException) as error:
        failed.append(f"{name} ({type(error).__name__})")
    else:
        if digest != sha:
            failed.append(f"{name} (SHA-256 mismatch)")
        else:
            print("Verified", name)


def check_public_sources():
    """Check that the pinned commits are reachable from the agreed public branches."""
    errors = []
    plugin = dict(sources["kitchen"]["plugin"], repository=sources["kitchen"]["repository"])
    for name, pin in [*((name, sources[name]) for name in
                        ("kitchen", "memory", "host", "agent-framework", "context-manager", "membrane")),
                      ("kitchen plugin", plugin)]:
        branch = PUBLIC_BRANCHES[name]
        require(pin["branch"] == branch, name + " branch")
        require(pin["repository"].startswith("https://github.com/theaspirational/"), name)
        commit = pin["commit"]
        with tempfile.TemporaryDirectory() as tmp:
            env = {"PATH": os.environ["PATH"], "HOME": tmp, "GIT_CONFIG_NOSYSTEM": "1",
                   "GIT_CONFIG_GLOBAL": os.devnull, "GIT_TERMINAL_PROMPT": "0"}

            def run(*args):
                return subprocess.run(["git", *args], cwd=tmp, env=env, timeout=120,
                                      stdout=subprocess.PIPE, text=True)

            run("init", "--quiet", "--bare", "--template=").check_returncode()
            try:
                fetch = run("fetch", "--quiet", "--no-tags", "--filter=blob:none",
                            pin["repository"], "refs/heads/" + branch)
            except subprocess.TimeoutExpired:
                errors.append(name + " fetch timed out")
                continue
            if fetch.returncode or run("merge-base", "--is-ancestor", commit, "FETCH_HEAD").returncode:
                errors.append(f"{name} {commit} on {branch}")
                continue
            if "tree" in pin:
                require(run("rev-parse", commit + "^{tree}").stdout.strip() == pin["tree"], name + " tree")
            if name == "host":
                ext = pin["extension"]
                require(run("rev-parse", commit + ":" + ext["path"]).stdout.strip() == ext["tree"],
                        "Host extension subtree")
            print("Verified public source", name, branch, commit)
    return errors


def check_archive(archive, version, notes, expected):
    """Match the prebuilt archive to the Git pins without extracting any files."""
    with tarfile.open(archive, "r:gz") as package:
        members = {item.name: item for item in package}
        require(len(members) == len(package.getmembers()), "unique archive member names")

        def payload(name):
            item = members["connectome-bundle-memory/" + name]
            require(item.isfile(), name + " archive member")
            return package.extractfile(item)

        release = json.load(payload("RELEASE.json"))
        require(release["release"] == version and release["channel"] == "bundle:main",
                "archive release")
        require(release["commit"] == payload("COMMIT").read().decode().strip() and
                release["commit"] in notes and release["template_sha256"] in notes,
                "archive commit and template")
        pins = release["sources"]
        for name in ("kitchen", "agent-framework", "context-manager", "membrane", "memory",
                     "shell", "telegram", "bun", "python"):
            require(pins[name] == sources[name], "archive " + name)
        for key in ("repository", "commit", "tree", "branch"):
            require(pins["host"][key] == sources["host"][key], "archive Host " + key)
        require(pins["host"]["extension"]["tree"] == sources["host"]["extension"]["tree"],
                "archive extension")
        for name in ("bundle-memory.mjs", "okfy.gz", "shell.gz", "telegram.gz"):
            require(release["inputs"][name]["sha256"] == expected[name], "embedded " + name)
        for name, digest in (("agent.bundle", release["bundle_sha256"]),
                             ("kitchen-0.1.0.mjs", pins["kitchen"]["cli_sha256"]),
                             ("kitchen-store.mjs", pins["kitchen"]["store_sha256"])):
            require(hashlib.file_digest(payload(name), "sha256").hexdigest() == digest, name)


def read_sums(version):
    lines = (root / "releases" / version / "SHA256SUMS").read_text().splitlines()
    sums = {name: digest for digest, name in (line.split() for line in lines)}
    require(len(sums) == len(lines), version + " checksums")
    return sums


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--assets-dir", type=Path, help="check the complete local release directory")
    args = parser.parse_args()
    require(not git(root, "status", "--porcelain", "--untracked-files=no"), "tracked files")
    verify_seed()
    check_prerequisites()
    check_questions()
    check_defaults()
    check_self_manage()
    check_own_code()
    check_facts()
    check_tools()
    check_categories()
    check_release_connectors()
    check_web()
    check_context_size()
    check_review_timing()
    check_kinds()
    behind = check_docs()
    require(recipe["extensions"]["bundle-memory"]["source"]["ref"] ==
            sources["host"]["extension"]["runtime_commit"], "extension")
    extension = recipe["extensions"]["bundle-memory"]
    require(extension["config"].get("gitPublication") is True, "Git publication")
    require(all(binding["plugin"]["sha256"] == sources["kitchen"]["plugin"]["sha256"]
                for binding in template["agent"]["model_bindings"].values()), "Kitchen plugin")
    require(extension["source"]["url"] == "/opt/connectome/store/sha256/" +
            template["externals"]["memory"]["package"]["tree_sha256"] + "/extension.git", "runtime path")
    native = extension["config"]["nativeReview"]
    require(native["v1GapReview"] and native["v1Timeline"] and native["v1TimelineFiles"]
            and native["v1IdleReview"]["fold"] is True, "late Review and timeline pages")
    limits = {"maxReadCalls", "maxRounds", "maxCompactions"}
    require(not any(limits & part.keys() for part in (extension["config"]["readBeforeWrite"], native,
                    native["v1IdleReview"], native.get("compaction", {}))), "limits that the Host no longer reads")
    require('"idle_work": true' in extension["config"]["reviewInstructions"],
            "unfinished lessons stay open for Idle Review")
    require(native["maxNoteBytes"] == 8192 and native["v1LatestTimelineEntry"] is True,
            "note size and confirmed timeline handoff")
    for binding in template["agent"]["model_bindings"].values():
        require(binding["profile"]["version"] == 4, "Git template profile")
    kitchen = sources["kitchen"]
    require(kitchen["branch"] == kitchen["plugin"]["branch"] == PUBLIC_BRANCHES["kitchen"] and
            kitchen["plugin"]["commit"] == kitchen["commit"], "Kitchen and plugin source")
    for connector in ("shell", "telegram"):
        spec = template["externals"][connector]
        expected_path = "/opt/connectome/store/sha256/" + spec["package"]["tree_sha256"]
        launcher = sources[connector]["launcher"]
        require(launcher["source"] == "system Bun launcher" and "node" not in spec and
                spec["command"] == expected_path + "/" + launcher["path"],
                connector + " system Bun launcher")
    # The Host refuses v1GapCoreReview: true; the template neither sets it nor binds a setting to it.
    require("v1GapCoreReview" not in native and "gap_core" not in template["parameters"] and
            not any("v1GapCoreReview" in binding["at"] for binding in template["agent"]["bindings"]),
            "retired Gap Review of core")
    plan = (root / "seed/meta/extraction-plan.md").read_text()
    require("types: [Memory, timeline]" in plan, "seed declares the timeline type")
    release_base = "https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/"
    release_files = {"cook.bundle", "bundle-memory.mjs", "okfy.gz", "shell.gz", "telegram.gz",
                     *(template["pins"]["packages"][name]["input"]
                       for name in ("agent-framework", "context-manager", "membrane"))}
    missing, failed, seen = [], [], {}
    for pin in inputs():
        name, url, sha = pin["input"], pin.get("url"), pin["sha256"]
        if name in seen:
            require(seen[name] == (url, sha), name)
            continue
        seen[name] = url, sha
        if name in TRACKED:
            require(not url and hashlib.sha256((root / name).read_bytes()).hexdigest() == sha, name)
        elif not url:
            missing.append(name)
        elif args.release:
            check_download(name, url, sha, failed)
    downloads = {name: url for name, (url, _) in seen.items() if url and url.startswith(release_base)}
    require(downloads.keys() == release_files, "release file set")
    require(all(url.endswith("/" + name) for name, url in downloads.items()), "release file names")
    archive = f"connectome-bundle-memory-{VERSION}-ubuntu-24.04-x86_64.tar.gz"
    expected = read_sums(VERSION)
    require(expected.keys() == CHANGED | {archive}, "release checksums")
    digests = {**read_sums(REUSED), **expected}
    notes = (root / "releases" / VERSION / "RELEASE-NOTES.md").read_text()
    require(expected[archive] in notes and archive in notes, "archive in release notes")
    for name, url in downloads.items():
        version = VERSION if name in CHANGED else REUSED
        require(url == release_base + version + "/" + name and digests[name] == seen[name][1],
                name + " URL and digest")
    if args.assets_dir:
        require({f.name for f in args.assets_dir.iterdir()} == set(expected), "asset directory")
        for name, digest in expected.items():
            f = args.assets_dir / name
            require(f.is_file() and not f.is_symlink(), name)
            with f.open("rb") as stream:
                require(hashlib.file_digest(stream, "sha256").hexdigest() == digest, name)
        check_archive(args.assets_dir / archive, VERSION, notes, digests)
        print("Verified the four local assets and prebuilt source pins.")
    if args.release:
        check_download(archive, release_base + VERSION + "/" + archive, expected[archive], failed)
    print("Seed, recipe, Host Git pin, release file list and system prerequisites verified.")
    if behind:
        print("The Git form does not build at this commit: its pins are of", VERSION + ", and recipe.json is newer.")
    for name in sorted(missing):
        print("Missing HTTPS input", name)
    for problem in failed:
        print("Download failed", problem)
    unavailable = check_public_sources() if args.release else []
    for name in unavailable:
        print("Public source unavailable", name)
    return 1 if missing or failed or unavailable or (behind and args.release) else 0


if __name__ == "__main__":
    sys.exit(main())
