# Bundle Memory v0.1.0-rc.2 for Ubuntu 24.04 x86-64

One archive contains the prebuilt agent, Kitchen, the neutral memory seed and local installation tools. Download the named asset from the [rc.2 prerelease](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/tag/v0.1.0-rc.2). GitHub's automatic source archives do not include it.

| Verification | Value |
|---|---|
| File | `connectome-bundle-memory-v0.1.0-rc.2-ubuntu-24.04-x86_64.tar.gz` |
| Bytes | 453554401 |
| SHA-256 | `d5a0d078b923e210aee9ea3ec29db55ac03201103e08d126ad4fc571b4135190` |
| Media commit (bundle:main) | `05abeb2f63c90fad60b6d27da2609f9b928547c1` |
| Embedded template.yaml SHA-256 | `2a5e0ad88065c9201152694b9fba4ff999f425a7c77e1eb47870e37349ec30e6` |
| Kitchen | `5287078886b4b6c2bb2ece193e1f182974fa8266` |

The GitHub tag identifies the repository revision with these notes and the archive checksum. Kitchen reads a separate Git history inside `agent.bundle`. For installation, compare the archive's `COMMIT` and the template digest shown by Kitchen with the media values above. The root template and source pins in the repository belong to v0.1.0-rc.1.

## Verify and unpack

Compare the archive digest before extracting. Use Bash from the download directory with administrator help. Stop if any command fails. Use a new directory for the release.

```bash
file=connectome-bundle-memory-v0.1.0-rc.2-ubuntu-24.04-x86_64.tar.gz
printf '%s  %s\n' d5a0d078b923e210aee9ea3ec29db55ac03201103e08d126ad4fc571b4135190 "$file" | sha256sum -c -
```

Continue only if the result is OK.

```bash
base=/opt/connectome-bundle-memory-v0.1.0-rc.2
sudo mkdir -m 755 "$base"
sudo tar --no-same-owner -xzf "$file" -C "$base"
m="$base/connectome-bundle-memory"
(cd "$m" && sha256sum -c SHA256SUMS)
cat "$m/README.md"
```

## Install and update

Continue at **Install the service** in the extracted README with the same shell and a dedicated Linux account with a systemd user session. The installer can pause for an administrator to install OKFy from local media. Resume with the generated declaration. Keep the default stable service mode, connect with `kitchen chat` and type `/detach` to leave the agent running.

Keep the original media and back up your memory before updating. When a compatible successor is available on `bundle:main`, verify it in a separate directory and use the README's update steps with your existing declaration. Review the plan before applying it. Foreground installations made with `--tui` cannot use this service update path. Git-based v0.1.0-rc.1 installations have no in-place migration to this channel.

## What was tested

On a clean Ubuntu 24.04 x86-64 VM, the archive above passed offline interactive installation with synthetic provider settings, including the package pause and resume. Chat attached and detached without changing the service PID. Kitchen rejected damaged media without changing the installation. An offline update to a test successor preserved the memory pack's UID, a saved note and Git history. The test successor is excluded from this release.

These checks did not cover real provider login, model responses, optional Shell or Telegram connections, or long-term memory behavior.
