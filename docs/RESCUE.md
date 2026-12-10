# Rescue plan

To go back to **official OpenWrt 22.03.7**, the last official version for the TL-WR1043ND v1. The files are in [rescue/](../rescue/):

| File | When to use it |
|---|---|
| `22.03.7-sysupgrade.bin` | The router still answers over SSH |
| `22.03.7-factory.bin` | The router does not boot (TFTP or serial cable) |

They are already verified against the official SHA-256 ([SHA256SUMS.txt](../rescue/SHA256SUMS.txt)).

**Never erase or write the `u-boot` and `art` partitions.** Without `u-boot` there is no network rescue. Without `art` there is no WiFi.

## Before installing

Replace `192.168.1.1` with the router's IP if it is different. The commands are for PowerShell.

1. **Check whether it has network rescue** (step 3 below). On the router:

   ```sh
   strings /dev/mtd0ro | grep tp_recovery
   ```

   If it shows `wr1043nv1_tp_recovery.bin`, it has it. If it shows nothing, the last resort is the serial cable: have one at hand. If it says `not found`, look at the label: `Ver. 1.8` and later have it.
2. **Make the backups on the router:**

   ```powershell
   ssh root@192.168.1.1 'for p in u-boot art; do n=$(grep -w $p /proc/mtd | cut -d: -f1); cat /dev/${n}ro > /tmp/$p.bin; done; sysupgrade -b /tmp/config.tar.gz; ls -l /tmp/*.bin /tmp/config.tar.gz'
   ```

   It must show `u-boot.bin` with 131072 bytes and `art.bin` with 65536.
3. **Download them to the PC** and keep them safe. `art.bin` is unique to each device, and `config.tar.gz` contains the WiFi password. **Do not publish or share them:**

   ```powershell
   scp -O root@192.168.1.1:/tmp/u-boot.bin root@192.168.1.1:/tmp/art.bin root@192.168.1.1:/tmp/config.tar.gz .
   ```
4. **Keep the `rescue` folder downloaded on the PC**, in case you must recover without internet.

## If something goes wrong

Follow in order. Always wait **5 minutes** after installing before giving it up for dead.

### 1. It boots, but I cannot find it

Connect the PC by cable, with IP `192.168.77.2` and mask `255.255.255.0`, and log in at the rescue IP:

```powershell
ssh root@192.168.77.1
```

From there, fix the configuration or erase it all with `firstboot -y && reboot`.

### 2. Still no answer: failsafe mode

1. PC by cable to a **LAN** port, with IP `192.168.1.2` and mask `255.255.255.0`.
2. Plug in the router and, when **SYS** starts blinking, press **QSS** several times until it blinks faster.
3. Log in with `ssh root@192.168.1.1`. Then, one of these:
   - **Erase the configuration:** `mount_root && firstboot -y && reboot -f`
   - **Go back to 22.03.7:** from another window, in the `rescue` folder:

     ```powershell
     scp -O 22.03.7-sysupgrade.bin root@192.168.1.1:/tmp/fw.bin
     ```

     and on the router, comparing the result with `SHA256SUMS.txt` first:

     ```sh
     sha256sum /tmp/fw.bin
     sysupgrade -n /tmp/fw.bin
     ```

This mode is also the safest way to go back even when everything works, because it is when the most RAM is free.

### 3. It does not boot: network rescue (TFTP)

Only if the `u-boot` allows it (see "Before installing"). It is documented, but was not tested.

1. Rename `22.03.7-factory.bin` to **`wr1043nv1_tp_recovery.bin`**.
2. PC by cable to a **LAN** port, with IP `192.168.0.66` and mask `255.255.255.0`.
3. Open a TFTP server (Tftpd64) in that file's folder and allow it in the Windows firewall.
4. With the router off, hold **Reset**, plug it in and release after a few seconds.
5. The lights blink while it loads. **Do not cut the power.** It boots by itself, at `192.168.1.1`.

### 4. Last resort: serial cable

You must open it and use a **3.3 V** USB-TTL adapter (a 5 V one can burn it), at 115200 8N1. On some v1 units the RX pin must be bridged with resistor R362.

1. PC with IP `192.168.0.5`, a TFTP server, and `22.03.7-factory.bin` renamed to `firmware.bin`.
2. When `Autobooting in 1 seconds` appears, type `tpl`.
3. Run one at a time. **If `tftpboot` does not report 8126464 bytes (`7c0000` hex) received, stop:**

   ```
   tftpboot 0x81000000 firmware.bin
   erase 0xbf020000 +7c0000
   cp.b 0x81000000 0xbf020000 0x7c0000
   bootm 0xbf020000
   ```

These sizes match the file kept here: do not use them with another firmware.
