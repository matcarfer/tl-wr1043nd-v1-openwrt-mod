# Documento técnico

## Hardware

| | |
|---|---|
| Modelo | TP-Link TL-WR1043ND v1 (`tplink,tl-wr1043nd-v1`) |
| CPU | Atheros AR9132, MIPS 24Kc a 400 MHz |
| RAM / flash | 32 MB / 8 MB |
| WiFi | AR9100 + AR2133, 802.11n 2,4 GHz, 3 antenas (2 flujos, hasta 300 Mbps) |
| Switch | Realtek RTL8366RB, 5 puertos gigabit |

## Versiones

| | |
|---|---|
| Mod | 25.12.6-2 |
| OpenWrt | 25.12.6, `r33311-981c978eff`, `ath79/generic` |
| Kernel | 6.12.112 |
| WiFi | mac80211/ath9k 6.18.55, `hostapd-mini` |
| SSH | Dropbear 2025.89 |

Lista completa: [paquetes](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/packages.txt) y [configuración de compilación](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/config.txt).

## Particiones

| | Nombre | Tamaño | |
|---|---|---|---|
| mtd0 | `u-boot` | 128 KB | Arranque. **No tocar** |
| mtd1 | `firmware` | 8000 KB | Contiene las tres siguientes |
| mtd2 | `kernel` | 1,9 MB | |
| mtd3 | `rootfs` | 5,9 MB | SquashFS, solo lectura; incluye `rootfs_data` |
| mtd4 | `rootfs_data` | 4,1 MB | JFFS2: la configuración |
| mtd5 | `art` | 64 KB | Calibración del WiFi, única por equipo. **No tocar** |

## Red

- El switch pone los 5 puertos (0 = WAN, 1 a 4 = LAN) en la VLAN 1, con la CPU en el puerto 5 etiquetado.
- `br-lan` une `eth0.1` con el WiFi (`phy0-ap0`).
- `lan` es DHCP; `rescate` agrega `192.168.77.1/24` sobre el mismo puente.
- **No hay firewall:** SSH escucha en todos los puertos y en el WiFi. Es el único servicio abierto.
- Sin STP: dos cables al mismo router arman un bucle.

## Archivos propios

| Archivo | Qué hace |
|---|---|
| [`config.seed`](../../config.seed) | Qué paquetes entran y cuáles no |
| [`files/etc/config/network`](../../files/etc/config/network) | Red y switch |
| [`files/etc/uci-defaults/90-ap`](../../files/etc/uci-defaults/90-ap) | Primer arranque: nombre, zona horaria, país |
| [`parches/wireless-regdb/`](../../parches/wireless-regdb/) | Tope de potencia de Argentina: 24 dBm |
| [`files/usr/bin/wifi-ap`](../../files/usr/bin/wifi-ap) | Asistente de WiFi |
| [`files/usr/bin/ip-ap`](../../files/usr/bin/ip-ap) | Asistente de IP |
| [`emulador/`](../../emulador/) | Configuración y prueba en QEMU |

## Compilar

Los pasos están en [Actualizar](ACTUALIZAR.md). Lo que hace [`build.yml`](../../.github/workflows/build.yml), en cerca de una hora:

1. Elige el último OpenWrt estable, o el que se pida, y lo baja por su etiqueta.
2. Copia `files/`, aplica `config.seed` y agrega `low_mem small_flash`, los ajustes de OpenWrt para equipos con poca memoria.
3. Corta si un paquete pedido no entró, o si entró uno excluido.
4. Compila dos imágenes: la del router y una equivalente para QEMU (placa Malta).
5. Corre [`probar.py`](../../emulador/probar.py) en el emulador.
6. Si todo pasa, crea una release en borrador.

La release lleva el número de OpenWrt; si ese ya existe, agrega `-2`, `-3`, etcétera.

El `sysupgrade.bin` es para instalar desde OpenWrt; el `factory.bin`, solo para rescate por TFTP o cable serie.

## Botones

- **Reset:** hasta 1 segundo, reinicia; 5 o más, borra la configuración.
- **QSS:** sin función, salvo entrar al modo a prueba de fallos durante el arranque.

## Código fuente

Los programas incluidos son de OpenWrt y sus proyectos, sin modificaciones salvo el [tope de potencia](../../parches/wireless-regdb/). Se obtienen con la etiqueta [`v25.12.6`](https://github.com/openwrt/openwrt/tree/v25.12.6); sus fuentes están en [sources.openwrt.org](https://sources.openwrt.org/). Con este repo se reconstruye la imagen. Las de `rescue/` son las oficiales de [OpenWrt 22.03.7](https://downloads.openwrt.org/releases/22.03.7/targets/ath79/generic/).
