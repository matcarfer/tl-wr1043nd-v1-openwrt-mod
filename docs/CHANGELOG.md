# Changelog

## 25.12.6-2 (2026-12-10)

- **Power:** 20 dBm by default, with a 24 dBm limit in Argentina ([details](POWER.md)).
- **Chromecast:** the router no longer kicks out devices that acknowledge data poorly (`disassoc_low_ack=0`).
- **Lighter:** minimal WiFi (`hostapd-mini`), no WiFi client, no WPA3, no `urngd` and no SSH client.
- **Version:** `cat /etc/ap-version` tells which one is installed.

[Comparison with the previous ones](BEFORE-AND-AFTER.md).

## 25.12.6 (2026-12-10)

First version installed on a real device.
