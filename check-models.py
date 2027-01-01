"""Is each model that the installer offers still a current one? Run it before a build goes out.

Anthropic's list of its latest models has to be what both Claude routes offer. What the ChatGPT route offers has to be what OpenAI
features, and has to work with a ChatGPT sign-in. Exit: 0 they match, 1 a list is stale, 2 a page could not be read or has changed.
"""
import json
from pathlib import Path
import re
import sys
import urllib.request

CLAUDE = "https://platform.claude.com/docs/en/about-claude/models/overview.md"
OPENAI = "https://developers.openai.com/api/docs/models.md"
CHATGPT = "https://learn.chatgpt.com/docs/models.md"


def claude_models(page):
    """The row of the table of the latest models that gives their IDs."""
    row = re.search(r"^\| Claude API ID \|(.*)$", page, re.M)
    return set(re.findall(r"`(claude-[a-z0-9-]+)`", row[1])) if row else set()


def openai_models(page):
    section = re.search(r"^## Featured models$(.*?)(?=^## |\Z)", page, re.M | re.S)
    return set(re.findall(r"/models/(gpt-[a-z0-9.-]+?)(?:\.md)?\)", section[1])) if section else set()


def chatgpt_models(page):
    """The cards of the models that a ChatGPT sign-in can use. The retired ones are named in the text alone."""
    return set(re.findall(r'^\s*slug="(gpt-[a-z0-9.-]+)"', page, re.M))


def offered(template):
    """What the menu of each route names, without the patterns."""
    return {route: {model for model in binding["models"] if not model.endswith("*")} for route, binding in template["agent"]["model_bindings"].items()}


def stale(template, claude, openai, chatgpt):
    """What is wrong with the lists, a line each."""
    wrong = []
    for route, models in offered(template).items():
        current = claude if any(model.startswith("claude-") for model in models) else openai
        if models - current:
            wrong.append(f"{route} offers {', '.join(sorted(models - current))}, which the provider no longer puts forward")
        if current - models:
            wrong.append(f"{route} does not offer {', '.join(sorted(current - models))}")
        if current is openai and models - chatgpt:
            wrong.append(f"{route} offers {', '.join(sorted(models - chatgpt))}, which a ChatGPT sign-in cannot use")
    return wrong


def read(url, find):
    request = urllib.request.Request(url, headers={"User-Agent": "check-models", "Accept": "text/markdown, text/plain"})
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            models = find(answer.read().decode())
    except OSError as error:
        print(f"Not read: {url} ({error})")
        return None
    if not models:
        print(f"No models found on {url}: the page has changed, and this check has to follow it")
    return models or None


if __name__ == "__main__":
    pages = [read(CLAUDE, claude_models), read(OPENAI, openai_models), read(CHATGPT, chatgpt_models)]
    template = json.loads((Path(__file__).resolve().parent / "template.yaml").read_text())
    if pages[0] is None and None in pages[1:]:
        sys.exit(2)
    names = offered(template)
    known = {route for route, models in names.items() if (pages[0] is not None if any(model.startswith("claude-") for model in models) else None not in pages[1:])}
    template["agent"]["model_bindings"] = {route: binding for route, binding in template["agent"]["model_bindings"].items() if route in known}
    wrong = stale(template, *(page or set() for page in pages))
    print("\n".join(wrong) or "Current: " + ", ".join(sorted(known)))
    sys.exit(1 if wrong else 2 if len(known) < len(names) else 0)
