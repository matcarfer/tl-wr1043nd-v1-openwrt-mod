# Technical notes

## Hardware

| | |
|---|---|
| Model | TP-Link TL-WR1043ND v1 (`tplink,tl-wr1043nd-v1`) |
| CPU | Atheros AR9132, MIPS 24Kc at 400 MHz |
| RAM / flash | 32 MB / 8 MB |
| WiFi | AR9100 + AR2133, 802.11n 2.4 GHz, 3 antennas (2 streams, up to 300 Mbps) |
| Switch | Realtek RTL8366RB, 5 gigabit ports |

## Versions

| | |
|---|---|
| Mod | 25.12.6-2 |
| OpenWrt | 25.12.6, `r33311-981c978eff`, `ath79/generic` |
| Kernel | 6.12.112 |
| WiFi | mac80211/ath9k 6.18.55, `hostapd-mini` |
| SSH | Dropbear 2025.89 |

Full list: [packages](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/packages.txt) and [build configuration](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/config.txt).

## Partitions

| | Name | Size | |
|---|---|---|---|
| mtd0 | `u-boot` | 128 KB | Bootloader. **Do not touch** |
| mtd1 | `firmware` | 8000 KB | Contains the next three |
| mtd2 | `kernel` | 1.9 MB | |
| mtd3 | `rootfs` | 5.9 MB | SquashFS, read-only; includes `rootfs_data` |
| mtd4 | `rootfs_data` | 4.1 MB | JFFS2: the settings |
| mtd5 | `art` | 64 KB | WiFi calibration, unique per device. **Do not touch** |

## Network

- The switch puts all 5 ports (0 = WAN, 1 to 4 = LAN) in VLAN 1, with the CPU on port 5, tagged.
- `br-lan` joins `eth0.1` and the WiFi (`phy0-ap0`).
- `lan` uses DHCP; `rescate` ("rescue") adds `192.168.77.1/24` on the same bridge.
- **There is no firewall:** SSH listens on every port and on the WiFi. It is the only open service.
- No STP: two cables to the same router create a loop.

## Project files

| File | What it does |
|---|---|
| [`config.seed`](../config.seed) | Which packages go in and which do not |
| [`files/etc/config/network`](../files/etc/config/network) | Network and switch |
| [`files/etc/uci-defaults/90-ap`](../files/etc/uci-defaults/90-ap) | First boot: name, time zone, country |
| [`parches/wireless-regdb/`](../parches/wireless-regdb/) | Transmit power limit for Argentina: 24 dBm |
| [`files/usr/bin/wifi-ap`](../files/usr/bin/wifi-ap) | WiFi assistant |
| [`files/usr/bin/ip-ap`](../files/usr/bin/ip-ap) | IP assistant |
| [`emulador/`](../emulador/) | QEMU configuration and test |

## Building

The steps are in [Updating](UPDATING.md). What [`build.yml`](../.github/workflows/build.yml) does, in about an hour:

1. Picks the latest stable OpenWrt, or the one requested, and downloads it by its tag.
2. Copies `files/`, applies `config.seed` and adds `low_mem small_flash`, OpenWrt's settings for low-memory devices.
3. Stops if a requested package is missing or an excluded one got in.
4. Builds two images: the router's and an equivalent one for QEMU (Malta board).
5. Runs [`probar.py`](../emulador/probar.py) in the emulator.
6. If it all passes, creates a draft release.

The release takes OpenWrt's number; if that one exists already, it adds `-2`, `-3` and so on.

`sysupgrade.bin` installs from OpenWrt; `factory.bin` is only for rescue over TFTP or serial cable.

## Buttons

- **Reset:** up to 1 second, restarts; 5 or more, erases the settings.
- **QSS:** no function, except entering failsafe mode during boot.

## Source code

The included programs come from OpenWrt and its projects, unmodified except for the [power limit](../parches/wireless-regdb/). Get them with the [`v25.12.6`](https://github.com/openwrt/openwrt/tree/v25.12.6) tag; their sources are at [sources.openwrt.org](https://sources.openwrt.org/). This repo rebuilds the image. The ones in `rescue/` are the official [OpenWrt 22.03.7](https://downloads.openwrt.org/releases/22.03.7/targets/ath79/generic/) images.
