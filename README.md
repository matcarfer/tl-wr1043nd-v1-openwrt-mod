# TL-WR1043ND v1: access point y switch

OpenWrt 25.12.6 (y 24.10.8 como respaldo) reducido al mínimo para el **TP-Link TL-WR1043ND v1** (8 MB de flash, 32 MB de RAM).

**Trae:** WiFi 2,4 GHz (WPA2), switch gigabit de 5 puertos (WAN incluido) y SSH.

**No trae:** panel web, firewall, NAT, servidor DHCP/DNS, PPPoE, USB ni gestor de paquetes.

**Estado y próximos pasos:** [PENDIENTE.md](PENDIENTE.md). Firmwares ya compilados: [firmware/](firmware/).

## Compilar

Actions → Compilar → Run workflow. Compila las dos versiones y las prueba en un emulador (QEMU, MIPS 24Kc, 32 MB). Los archivos quedan adjuntos a esa ejecución.

## Instalar (desde OpenWrt)

1. Copiar el `sysupgrade.bin` al router y verificar su SHA-256.
2. Instalarlo sin conservar la configuración: `sysupgrade -n /tmp/fw.bin`
3. Conectar cualquier puerto al router principal. El equipo toma la IP por DHCP (nombre `WR1043ND`).
4. Entrar por SSH como `root` y configurar:
   - `passwd`: clave del equipo
   - `wifi-ap`: nombre, clave, canal y ancho (20 o 40 MHz) del WiFi
   - `ip-ap`: IP fija (opcional)

**IP de rescate:** `192.168.77.1` (poner la PC en `192.168.77.2`, máscara `255.255.255.0`).

El WiFi arranca apagado y `root` no tiene clave hasta que se configuran.

## Rescate

Si algo sale mal, seguir el [plan de rescate](RESCATE.md). Hacer sus copias **antes de instalar**.

## Licencia

OpenWrt: [GPL-2.0](https://github.com/openwrt/openwrt/blob/main/COPYING).
