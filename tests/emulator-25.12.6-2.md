# 25.12.6-2 in the emulator

| Test | Result | Detail |
|---|---|---|
| Boots with 32 MB | OK | 6.12.112 |
| IP by DHCP | OK |  |
| Rescue IP | OK |  |
| WiFi off from the factory | OK |  |
| Power: 20 dBm by default | OK |  |
| Does not kick devices out (disassoc_low_ack) | OK |  |
| No SSH client or urngd, with scp | OK |  |
| SSH | OK |  |
| wifi-ap finishes correctly | OK |  |
| wifi-ap: 20 MHz by default | OK |  |
| wifi-ap: rejects a short password | OK |  |
| A client connects (WPA2, 20 MHz) | OK |  |
| Power: 24 dBm limit in Argentina | OK |  |
| wifi-ap: switches to 40 MHz | OK |  |
| A client connects (40 MHz) | OK |  |
| 3 transfers at once | OK |  |
| Upload a 5 MB firmware to /tmp | OK |  |
| ip-ap: fixed IP | OK |  |
| Reaches the main router | OK |  |
| ip-ap: rejects an invalid IP | OK |  |
| ip-ap: back to DHCP | OK |  |
| No memory errors | OK |  |
| WiFi keeps working without the client | OK |  |

| RAM (KB) | Total | Free | Available |
|---|---|---|---|
| Just booted | 23752 | 5808 | 9120 |
| WiFi on | 23752 | 5180 | 8540 |
| 3 transfers at once | 23752 | 5060 | 8464 |
| With a 5 MB firmware in /tmp | 23752 | 1552 | 3760 |
| At the end | 23752 | 5916 | 8296 |
| Access point only | 23752 | 5912 | 8380 |
| Without the WiFi client | 23752 | 6252 | 8436 |
