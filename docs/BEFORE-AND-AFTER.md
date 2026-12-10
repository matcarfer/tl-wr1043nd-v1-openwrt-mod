# Before and after

Comparison on the same device, on 2026-12-10.

**In short:** it went from an old, complete version to a current, minimal one. It gained storage and some RAM, and lost the web interface.

## Numbers

| | Before | After |
|---|---|---|
| OpenWrt | official 22.03.7 | stripped 25.12.6 |
| Linux kernel | 5.10 | 6.12.112 |
| Total usable RAM | 24.3 MB | 25.4 MB |
| Available RAM, WiFi on | 7.8 MB | 9.2 MB right after boot; between 6.2 and 11.5 MB later |
| Storage for settings | 2.0 MB (1.7 free) | 3.6 MB (3.3 free) |

The "before" figure is a single reading, 14 minutes after power-on. The "after" RAM varies a lot ([details](TESTS.md#unexplained)), so treat the gain as approximate.

**Speed was not measured before:** it cannot be claimed that the WiFi is faster than with the previous firmware.

## Features

| | Before | After |
|---|---|---|
| Web interface (LuCI) | Yes | No: SSH is used |
| Ports | 4 LAN plus a separate WAN | All 5 equal, as a switch |
| IP | Fixed | Automatic, plus a rescue one |
| IPv6 for management | Yes | Not configured; link-local only |
| Installing packages | Yes (`opkg`) | No: it must be rebuilt |
| Firewall, NAT and DHCP | Configurable | Not included |
| `wifi-ap` and `ip-ap` assistants | No | Yes |

## What stayed the same

- The bootloader (`u-boot`) and the WiFi calibration (`art`): verified byte by byte with SHA-256.
- The device name, login password and WiFi settings, entered again by hand (40 MHz, channel 7, 18 dBm).

## Going back

With the official OpenWrt 22.03.7 kept in [rescue/](../rescue/), following the [rescue plan](RESCUE.md).
