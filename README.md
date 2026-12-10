<h1 align="center">TL-WR1043ND v1: access point and switch</h1>

<h2 align="center"><a href="https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/wr1043nd-v1-ap-sysupgrade.bin">⬇ Download the latest firmware</a></h2>

<p align="center">
  <b>English</b> · <a href="README.es.md">Español</a><br><br>
  <a href="https://cafecito.app/matcarfer">☕ Cafecito</a> · <a href="https://link.mercadopago.com.ar/matcarfer">💙 Mercado Pago</a> · <a href="https://ko-fi.com/matcarfer">☕ Ko-fi</a> · <a href="https://www.patreon.com/matcarfer">❤ Patreon</a> · <a href="https://github.com/sponsors/matcarfer">💖 GitHub Sponsors</a><br><br>
OpenWrt stripped to the minimum: turns a TP-Link TL-WR1043ND v1 into a portable WiFi access point. Open source.<br>
<b>TL-WR1043ND v1 only</b> (8 MB flash, 32 MB RAM). Tested on real hardware.
</p>

<p align="center">
  <img src="docs/router.jpg" width="70%" alt="TP-Link TL-WR1043ND v1">
</p>

**How to use it:** plug any of its 5 ports into the local router. It gets its IP by DHCP and provides WiFi.

| Included | Not included |
|---|---|
| 2.4 GHz WiFi with WPA2, 20 or 40 MHz | Web interface |
| 5-port gigabit switch | Firewall, NAT, DHCP server |
| SSH access | USB or package manager |

> **Do not connect it directly to a modem or the internet:** it has no firewall. Always place it behind another router.

## Install

The router must already run OpenWrt. Takes about 10 minutes.

1. Back up the `u-boot` and `art` partitions first ([rescue plan](docs/RESCUE.md)).
2. Copy the firmware and check its SHA-256: `scp -O wr1043nd-v1-ap-sysupgrade.bin root@ROUTER_IP:/tmp/fw.bin`
3. Install it: `sysupgrade -n /tmp/fw.bin`. **Do not cut the power.** This erases the previous configuration.
4. Log in over SSH (`ssh root@NEW_IP`), then run `passwd` and `wifi-ap`.

> WiFi starts disabled and `root` has **no password**. Set one as soon as you log in.

**Rescue IP:** `192.168.77.1` (set your PC to `192.168.77.2`, mask `255.255.255.0`).

## Documentation

| Document | What for |
|---|---|
| **[User guide](docs/GUIDE.md)** | Log in, change WiFi name, password, channel, width and IP, troubleshooting |
| [Transmit power](docs/POWER.md) | Current power, the limit, and whether raising it helps |
| [Before and after](docs/BEFORE-AND-AFTER.md) | Official, mod v1 and mod v2: speed, RAM, CPU and what was removed |
| [Tests](docs/TESTS.md) | What was tested, with results |
| [Rescue plan](docs/RESCUE.md) | If the router does not boot or cannot be found |
| [Updating](docs/UPDATING.md) | Build it again when a new OpenWrt comes out |
| [Technical notes](docs/TECHNICAL.md) | How it is made and how to build it |
| [Changelog](docs/CHANGELOG.md) | What each version brings |
| [To do](docs/TODO.md) | What is left |

## License

[GPL-2.0](LICENSE), same as OpenWrt. By Matías Ferrero ([matcarfer](https://github.com/matcarfer)). Not affiliated with TP-Link or the OpenWrt project. No warranty.
