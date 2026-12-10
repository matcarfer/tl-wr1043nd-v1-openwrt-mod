## OpenWrt 25.12.6 en emulador

| Prueba | Resultado | Detalle |
|---|---|---|
| Arranca con 32 MB | OK | 6.12.112 |
| IP por DHCP | OK |  |
| IP de rescate | OK |  |
| WiFi apagado de fabrica | OK |  |
| SSH | OK |  |
| wifi-ap termina bien | OK | Nombre del WiFi: Clave (8 a 63 caracteres): Canal [1, 6 u 11; Enter = 6]: Ancho de canal en MHz [20 o 40; Enter = 20]: Listo: WiFi 'Prueba AP' en el canal 6, 20 MHz. |
| wifi-ap: 20 MHz por defecto | OK |  |
| wifi-ap: rechaza clave corta | OK |  |
| Un cliente se conecta (WPA2, 20 MHz) | OK |  |
| wifi-ap: cambia a 40 MHz | OK |  |
| Un cliente se conecta (40 MHz) | OK |  |
| 3 transferencias a la vez | OK |  |
| Subir un firmware de 5 MB a /tmp | OK |  |
| ip-ap: IP fija | OK |  |
| Llega al router principal | OK |  |
| ip-ap: rechaza IP invalida | OK |  |
| ip-ap: vuelve a DHCP | OK |  |
| Sin errores de memoria | OK | 0 |
| El WiFi sigue andando sin el cliente | OK |  |

| RAM (KB) | Total | Libre | Disponible |
|---|---|---|---|
| Recien arrancado | 23752 | 5112 | 9000 |
| WiFi prendido | 23752 | 4248 | 8256 |
| 3 transferencias a la vez | 23752 | 4188 | 8228 |
| Con un firmware de 5 MB en /tmp | 23752 | 1420 | 3864 |
| Al final | 23752 | 5004 | 7716 |
| Solo el access point | 23752 | 5616 | 8528 |
| Sin cliente de WiFi | 23752 | 5360 | 8364 |
| Sin cliente de WiFi ni urngd | 23752 | 6172 | 9192 |
