# OpenWrt 25.12.6 in the emulator

| Test | Result | Detail |
|---|---|---|
| Boots with 32 MB | OK | 6.12.112 |
| IP by DHCP | OK | |
| Rescue IP | OK | |
| WiFi off from the factory | OK | |
| SSH | OK | |
| wifi-ap finishes correctly | OK | |
| wifi-ap: 20 MHz by default | OK | |
| wifi-ap: rejects a short password | OK | |
| A client connects (WPA2, 20 MHz) | OK | |
| wifi-ap: switches to 40 MHz | OK | |
| A client connects (40 MHz) | OK | |
| 3 transfers at once | OK | |
| Upload a 5 MB firmware to /tmp | OK | |
| ip-ap: fixed IP | OK | |
| Reaches the main router | OK | |
| ip-ap: rejects an invalid IP | OK | |
| ip-ap: back to DHCP | OK | |
| No memory errors | OK | 0 |
| WiFi keeps working without the client | OK | |

| RAM (KB) | Total | Free | Available |
|---|---|---|---|
| Just booted | 23752 | 5112 | 9000 |
| WiFi on | 23752 | 4248 | 8256 |
| 3 transfers at once | 23752 | 4188 | 8228 |
| With a 5 MB firmware in /tmp | 23752 | 1420 | 3864 |
| At the end | 23752 | 5004 | 7716 |
| Access point only | 23752 | 5616 | 8528 |
| Without the WiFi client | 23752 | 5360 | 8364 |
| Without the WiFi client or urngd | 23752 | 6172 | 9192 |
