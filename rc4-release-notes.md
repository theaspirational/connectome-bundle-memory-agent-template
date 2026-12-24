Bundle Memory for Ubuntu 24.04 x86-64 now writes each Memory Review as one Git commit, retries stretches of conversation that no Review could credit, and splits long notes without losing text.

**For a fresh installation**, download [the prebuilt archive](https://github.com/theaspirational/connectome-bundle-memory-agent-template/releases/download/v0.1.0-rc.4/connectome-bundle-memory-v0.1.0-rc.4-ubuntu-24.04-x86_64.tar.gz). Prepare Bun 1.5.0 or later and CPython 3.12 with `venv`. The other three release files support the separate Git installation, which also uses five unchanged files of rc.3.

Verify the archive before unpacking it.

```bash
printf '%s  %s\n' 62499f19168c8f64faa355086c629bb95c7fcfeb73c8f2a6d8ab1970160758a7 connectome-bundle-memory-v0.1.0-rc.4-ubuntu-24.04-x86_64.tar.gz | sha256sum -c -
```

**Upgrading from rc.3** requires a full cold copy first. Do not start rc.3 again on data that rc.4 has changed. Follow the [release notes](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.4/releases/v0.1.0-rc.4/RELEASE-NOTES.md#upgrade-from-rc3) and the update instructions inside the archive.

**Test coverage and known risk.** A clean install and an update from rc.3 passed with this archive in isolated Ubuntu 24.04 systems with a simulated provider. We did not test rollback, power loss, the Git installation of this release, or Shell and Telegram in this archive.

[All four SHA-256 checksums](https://github.com/theaspirational/connectome-bundle-memory-agent-template/blob/v0.1.0-rc.4/releases/v0.1.0-rc.4/SHA256SUMS)
