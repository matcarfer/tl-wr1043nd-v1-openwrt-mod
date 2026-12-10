# Pendientes

**Estado al 10/12/2026:** la 25.12.6 está instalada y funcionando en un equipo real. Ver [pruebas](PRUEBAS.md).

## Falta probar

1. Uso continuo de 24 a 48 horas, mirando `uptime` (que no se reinicie solo) y `free`.
2. La velocidad baja con el celular: repetir con el Bluetooth apagado.
3. Los otros cuatro puertos y el botón Reset.

## Versión 25.12.6-2

En preparación, en la rama `firmware-2` ([qué cambia](CAMBIOS.md)). Falta:

1. Que pase el emulador. [Compilación en curso](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/actions/runs/48557047634), iniciada el 10/12/2026.
2. Instalarla en el equipo y ver si el driver entrega 24 dBm.
3. Probar un Chromecast al menos un día.

Mientras tanto, el equipo usa la 25.12.6 con 20 dBm y `disassoc_low_ack=0`, aplicados a mano el 10/12/2026.

## Compilación siguiente

Es cosmético y no frena la 25.12.6-2:

1. Preguntas de `wifi-ap` e `ip-ap` en inglés.
2. Comentarios del código, compilación y prueba del emulador en inglés.

**Descartado:** drivers del kernel sin uso, NTP, IPv6 y mensajes del kernel. Tampoco van panel web, NAS, USB, WPA3 ni función para el botón QSS.
