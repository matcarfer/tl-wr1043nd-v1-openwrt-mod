# Before and after

Three firmwares on the same device: the official OpenWrt it had, the first version of this mod, and the current one. Measured on 2026-12-10.

**In short:** the big change is official to v1: newer, smaller and with fewer open services. From v1 to v2 the gains are small: some RAM and storage, plus power and Chromecast settings. **Speed and CPU did not change** between v1 and v2.

## Numbers

| | Official | Mod v1 | Mod v2 |
|---|---|---|---|
| Version | OpenWrt 22.03.7 | 25.12.6 | 25.12.6-2 |
| Linux kernel | 5.10.221 | 6.12.112 | 6.12.112 |
| Installed packages | 134 | 75 | **73** |
| Firmware file | 6.1 MB | 4.4 MB | **3.9 MB** |
| Storage for settings | 2.0 MB | 3.6 MB | **4.1 MB** |
| Total usable RAM | 24.3 MB | 25.4 MB | 25.4 MB |
| Available RAM, WiFi on | 7.8 MB | 11.2 MB | **11.6 MB** |
| WiFi speed from a laptop | Not measured | 68 Mbps | 71 Mbps |
| Main router, same moment | Not measured | 65 Mbps | 76 Mbps |
| CPU moving data, downloading | Not measured | 40% | 41% |
| Idle CPU | Not measured | 96% free | 97% free |

How to read it:

- **Speed:** the v1 and v2 difference is normal variation; the main router varied more. Nothing proves that the mod is faster than the official firmware, because that one was not measured.
- **RAM:** v1 and v2 are the average of six readings between speed tests. It varies a lot: v1 dropped to 6.2 MB at rest and v2 to 5.7 MB while downloading. The official figure is one reading.
- **Packages:** the official count is for the standard image.

## Security

| | Official | Mod v1 and v2 |
|---|---|---|
| Support | [Ended in July 2024](https://openwrt.org/releases/22.03/notes-22.03.7) | Supported branch |
| SSH server | Dropbear 2022.82 | Dropbear 2025.89 |
| Open services | SSH and web; DNS and DHCP if enabled | **SSH only** |
| Firewall | Available | None: use it behind another router |

WiFi is still WPA2, so its encryption is the same. Known issue: the kernel lacks one important fix ([details](TODO.md#security-fix-pending)).

## What was removed

**From official to v1**

| Removed | What it did | What you lose |
|---|---|---|
| LuCI, `uhttpd` | Web interface | Everything is done over SSH |
| `firewall4`, `nftables` | Firewall and NAT | It cannot be connected directly to the internet |
| `dnsmasq`, `odhcpd` | Handed out IPs and DNS | The main router does it |
| `ppp`, `odhcp6c` | Modem and IPv6 connections | Nothing on an access point |
| USB drivers | Disks and printers | The USB port |
| `opkg` | Installed programs | It must be rebuilt to add anything |
| Certificates and download tools | HTTPS downloads from the router | Nothing in normal use |
| Debugging options | Finding kernel bugs | Less detailed error reports |

**From v1 to v2**

| Removed | What it did | What you lose |
|---|---|---|
| `wpad-basic-mbedtls`, replaced by `hostapd-mini` | WiFi access point and client | Joining another WiFi and WPA3; the access point stays |
| `libmbedtls` | Encryption for the above | Nothing |
| `urngd` | Extra source of random numbers | The kernel already provides them |
| SSH client (`dbclient`) | Connecting from the router to others | Logging in **to** the router and `scp` still work |

## What was added

- **v1:** `wifi-ap` and `ip-ap` assistants, rescue IP, automatic IP, and all 5 ports as a switch.
- **v2:** 20 dBm by default with a 24 dBm limit in Argentina, `disassoc_low_ack=0` for Chromecast, and `/etc/ap-version`.

## What stayed the same

The bootloader (`u-boot`) and the WiFi calibration (`art`): neither installation writes to them.

## Going back

With the official OpenWrt 22.03.7 kept in [rescue/](../rescue/), following the [rescue plan](RESCUE.md).
