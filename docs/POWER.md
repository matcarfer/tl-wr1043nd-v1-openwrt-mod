# Transmit power

**In short:** the default is 20 dBm and the limit is 24, though the tested device only reaches 21. More power gives a bit more range, not more speed up close.

## Changing it

```
uci set wireless.radio0.txpower='20'
uci commit wireless
wifi reload
iw dev
```

The last command shows the resulting power (`txpower`). It is what the driver reports, not a measurement.

| dBm | Milliwatts |
|---|---|
| 18 | 63 |
| 20 | 100 |
| 24 | 251 |

**On the tested device, asking for 24 gave 21 dBm** (as reported by the driver, on channel 7 at 40 MHz): raising it from 20 gains 1 dB at most there.

On version 25.12.6 the limit is 20. The 24 dBm limit starts with **25.12.6-2**.

## Why 24

- **The hardware:** the [OpenWrt wiki](https://openwrt.org/toh/tp-link/tl-wr1043nd) lists 24 dBm as the v1's maximum. Going higher makes no sense.
- **The rules:** in Argentina, [Resolution 581/2018](https://argentina.gob.ar/normativa/314174_res581_pdf/archivo) allows 30 dBm at the transmitter output and 36 dBm including the antenna, between 2400 and 2483.5 MHz.
- **OpenWrt:** it ships 20 dBm for Argentina. Version 25.12.6-2 raises that to 24 without declaring another country.

This summarises the rule and is not legal advice. Outside Argentina, follow your own country's rules.

## Is raising it worth it?

- **Up close, no.** It can be worse: more heat, more disturbance to neighbours, and a signal that overloads the other device.
- **Far away, maybe.** But the phone also has to reach the router, and its power does not change.

Go step by step (20, 22, 24) and keep the lowest value that works well.

## Limits by country at 2.4 GHz

From the [Linux database](https://git.kernel.org/pub/scm/linux/kernel/git/wens/wireless-regdb.git/plain/db.txt), checked on 2026-12-10. For reference only: no country makes this router exceed its own maximum.

| Limit | Countries |
|---|---|
| 36 dBm | Australia, Canada, Costa Rica, Hong Kong, New Zealand, Panama |
| 33 dBm | Kenya |
| 30 dBm | United States, Brazil, Ecuador, Venezuela, India, Puerto Rico, Taiwan, Nicaragua and others |
| 27 dBm | Guatemala, Indonesia, Malaysia |
| 23 dBm | Brunei, South Korea, Cuba, Macao, Singapore, Sri Lanka, Vietnam |
| 20 dBm | Argentina, Bolivia, Chile, Paraguay, Uruguay, Spain and almost all others |
