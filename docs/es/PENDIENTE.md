# Pendientes

**Estado al 10/12/2026:** la 25.12.6-2 está instalada y funcionando en un equipo real. Ver [pruebas](PRUEBAS.md).

## Corrección de seguridad pendiente

Al kernel 6.12.112 le falta la corrección de **CVE-2026-98432**, una falla en cómo el kernel maneja las conexiones TCP entrantes. Linux la corrigió en la [6.12.113](https://cdn.kernel.org/pub/linux/kernel/v6.x/ChangeLog-6.12.113). OpenWrt ya la tiene en su rama de desarrollo, pero todavía no en una versión estable (la última es la 25.12.6).

- **Quién podría aprovecharla:** alguien que ya esté en el WiFi o en la red local, porque SSH está escuchando. A la oficial 22.03.7 también le falta.
- **Mientras tanto:** no exponerlo a internet ni compartir el WiFi con desconocidos.
- **Solución:** [actualizar](ACTUALIZAR.md) cuando OpenWrt saque una versión estable con 6.12.113 o posterior. No hay apuro: este equipo se usa en una red de invitados.

## Falta probar

1. Uso continuo de 24 a 48 horas, mirando `uptime` (que no se reinicie solo) y `free`.
2. Un Chromecast al menos un día.
3. La velocidad baja con el celular: repetir con el Bluetooth apagado.
4. Los otros cuatro puertos y el botón Reset.

## Compilación siguiente

Cosmético: preguntas de `wifi-ap` e `ip-ap`, comentarios del código y prueba del emulador en inglés.

**Descartado:** drivers del kernel sin uso, NTP, IPv6 y mensajes del kernel. Tampoco van panel web, NAS, USB, WPA3 ni función para el botón QSS.
