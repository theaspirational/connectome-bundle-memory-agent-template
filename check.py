"""Check the tracked seed and template. Use --release to check remote inputs too."""
import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

root = Path(__file__).resolve().parent
template = json.loads((root / "template.yaml").read_text())
sources = json.loads((root / "sources.json").read_text())
recipe = json.loads((root / "recipe.json").read_text())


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
    require("bundle_uid:" not in (root / "seed/meta/purpose.md").read_text(), "fresh UID")
    require("ownerAdoption" not in recipe["extensions"]["bundle-memory"]["config"], "fresh pack")


def check_prerequisites():
    """Bun, Python, the Codex CLI and (where something needs it) Node are the machine's own: minimum versions, not
    shipped inputs. Kitchen runs on Bun; this Git form runs Kitchen on Node (its archive reader is verified on Node only),
    and the Shell and Telegram connectors run on the machine's Node while they are enabled."""
    pins = template["pins"]
    for name in ("node", "bun"):
        require(pins[name] == {"min_version": sources[name]["min_version"]}, "system " + name)
    node = {"min_version": sources["node"]["min_version"]}
    require({name: external.get("node") for name, external in template["externals"].items()} ==
            {"memory": None, "shell": node, "telegram": node}, "Node only for the Shell and Telegram connectors")
    require(template["externals"]["telegram"]["command"] == "/usr/local/bin/node", "Telegram runs the root-owned Node")
    # OKFy ships wheels for these CPython tags; kitchen-store builds its venv from the machine's Python.
    require(pins["python"] == {"min_version": sources["python"]["min_version"], "tags": sources["python"]["tags"]},
            "system Python")
    tree = template["externals"]["memory"]["package"]["tree_sha256"]
    store, venv = "/opt/connectome/store/sha256/" + tree, "/opt/connectome/venv/sha256/" + tree
    require(template["state"]["pack"]["init"]["okfy"] == {
        "runtime": store, "venv": venv, "command": store + "/bin/okfy", "sha256": tree,
        "commit": sources["memory"]["commit"]}, "OKFy state init in the shared venv")
    require(template["externals"]["memory"]["command"] == store + "/bin/okfy-mcp", "OKFy launcher")
    for binding in template["agent"]["model_bindings"].values():
        clis = binding.get("agent_clis", {})
        require(all(cli == {"source": "system", "min_version": sources[name]["min_version"]}
                    for name, cli in clis.items()), "system Codex CLI")
        # Only the local Codex subscription route runs a Codex CLI; Claude and the Gate need none.
        local_codex = binding["provider"] == "openai-codex" and "CODEX_GATE_TOKEN" not in binding["secrets"]
        require(local_codex == ("codex" in clis), "Codex CLI only for the local Codex route")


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


def check_public_sources():
    """Check that the pinned commits are reachable from the agreed public branches."""
    errors = []
    plugin = dict(sources["kitchen"]["plugin"], repository=sources["kitchen"]["repository"])
    for name, pin in [*((name, sources[name]) for name in
                        ("kitchen", "memory", "host", "agent-framework", "context-manager", "membrane")),
                      ("kitchen plugin", plugin)]:
        branch = {"kitchen": sources["kitchen"].get("branch", "main"), "memory": "main",
                  "kitchen plugin": plugin["branch"]}.get(name, "bundle-memory")
        require(pin.get("branch", "main") == branch, name + " branch")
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    require(not git(root, "status", "--porcelain", "--untracked-files=no"), "tracked files")
    verify_seed()
    check_prerequisites()
    require(recipe["extensions"]["bundle-memory"]["source"]["ref"] ==
            sources["host"]["extension"]["runtime_commit"], "extension")
    extension = recipe["extensions"]["bundle-memory"]
    require(all(binding["plugin"]["sha256"] == sources["kitchen"]["plugin"]["sha256"]
                for binding in template["agent"]["model_bindings"].values()), "Kitchen plugin")
    require(extension["source"]["url"] == "/opt/connectome/store/sha256/" +
            template["externals"]["memory"]["package"]["tree_sha256"] + "/extension.git", "runtime path")
    native = extension["config"]["nativeReview"]
    require(native["v1GapReview"] and native["v1Timeline"] and native["v1TimelineFiles"]
            and native["v1IdleReview"]["fold"] is True, "late Review and timeline pages")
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
        if name in ("recipe.json", "seed.bundle"):
            require(not url and hashlib.sha256((root / name).read_bytes()).hexdigest() == sha, name)
        elif not url:
            missing.append(name)
        elif args.release:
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
    downloads = {name: url for name, (url, _) in seen.items() if url and url.startswith(release_base)}
    require(downloads.keys() == release_files, "release file set")
    require(all(url.endswith("/" + name) for name, url in downloads.items()), "release file names")
    require(len({url.rsplit("/", 1)[0] for url in downloads.values()}) == 1, "release tag")
    print("Seed, recipe, Host Git pin, release file list and system prerequisites verified.")
    for name in sorted(missing):
        print("Missing HTTPS input", name)
    for problem in failed:
        print("Download failed", problem)
    unavailable = check_public_sources() if args.release else []
    for name in unavailable:
        print("Public source unavailable", name)
    return 1 if missing or failed or unavailable else 0


if __name__ == "__main__":
    sys.exit(main())
