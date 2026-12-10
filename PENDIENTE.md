# Dónde quedamos (10/12/2026)

**Estado:** las dos versiones compiladas y probadas en emulador. **Nada instalado todavía en el router**, que sigue con el OpenWrt oficial.

## Qué hay

| Carpeta | Contenido |
|---|---|
| [firmware/](firmware/) | Los dos firmwares recortados: 25.12.6 (elegido) y 24.10.8 (respaldo, sin soporte desde el 30/09/2026) |
| [rescate/](rescate/) | OpenWrt oficial 22.03.7, para volver atrás |
| [pruebas/](pruebas/) | Resultados en el emulador |
| [RESCATE.md](RESCATE.md) | Copias previas y qué hacer si algo sale mal |

Para instalar desde OpenWrt se usa el `sysupgrade.bin`. El `factory.bin` es solo para rescate por TFTP o cable serie.

## Resultado del emulador

Pasaron todas las pruebas: DHCP, IP de rescate, SSH, WiFi WPA2 a 20 y 40 MHz, e IP fija. RAM disponible con el WiFi prendido: **8,3 MB** (25.12.6) y **10,0 MB** (24.10.8). No prueba el switch, la radio real ni la instalación.

## Falta decidir

Instalar la 25.12.6 tal como está (recomendado, la RAM alcanza) o recompilar antes con los cambios de abajo.

## Próximos pasos

1. Mirar en la etiqueta qué `Ver. 1.x` es.
2. Hacer las copias de `u-boot`, `art` y la configuración ([RESCATE.md](RESCATE.md), "Antes de instalar").
3. Instalar `firmware/25.12.6-ap-sysupgrade.bin` sin conservar la configuración.
4. `passwd`, `wifi-ap` (eligiendo 40 MHz) y después `ip-ap` para la IP fija.
5. Medir la RAM con `free`, y usarlo 24 a 48 horas.

## Próxima compilación (aprobado)

1. Sacar el cliente de WiFi.
2. WiFi mínimo (`hostapd-mini`).
3. Sacar `urngd`.
4. Sacar el cliente SSH.

Los puntos 1 y 3, medidos en el emulador, ahorran entre 0,4 y 0,7 MB de RAM.

**Descartado:** drivers del kernel sin uso, NTP, IPv6 y mensajes del kernel. Tampoco van panel web, NAS, USB, WPA3 ni función para el botón QSS.

Antes de compilar: acordar todos los cambios juntos y compilar una sola vez.
