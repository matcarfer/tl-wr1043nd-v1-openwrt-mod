# Cambios

## 25.12.6-2 (10/12/2026)

- **Potencia:** 20 dBm por defecto, con tope de 24 en Argentina ([detalle](POTENCIA.md)).
- **Chromecast:** el router ya no echa a los equipos que confirman mal los datos (`disassoc_low_ack=0`).
- **Más liviano:** WiFi mínimo (`hostapd-mini`), sin cliente de WiFi, sin WPA3, sin `urngd` y sin cliente SSH.
- **Versión:** `cat /etc/ap-version` dice cuál está instalada.

[Comparación con las anteriores](ANTES-Y-DESPUES.md).

## 25.12.6 (10/12/2026)

Primera versión instalada en un equipo real.
