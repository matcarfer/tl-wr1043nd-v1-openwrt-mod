# Pruebas

Hechas el 10/12/2026. Las primeras secciones son de la 25.12.6; [la 25.12.6-2 está al final](#versión-25126-2).

| Prueba | Resultado |
|---|---|
| [Emulador](#emulador) | Pasó las 19 |
| [Instalación](#instalación) | Bien |
| [Reinicio y diagnóstico](#reinicio-y-diagnóstico) | Bien |
| [Velocidad](#velocidad) | Igual al router principal desde una notebook; variable en un celular |
| Uso prolongado (24 a 48 horas) | **Falta** |

## Emulador

Antes de tocar el equipo se probó en QEMU (MIPS 24Kc, 32 MB): arranque, DHCP, IP de rescate, SSH, WiFi a 20 y 40 MHz, IP fija y memoria. [Resultado completo](EMULADOR.md). No prueba la radio ni el switch reales.

## Instalación

1. Copia de `u-boot` y `art`, comparadas con el equipo por SHA-256.
2. SHA-256 del firmware correcto en la RAM del router y `sysupgrade -T` sin errores.
3. `sysupgrade -n`: a los 2 minutos y medio ya respondía en la red.
4. En el primer arranque apareció `failed to sync jffs2 overlay`. [Es inofensivo](#failed-to-sync-jffs2-overlay).

## Reinicio y diagnóstico

| Prueba | Resultado |
|---|---|
| Vuelve después de reiniciar | Respondió por SSH a los 62 segundos |
| Conserva la configuración | Sí |
| Firmware grabado | Primeros 4 MB idénticos al archivo (pesa 4,4 MB) |
| `u-boot` y `art` | Idénticos a las copias |
| Cable | 1 Gbps, sin errores ni descartes |
| Ping al equipo | 450 enviados, 450 recibidos (250 de ellos con carga) |
| Internet desde el equipo | 20 ms, sin pérdidas |
| CPU en reposo | 96 % libre |
| CPU a unos 130 Mbps | 77 % ocupada |

No se probaron los otros cuatro puertos, porque no había nada enchufado, ni el botón Reset.

## Velocidad

En 40 MHz y canal 7, con más de 15 redes alrededor. El equipo negoció hasta 300 Mbps con el celular y con la notebook, sin envíos fallidos en las últimas pruebas.

**Notebook, bajando el mismo archivo por las dos redes:**

| Red | Mbps | Promedio |
|---|---|---|
| Este equipo | 72, 75, 73, 70, 60, 60 | **68** |
| Router principal (WiFi 2,4 GHz) | 71, 64, 70, 69; 54 al final | **66** |

**Celular, con fast.com, en orden:**

| Momento | Mbps |
|---|---|
| Recién conectado | **28** |
| Siguientes | 60, 80, 93, 91 |
| Después de cambiar el nombre de la red | **25** |
| Siguientes | 94, 110, 92, 110 |
| Después de reiniciar el equipo | 51, 35, 69, 87, 87 |
| Router principal, para comparar | 48, 66, 70 |
| De vuelta en este equipo | **28, 37, 28** |

**Conclusión:** el equipo puede dar más de 100 Mbps, y con la notebook rinde igual que el router principal. Las mediciones bajas aparecieron solo con el celular.

## Sin explicar

- **Los 25 a 37 Mbps del celular.** No se llegó a registrar el equipo durante una de esas pruebas. En las rápidas le sobró CPU y RAM. Queda por probar sin Bluetooth.
- **La RAM disponible baja sola y después se recupera,** aun sin nadie conectado (entre 6,2 y 11 MB en reposo). En 18 minutos no siguió cayendo, así que no parece una fuga.
- **Una falla de memoria aislada** (`page allocation failure`, a los 11 minutos de prendido, en el mismo minuto en que el celular midió 25 Mbps): al WiFi le faltó memoria para un paquete y siguió andando. No se repitió en los 40 minutos siguientes al reinicio.
- **`Watchdog has previously reset the system`** al arrancar. Las dos veces el reinicio había sido a pedido, así que probablemente sea normal. Importa solo si se reinicia solo.

## Versión 25.12.6-2

| Prueba | Resultado |
|---|---|
| Emulador | Pasó las 23 ([resultado](../../tests/emulator-25.12.6-2.md)) |
| Instalación | Bien; en la red en menos de dos minutos |
| Configuración después de reiniciar | Se conservó |
| Entrar sin clave, una vez puesta | Rechazado |
| Fallas de memoria | Ninguna en los primeros 16 minutos |
| Ping al equipo | 100 enviados, 100 recibidos |
| Cable | 1 Gbps, sin errores ni descartes |
| Potencia | 20 dBm; al pedir 24, el driver informó 21 |

**Notebook, la misma descarga que antes:**

| Red | Mbps | Promedio |
|---|---|---|
| Este equipo | 83, 73, 61, 67, 67, 75 | **71** |
| Router principal (WiFi 2,4 GHz) | 77, 74, 81; 71 al final | **76** |

### `failed to sync jffs2 overlay`

**Es inofensivo.** Sale una vez, en el primer arranque después de instalar. No se pierde nada.

1. En el primer arranque, OpenWrt prepara la memoria y mientras tanto guarda la configuración en RAM.
2. Después [la copia a la memoria, dos veces](https://github.com/openwrt/fstools/blob/master/libfstools/overlay.c). La primera copia sale bien.
3. La segunda intenta copiar las marcas de los archivos de instalación ya usados y borrados. Linux no deja crear esas marcas a mano: `cp` falla en ellas y OpenWrt muestra el aviso.

Se reprodujo en el equipo: fallaron solo esas 12 marcas y toda la configuración quedó intacta. La causa es de OpenWrt, no de este mod, así que se dejó como está.

### El equipo deja de responder al cambiar de red

Al pasar la notebook del WiFi de este equipo al del router principal, no se podía llegar a este equipo por un rato: 45 segundos una vez, más de tres minutos otras. Internet siguió andando.

Los contadores del switch mostraron que este equipo mandaba todas las respuestas por el cable, sin descartes: se perdían en el router principal. Lo más probable es que siguiera recordando a la notebook en su conexión anterior. **No es una falla de este firmware.** Si pasa, hay que esperar unos minutos o reiniciar el router principal.
