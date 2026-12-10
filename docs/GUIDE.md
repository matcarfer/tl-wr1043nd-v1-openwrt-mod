# User guide

Everything is done by typing commands over SSH: there is no web interface. Copy and paste, replacing the parts in CAPITALS.

- [Logging in](#logging-in)
- [Changing the WiFi](#changing-the-wifi): name, password, channel, 20 or 40 MHz, power
- [Changing the IP or the router password](#changing-the-ip-or-the-router-password)
- [Troubleshooting](#troubleshooting)
- [Installing the firmware](#installing-the-firmware)

## Using it somewhere else

1. Plug **a single cable** from any of its ports into the local router.
2. Plug in the power and wait 1 or 2 minutes.
3. Connect to the WiFi with the usual name and password.

All 5 ports are equal, including the one labelled WAN, and the spare ones work as a switch. Do not run two cables to the same router: that creates a loop and takes the network down.

## Logging in

1. Open **PowerShell** on Windows or a **terminal** on Linux or Mac, connected to the same network.
2. Find the IP: open the main router's page and look for `WR1043ND` in the device list.
3. Type:

   ```
   ssh root@ROUTER_IP
   ```

4. The first time, it asks whether you trust it: type `yes`.
5. Type the password. **Nothing shows while you type**: that is normal.

To leave: `exit`.

### If you do not know the IP

The router always answers at **`192.168.77.1`** too:

1. Connect the PC by cable to any of its ports.
2. Set the PC to IP `192.168.77.2`, mask `255.255.255.0`:
   - **Windows:** Settings → Network & internet → Ethernet → IP assignment → Edit → Manual → IPv4. Leave the gateway empty.
   - **Linux:** `sudo ip addr add 192.168.77.2/24 dev INTERFACE_NAME`
3. Log in with `ssh root@192.168.77.1`.
4. When done, set the PC back to automatic (DHCP).

### If it says "REMOTE HOST IDENTIFICATION HAS CHANGED"

This is normal after installing the firmware. Delete the old identification and log in again:

```
ssh-keygen -R ROUTER_IP
```

## Changing the WiFi

### The easy way: `wifi-ap`

```
wifi-ap
```

It asks for the name, password, channel (1, 6 or 11) and width (20 or 40 MHz), and applies them. It asks for everything each time, in Spanish. The WiFi drops for a few seconds while it applies.

### Changing one thing

Make the change and **then always** run these two lines, which save and apply it:

```
uci commit wireless
wifi reload
```

| What | Command |
|---|---|
| Network name (SSID) | `uci set wireless.default_radio0.ssid='NAME'` |
| Password (8 to 63 characters) | `uci set wireless.default_radio0.key='PASSWORD'` |
| Channel | `uci set wireless.radio0.channel='6'` |
| 20 MHz | `uci set wireless.radio0.htmode='HT20'` |
| 40 MHz | `uci set wireless.radio0.htmode='HT40'` |
| 40 MHz even with neighbours | `uci set wireless.radio0.noscan='1'` |
| [Power](POWER.md) in dBm (up to 24; up to 20 on 25.12.6) | `uci set wireless.radio0.txpower='20'` |
| Turn WiFi off | `uci set wireless.radio0.disabled='1'` |
| Turn WiFi on | `uci set wireless.radio0.disabled='0'` |
| Hide the name | `uci set wireless.default_radio0.hidden='1'` |

Keep the single quotes. If the name or password contains a single quote, use `wifi-ap`.

**Example:** switch to channel 11 at 20 MHz.

```
uci set wireless.radio0.channel='11'
uci set wireless.radio0.htmode='HT20'
uci commit wireless
wifi reload
```

### 20 or 40 MHz? Which channel?

| | 20 MHz | 40 MHz |
|---|---|---|
| Link speed | up to 130–144 Mbps | up to 270–300 Mbps |
| With many neighbours | more stable | more interference |

- **Start with 40 MHz.** If it is unstable, try 20.
- **Channels:** 1, 6 or 11, whichever has fewer strong networks. An app such as WiFi Analyzer shows them.
- 40 MHz takes almost half the band, so it always overlaps some neighbour.
- Real speed is less than half the link speed: between 60 and 110 Mbps in the tests.

### Checking the current state

```
uci show wireless
iw dev
```

The first shows what is saved, **including the password**: do not share it. The second shows what is on the air. To see who is connected and how fast:

```
iw dev phy0-ap0 station dump
```

## Changing the IP or the router password

| What | Command |
|---|---|
| Login password (not the WiFi one) | `passwd` |
| Fixed IP | `ip-ap`, then enter IP, mask and main router |
| Back to automatic IP | `ip-ap`, then Enter |
| Restart | `reboot` |
| Show RAM | `free` |
| Show the log | `logread` |

**If you carry it around, keep the IP automatic.** A fixed IP from one network does not work in another. If that happens, log in at `192.168.77.1`.

### Device name

```
uci set system.@system[0].hostname='NAME'
uci commit system
uci set network.lan.hostname='NAME'
uci commit network
reboot
```

## Factory settings of this firmware

| | Value |
|---|---|
| User | `root`, no password |
| IP | automatic, plus `192.168.77.1` for rescue |
| WiFi | off, country AR (Argentina) |
| Power | 20 dBm |
| Name | `WR1043ND` |
| Time | Argentina, from the internet |

Outside Argentina, set your own country. `wifi-ap` sets AR again each time it runs, so run this afterwards:

```
uci set wireless.radio0.country='US'
uci commit wireless
wifi reload
```

## Troubleshooting

**I forgot the login password.** With the router on, hold **Reset** for more than 5 seconds. It goes back to factory settings and everything must be set up again. A short press only restarts it. *According to the firmware; not tested on the device.*

**I cannot see the WiFi.** It is off from the factory. Log in by cable and run `wifi-ap`.

**I connect but there is no internet.** Check the cable to the local router. If you set a fixed IP, go back to automatic with `ip-ap`.

**It is slow:**

1. Repeat the test 2 or 3 times: the first one is usually lower.
2. Try another device. [It has happened](TESTS.md#speed) that a phone measured 28 Mbps and a laptop 70 on the same network.
3. Turn off the phone's Bluetooth, which uses the same band.
4. Change the channel or switch to 20 MHz.

**A Chromecast disconnects.** Change one thing at a time, with `uci commit wireless` and `wifi reload` after each, and test for a day:

1. Stop the router from kicking it out (already the default since 25.12.6-2): `uci set wireless.default_radio0.disassoc_low_ack='0'`
2. Switch to 20 MHz: `uci set wireless.radio0.htmode='HT20'`
3. Turn off U-APSD power saving: `uci set wireless.default_radio0.uapsd='0'`

To see what happened when it dropped: `logread | grep hostapd`. The phone and the Chromecast must be on the same network.

**It restarts by itself.** Run `uptime` (how long it has been on) and `logread`. The first thing to check is the power supply.

**It does not boot or cannot be found.** Follow the [rescue plan](RESCUE.md).

## Installing the firmware

The router must already run OpenWrt. **First, make the backups in the [rescue plan](RESCUE.md).** From the download folder:

1. Copy it to the router:

   ```
   scp -O wr1043nd-v1-ap-sysupgrade.bin root@ROUTER_IP:/tmp/fw.bin
   ```

2. Log in with `ssh root@ROUTER_IP` and check it:

   ```
   sha256sum /tmp/fw.bin
   sysupgrade -T /tmp/fw.bin && echo GOOD
   ```

   The first must match the `sysupgrade` line in [SHA256SUMS.txt](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/SHA256SUMS.txt), and the second must print `GOOD`.

3. Install it. **Do not cut the power.** The configuration is erased:

   ```
   sysupgrade -n /tmp/fw.bin
   ```

   The connection drops, with a message such as `Connection failed`: that is normal.
4. Wait 5 minutes and look for the new IP on the main router.
5. Log in (no password) and set it up with `passwd` and `wifi-ap`.
