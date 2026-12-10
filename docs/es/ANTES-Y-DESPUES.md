# Antes y después

Tres firmwares en el mismo equipo: el OpenWrt oficial que tenía, la primera versión de este mod y la actual. Medido el 10/12/2026.

**En resumen:** el cambio grande es de la oficial a la v1: más nueva, más chica y con menos servicios abiertos. De la v1 a la v2 la mejora es chica: algo de RAM y espacio, más los ajustes de potencia y Chromecast. **La velocidad y la CPU no cambiaron** entre la v1 y la v2.

## Números

| | Oficial | Mod v1 | Mod v2 |
|---|---|---|---|
| Versión | OpenWrt 22.03.7 | 25.12.6 | 25.12.6-2 |
| Kernel Linux | 5.10.221 | 6.12.112 | 6.12.112 |
| Paquetes instalados | 134 | 75 | **73** |
| Archivo del firmware | 6,1 MB | 4,4 MB | **3,9 MB** |
| Espacio para configuración | 2,0 MB | 3,6 MB | **4,1 MB** |
| RAM total para usar | 24,3 MB | 25,4 MB | 25,4 MB |
| RAM disponible, WiFi prendido | 7,8 MB | 11,2 MB | **11,6 MB** |
| Velocidad WiFi con notebook | Sin medir | 68 Mbps | 71 Mbps |
| Router principal, mismo momento | Sin medir | 65 Mbps | 76 Mbps |
| CPU moviendo datos, al descargar | Sin medir | 40 % | 41 % |
| CPU en reposo | Sin medir | 96 % libre | 97 % libre |

Cómo leerlo:

- **Velocidad:** la diferencia entre la v1 y la v2 es variación normal; el router principal varió más. Nada prueba que el mod sea más rápido que la oficial, porque esa no se midió.
- **RAM:** la v1 y la v2 son el promedio de seis lecturas entre pruebas de velocidad. Varía mucho: la v1 bajó hasta 6,2 MB en reposo y la v2 hasta 5,7 MB al descargar. El dato de la oficial es una sola lectura.
- **Paquetes:** el número de la oficial es el de la imagen estándar.

## Seguridad

| | Oficial | Mod v1 y v2 |
|---|---|---|
| Soporte | [Terminó en julio de 2024](https://openwrt.org/releases/22.03/notes-22.03.7) | Rama con soporte |
| Servidor SSH | Dropbear 2022.82 | Dropbear 2025.89 |
| Servicios abiertos | SSH y web; DNS y DHCP si se activan | **Solo SSH** |
| Firewall | Disponible | No tiene: va detrás de otro router |

El WiFi sigue en WPA2, así que su cifrado es el mismo. Problema conocido: al kernel le falta una corrección importante ([detalle](PENDIENTE.md#corrección-de-seguridad-pendiente)).

## Qué se sacó

**De la oficial a la v1**

| Se sacó | Qué hacía | Qué se pierde |
|---|---|---|
| LuCI, `uhttpd` | Panel web | Todo se hace por SSH |
| `firewall4`, `nftables` | Firewall y NAT | No se puede conectar directo a internet |
| `dnsmasq`, `odhcpd` | Repartían IP y DNS | Lo hace el router principal |
| `ppp`, `odhcp6c` | Conexión por módem e IPv6 | Nada en un punto de acceso |
| Drivers de USB | Discos e impresoras | El puerto USB |
| `opkg` | Instalaba programas | Para agregar algo hay que recompilar |
| Certificados y descargas | Bajar archivos por HTTPS desde el router | Nada en el uso normal |
| Opciones de depuración | Buscar errores del kernel | Informes de error menos detallados |

**De la v1 a la v2**

| Se sacó | Qué hacía | Qué se pierde |
|---|---|---|
| `wpad-basic-mbedtls`, reemplazado por `hostapd-mini` | Punto de acceso y cliente de WiFi | Conectarse a otro WiFi y WPA3; el punto de acceso queda |
| `libmbedtls` | Cifrado para lo anterior | Nada |
| `urngd` | Fuente extra de números al azar | Ya los da el kernel |
| Cliente SSH (`dbclient`) | Conectarse desde el router a otros | Entrar **al** router y `scp` siguen andando |

## Qué se agregó

- **v1:** asistentes `wifi-ap` e `ip-ap`, IP de rescate, IP automática y los 5 puertos como switch.
- **v2:** 20 dBm por defecto con tope de 24 en Argentina, `disassoc_low_ack=0` para Chromecast y `/etc/ap-version`.

## Lo que quedó igual

El gestor de arranque (`u-boot`) y la calibración del WiFi (`art`): ninguna instalación escribe en ellos.

## Volver atrás

Con el OpenWrt oficial 22.03.7 guardado en [rescue/](../../rescue/), siguiendo [RESCATE.md](RESCATE.md).
