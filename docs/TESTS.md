# Tests

Done on 2026-12-10. The first sections are for 25.12.6; [25.12.6-2 is at the end](#version-25126-2).

| Test | Result |
|---|---|
| [Emulator](#emulator) | All 19 passed |
| [Installation](#installation) | Good |
| [Restart and diagnostics](#restart-and-diagnostics) | Good |
| [Speed](#speed) | Same as the main router from a laptop; variable on a phone |
| Long-term use (24 to 48 hours) | **Pending** |

## Emulator

Before touching the device, it was tested in QEMU (MIPS 24Kc, 32 MB): boot, DHCP, rescue IP, SSH, WiFi at 20 and 40 MHz, fixed IP and memory. [Full results](../tests/emulator-25.12.6.md). It does not test the real radio or switch.

## Installation

1. Backup of `u-boot` and `art`, compared with the device by SHA-256.
2. Correct firmware SHA-256 in the router's RAM, and `sysupgrade -T` with no errors.
3. `sysupgrade -n`: it answered on the network two and a half minutes later.
4. `failed to sync jffs2 overlay` appeared on first boot. [It is harmless](#failed-to-sync-jffs2-overlay).

## Restart and diagnostics

| Test | Result |
|---|---|
| Comes back after a restart | Answered over SSH after 62 seconds |
| Keeps its settings | Yes |
| Written firmware | First 4 MB identical to the file (4.4 MB in size) |
| `u-boot` and `art` | Identical to the backups |
| Cable | 1 Gbps, no errors or drops |
| Ping to the device | 450 sent, 450 received (250 of them under load) |
| Internet from the device | 20 ms, no loss |
| Idle CPU | 96% free |
| CPU at about 130 Mbps | 77% busy |

The other four ports were not tested, as nothing was plugged in, nor was the Reset button.

## Speed

At 40 MHz on channel 7, with more than 15 networks around. The device linked at up to 300 Mbps with both the phone and the laptop, with no failed transmissions in the last tests.

**Laptop, downloading the same file over both networks:**

| Network | Mbps | Average |
|---|---|---|
| This device | 72, 75, 73, 70, 60, 60 | **68** |
| Main router (2.4 GHz WiFi) | 71, 64, 70, 69; 54 at the end | **66** |

**Phone, with fast.com, in order:**

| When | Mbps |
|---|---|
| Just connected | **28** |
| Next | 60, 80, 93, 91 |
| After renaming the network | **25** |
| Next | 94, 110, 92, 110 |
| After restarting the device | 51, 35, 69, 87, 87 |
| Main router, for comparison | 48, 66, 70 |
| Back on this device | **28, 37, 28** |

**Conclusion:** the device can deliver over 100 Mbps, and from the laptop it performs like the main router. The low readings only appeared on the phone.

## Unexplained

- **The phone's 25 to 37 Mbps.** The device was never recorded during one of those tests. During the fast ones it had CPU and RAM to spare. Still to be tested without Bluetooth.
- **Available RAM slowly drops and later recovers,** even with nobody connected (between 6.2 and 11 MB when idle). It did not keep falling over 18 minutes, so it does not look like a leak.
- **A single memory failure** (`page allocation failure`, 11 minutes after power-on, in the same minute the phone measured 25 Mbps): the WiFi lacked memory for one packet and kept working. It did not happen again in the 40 minutes after the restart.
- **`Watchdog has previously reset the system`** at boot. Both times the restart had been requested, so it is probably normal. It only matters if it restarts by itself.

## Version 25.12.6-2

| Test | Result |
|---|---|
| Emulator | All 23 passed ([results](../tests/emulator-25.12.6-2.md)) |
| Installation | Good; on the network in under two minutes |
| Settings after a restart | Kept |
| Login with no password, once one is set | Rejected |
| Memory failures | None in the first 16 minutes |
| Ping to the device | 100 sent, 100 received |
| Cable | 1 Gbps, no errors or drops |
| Power | 20 dBm; asking for 24, the driver reported 21 |

**Laptop, same download as before:**

| Network | Mbps | Average |
|---|---|---|
| This device | 83, 73, 61, 67, 67, 75 | **71** |
| Main router (2.4 GHz WiFi) | 77, 74, 81; 71 at the end | **76** |

### `failed to sync jffs2 overlay`

**Harmless.** It appears once, on the first boot after installing. Nothing is lost.

1. On first boot, OpenWrt prepares the storage and keeps the settings in RAM meanwhile.
2. It then [copies them to storage, twice](https://github.com/openwrt/fstools/blob/master/libfstools/overlay.c). The first copy works.
3. The second tries to copy the markers of the setup files that were already used and deleted. Linux does not allow creating those markers by hand, so `cp` fails on them and OpenWrt shows the warning.

Reproduced on the device: only those 12 markers failed, and all the settings were intact. The cause is in OpenWrt, not in this mod, so it was left alone.

### The router stops answering after switching networks

When the laptop moved from this device's WiFi to the main router's, it could not reach this device for a while: 45 seconds one time, over three minutes others. Internet kept working.

The switch counters showed that this device was sending every reply out of the cable, with no drops, so they were lost in the main router. It most likely still remembered the laptop on its old connection. **It is not a fault in this firmware.** If it happens, wait a few minutes or restart the main router.
