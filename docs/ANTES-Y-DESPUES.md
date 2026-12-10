# Antes y después

Comparación en el mismo equipo, el 10/12/2026.

**En resumen:** pasó de una versión vieja y completa a una actual y mínima. Ganó espacio y algo de RAM, y perdió el panel web.

## Números

| | Antes | Después |
|---|---|---|
| OpenWrt | 22.03.7 oficial | 25.12.6 recortado |
| Kernel Linux | 5.10 | 6.12.112 |
| RAM total para usar | 24,3 MB | 25,4 MB |
| RAM disponible, WiFi prendido | 7,8 MB | 9,2 MB recién arrancado; entre 6,2 y 11,5 MB después |
| Espacio para configuración | 2,0 MB (1,7 libres) | 3,6 MB (3,3 libres) |

La medición de antes es una sola, a los 14 minutos de prendido. La RAM de después varía mucho ([detalle](PRUEBAS.md#sin-explicar)), así que la mejora es orientativa.

**La velocidad de antes no se midió:** no se puede afirmar que el WiFi sea más rápido que con el firmware anterior.

## Funciones

| | Antes | Después |
|---|---|---|
| Panel web (LuCI) | Sí | No: se usa SSH |
| Puertos | 4 LAN y WAN aparte | Los 5 iguales, como switch |
| IP | Fija | Automática, más una de rescate |
| IPv6 para administrarlo | Sí | No configurado; solo la dirección local |
| Instalar paquetes | Sí (`opkg`) | No: hay que recompilar |
| Firewall, NAT y DHCP | Configurables | No están |
| Asistentes `wifi-ap` e `ip-ap` | No | Sí |

## Lo que quedó igual

- El gestor de arranque (`u-boot`) y la calibración del WiFi (`art`): verificado byte a byte por SHA-256.
- El nombre del equipo, la clave de acceso y los ajustes del WiFi, que se cargaron de nuevo a mano (40 MHz, canal 7, 18 dBm).

## Volver atrás

Con el OpenWrt oficial 22.03.7 guardado en [rescate/](../rescate/), siguiendo [RESCATE.md](../RESCATE.md).
