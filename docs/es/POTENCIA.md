# Potencia del WiFi

**Lo importante:** viene en 20 dBm y el tope es 24, aunque el equipo probado solo llega a 21. Más potencia da algo más de alcance, no más velocidad de cerca.

## Cambiarla

```
uci set wireless.radio0.txpower='20'
uci commit wireless
wifi reload
iw dev
```

El último comando muestra la potencia que quedó (`txpower`). Es lo que informa el driver, no una medición.

| dBm | Milivatios |
|---|---|
| 18 | 63 |
| 20 | 100 |
| 24 | 251 |

**En el equipo probado, al pedir 24 dio 21 dBm** (lo que informa el driver, en el canal 7 a 40 MHz): subirla desde 20 suma 1 dB como mucho.

Con la versión 25.12.6 el tope es 20. Los 24 son desde la **25.12.6-2**.

## Por qué 24

- **El equipo:** la [wiki de OpenWrt](https://openwrt.org/toh/tp-link/tl-wr1043nd) declara 24 dBm como máximo para el v1. Subir más no tiene sentido.
- **La norma:** la [Resolución 581/2018](https://argentina.gob.ar/normativa/314174_res581_pdf/archivo) permite en Argentina 30 dBm a la salida del equipo y 36 dBm contando la antena, entre 2400 y 2483,5 MHz.
- **OpenWrt:** trae 20 dBm para Argentina. La versión 25.12.6-2 lo corrige a 24, sin declarar otro país.

Esto resume la norma y no es asesoramiento legal. Fuera de Argentina, seguí las reglas de tu país.

## ¿Conviene subirla?

- **Cerca, no.** Puede ser peor: más calor, más molestia a los vecinos y una señal que satura al otro equipo.
- **Lejos, quizás.** Pero el celular también tiene que poder contestarle, y su potencia no cambia.

Probá de a poco (20, 22, 24) y quedate con la menor que ande bien.

## Topes por país en 2,4 GHz

Según la [base de Linux](https://git.kernel.org/pub/scm/linux/kernel/git/wens/wireless-regdb.git/plain/db.txt), consultada el 10/12/2026. Informativo: ningún país hace que este equipo pase de su máximo.

| Tope | Países |
|---|---|
| 36 dBm | Australia, Canadá, Costa Rica, Hong Kong, Nueva Zelanda, Panamá |
| 33 dBm | Kenia |
| 30 dBm | Estados Unidos, Brasil, Ecuador, Venezuela, India, Puerto Rico, Taiwán, Nicaragua y otros |
| 27 dBm | Guatemala, Indonesia, Malasia |
| 23 dBm | Brunéi, Corea del Sur, Cuba, Macao, Singapur, Sri Lanka, Vietnam |
| 20 dBm | Argentina, Bolivia, Chile, Paraguay, Uruguay, España y casi todos los demás |
