# To do

**As of 2026-12-10:** 25.12.6 is installed and working on a real device. See the [tests](TESTS.md).

## Still to test

1. Continuous use for 24 to 48 hours, watching `uptime` (no restarts by itself) and `free`.
2. The low speed on the phone: repeat with Bluetooth off.
3. The other four ports and the Reset button.

## Version 25.12.6-2

In preparation, on the `firmware-2` branch ([what changes](CHANGELOG.md)). Left to do:

1. Pass the emulator tests. [Build in progress](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/actions/runs/48557047634), started on 2026-12-10.
2. Install it on the device and see whether the driver delivers 24 dBm.
3. Test a Chromecast for at least a day.

Meanwhile, the device runs 25.12.6 with 20 dBm and `disassoc_low_ack=0`, set by hand on 2026-12-10.

## Next build after that

Cosmetic, so it does not hold up 25.12.6-2:

1. `wifi-ap` and `ip-ap` prompts in English.
2. Code comments, build workflows and emulator test in English.

**Ruled out:** unused kernel drivers, NTP, IPv6 and kernel messages. Also no web interface, NAS, USB, WPA3 or QSS button function.
