# Pendientes

**Estado al 10/12/2026:** la 25.12.6 está instalada y funcionando en un equipo real. Ver [pruebas](docs/PRUEBAS.md).

## Falta probar

1. Uso continuo de 24 a 48 horas, mirando `uptime` (que no se reinicie solo) y `free`.
2. La velocidad baja con el celular: repetir con el Bluetooth apagado.
3. Los otros cuatro puertos y el botón Reset.

## Próxima compilación

1. Sacar el cliente de WiFi.
2. WiFi mínimo (`hostapd-mini`).
3. Sacar `urngd`.
4. Sacar el cliente SSH.

Los puntos 1 y 3, medidos en el emulador, ahorran entre 0,4 y 0,7 MB de RAM. Compilar todo junto, una sola vez.

**Descartado:** drivers del kernel sin uso, NTP, IPv6 y mensajes del kernel. Tampoco van panel web, NAS, USB, WPA3 ni función para el botón QSS.
