# Changelog

## 25.12.6-2 (in preparation)

- **Power:** 20 dBm by default, with a 24 dBm limit in Argentina ([details](POWER.md)).
- **Chromecast:** the router no longer kicks out devices that acknowledge data poorly (`disassoc_low_ack=0`).
- **Lighter:** minimal WiFi (`hostapd-mini`), no WiFi client, no `urngd` and no SSH client.
- **Version:** `cat /etc/ap-version` tells which one is installed.

## 25.12.6 (2026-12-10)

First version installed on a real device.
