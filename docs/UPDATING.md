# Updating to a new OpenWrt version

Everything is built on GitHub, with nothing to install on the PC. No file needs editing. Tested from start to finish on 2026-12-10: it took 58 minutes.

1. Open [Actions → Build firmware](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/actions/workflows/build.yml) and press **Run workflow**. Leave the version empty to get the latest stable one.
2. Wait about an hour until it turns green. It builds the firmware and tests it in an emulator.
3. Open [Releases](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases), download `sysupgrade.bin` from the **draft** (only the owner sees it) and [install it](GUIDE.md#installing-the-firmware).
4. If it works, edit the draft, press **Publish release** and delete the previous release. The download links point to the new one by themselves.

The emulator does not test the real radio or switch. That is why step 3 comes before publishing.

## From a terminal

```
gh workflow run build.yml
gh run watch
```

For a particular version: `gh workflow run build.yml -f version=25.12.7`

## If it turns red

Open the run: the cause is in the failed step. No draft is created.

| Where | Likely cause | What to do |
|---|---|---|
| `version` | The version does not exist | Check the number |
| `Configure` | OpenWrt renamed or removed a package | Fix the line it names in [`config.seed`](../config.seed) |
| `Build` | A download failed, or the image no longer fits in 8 MB | **Re-run failed jobs**; if it repeats, remove packages |
| `test` | Something stopped working | Read the table in the run summary |

A warning about the **24 dBm patch** does not stop the build: the power limit goes back to OpenWrt's own for Argentina.

A new series (for example, from 25.12 to 26.x) is the one most likely to need fixes. OpenWrt may also drop 32 MB devices some day; then the last release stays.
