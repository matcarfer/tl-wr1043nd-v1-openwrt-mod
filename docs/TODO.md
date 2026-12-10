# To do

**As of 2026-12-10:** 25.12.6-2 is installed and working on a real device. See the [tests](TESTS.md).

## Security fix pending

Kernel 6.12.112 lacks the fix for **CVE-2026-98432**, a flaw in how the kernel handles incoming TCP connections. Linux fixed it in [6.12.113](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.113). OpenWrt already has it in its development branch, but not in a stable release as of today (25.12.6 is the latest).

- **Who could reach it:** someone already on the WiFi or the local network, since SSH is listening. The official 22.03.7 lacks the fix too.
- **Until then:** do not expose it to the internet, and do not share the WiFi with strangers.
- **Solution:** [update](UPDATING.md) when OpenWrt releases a stable version with 6.12.113 or later. There is no rush: this device is used on a guest network.

## Still to test

1. Continuous use for 24 to 48 hours, watching `uptime` (no restarts by itself) and `free`.
2. A Chromecast for at least a day.
3. The low speed on the phone: repeat with Bluetooth off.
4. The other four ports and the Reset button.

## Next build

Cosmetic: `wifi-ap` and `ip-ap` prompts, code comments and emulator test in English.

**Ruled out:** unused kernel drivers, NTP, IPv6 and kernel messages. Also no web interface, NAS, USB, WPA3 or QSS button function.
