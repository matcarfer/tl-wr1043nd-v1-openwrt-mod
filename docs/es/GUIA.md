# Guía de uso

Todo se maneja escribiendo comandos por SSH: no hay panel web. Copiá y pegá, cambiando lo que está en MAYÚSCULAS.

- [Entrar al equipo](#entrar-al-equipo)
- [Cambiar el WiFi](#cambiar-el-wifi): nombre, clave, canal, 20 o 40 MHz, potencia
- [Cambiar la IP o la clave del equipo](#cambiar-la-ip-o-la-clave-del-equipo)
- [Resolver problemas](#resolver-problemas)
- [Instalar el firmware](#instalar-el-firmware)

## Usarlo en otro lugar

1. Enchufá **un solo cable** desde cualquiera de sus puertos al router del lugar.
2. Enchufá la corriente y esperá 1 o 2 minutos.
3. Conectate al WiFi con el nombre y la clave de siempre.

Los 5 puertos son iguales, incluido el que dice WAN, y los que sobran sirven como switch. No pongas dos cables hacia el mismo router: se arma un bucle y se cae la red.

## Entrar al equipo

1. Abrí **PowerShell** en Windows o la **Terminal** en Linux o Mac, conectado a la misma red.
2. Averiguá la IP: entrá a la página del router principal y buscá `WR1043ND` en la lista de equipos.
3. Escribí:

   ```
   ssh root@IP_DEL_EQUIPO
   ```

4. La primera vez pregunta si confiás: escribí `yes`.
5. Poné la clave. **No se ve nada mientras la escribís**: es normal.

Para salir: `exit`.

### Si no sabés la IP

El equipo siempre responde también en **`192.168.77.1`**:

1. Conectá la PC por cable a cualquiera de sus puertos.
2. Poné la PC con IP `192.168.77.2` y máscara `255.255.255.0`:
   - **Windows:** Configuración → Red e Internet → Ethernet → Asignación de IP → Editar → Manual → IPv4. La puerta de enlace queda vacía.
   - **Linux:** `sudo ip addr add 192.168.77.2/24 dev NOMBRE_DE_LA_PLACA`
3. Entrá con `ssh root@192.168.77.1`.
4. Al terminar, volvé la PC a automático (DHCP).

### Si dice "REMOTE HOST IDENTIFICATION HAS CHANGED"

Es normal después de instalar el firmware. Borrá la identificación vieja y entrá de nuevo:

```
ssh-keygen -R IP_DEL_EQUIPO
```

## Cambiar el WiFi

### La forma fácil: `wifi-ap`

```
wifi-ap
```

Pregunta nombre, clave, canal (1, 6 u 11) y ancho (20 o 40 MHz), y lo aplica. Pide todo de nuevo cada vez. Mientras se aplica, el WiFi se corta unos segundos.

### Cambiar una sola cosa

Hacé el cambio y **después siempre** estas dos líneas, que lo guardan y lo aplican:

```
uci commit wireless
wifi reload
```

| Qué | Comando |
|---|---|
| Nombre de la red (SSID) | `uci set wireless.default_radio0.ssid='NOMBRE'` |
| Clave (8 a 63 caracteres) | `uci set wireless.default_radio0.key='CLAVE'` |
| Canal | `uci set wireless.radio0.channel='6'` |
| 20 MHz | `uci set wireless.radio0.htmode='HT20'` |
| 40 MHz | `uci set wireless.radio0.htmode='HT40'` |
| 40 MHz aunque haya vecinos | `uci set wireless.radio0.noscan='1'` |
| [Potencia](POTENCIA.md) en dBm (hasta 24; hasta 20 en la 25.12.6) | `uci set wireless.radio0.txpower='20'` |
| Apagar el WiFi | `uci set wireless.radio0.disabled='1'` |
| Prender el WiFi | `uci set wireless.radio0.disabled='0'` |
| Ocultar el nombre | `uci set wireless.default_radio0.hidden='1'` |

Dejá las comillas simples. Si el nombre o la clave lleva una comilla simple, usá `wifi-ap`.

**Ejemplo:** pasar al canal 11 con 20 MHz.

```
uci set wireless.radio0.channel='11'
uci set wireless.radio0.htmode='HT20'
uci commit wireless
wifi reload
```

### ¿20 o 40 MHz? ¿Qué canal?

| | 20 MHz | 40 MHz |
|---|---|---|
| Velocidad de enlace | hasta 130–144 Mbps | hasta 270–300 Mbps |
| Con muchos vecinos | más estable | más interferencia |

- **Empezá con 40 MHz.** Si anda inestable, probá 20.
- **Canales:** 1, 6 u 11, el que tenga menos redes fuertes. Se ve con una app como WiFi Analyzer.
- 40 MHz ocupa casi media banda, así que siempre pisa a algún vecino.
- La velocidad real es menos de la mitad de la de enlace: en las pruebas, entre 60 y 110 Mbps.

### Ver cómo está

```
uci show wireless
iw dev
```

El primero muestra lo guardado, **incluida la clave**: no lo compartas. El segundo, lo que está al aire. Para ver quién está conectado y a qué velocidad:

```
iw dev phy0-ap0 station dump
```

## Cambiar la IP o la clave del equipo

| Qué | Comando |
|---|---|
| Clave para entrar (no es la del WiFi) | `passwd` |
| IP fija | `ip-ap` y completá IP, máscara y router principal |
| Volver a IP automática | `ip-ap` y Enter |
| Reiniciar | `reboot` |
| Ver la RAM | `free` |
| Ver el registro | `logread` |

**Si lo usás portátil, dejá la IP automática.** Una fija de una red no sirve en otra. Si te pasa, entrá por `192.168.77.1`.

### Nombre del equipo

```
uci set system.@system[0].hostname='NOMBRE'
uci commit system
uci set network.lan.hostname='NOMBRE'
uci commit network
reboot
```

## Valores de fábrica de este firmware

| | Valor |
|---|---|
| Usuario | `root`, sin clave |
| IP | automática, más `192.168.77.1` de rescate |
| WiFi | apagado, país AR |
| Potencia | 20 dBm |
| Nombre | `WR1043ND` |
| Hora | Argentina, por internet |

## Resolver problemas

**Olvidé la clave para entrar.** Con el equipo prendido, mantené **Reset** apretado más de 5 segundos. Vuelve a los valores de fábrica: hay que configurar todo de nuevo. Un toque corto solo lo reinicia. *Según el firmware; no se probó en el equipo.*

**No veo el WiFi.** De fábrica viene apagado. Entrá por cable y corré `wifi-ap`.

**Me conecto pero no hay internet.** Revisá el cable hacia el router del lugar. Si pusiste IP fija, volvé a automática con `ip-ap`.

**Anda lento:**

1. Repetí la prueba 2 o 3 veces: la primera suele dar menos.
2. Probá con otro equipo. [Ya pasó](PRUEBAS.md#velocidad) que un celular midiera 28 Mbps y una notebook 70 en la misma red.
3. Apagá el Bluetooth del celular, que usa la misma banda.
4. Cambiá de canal o pasá a 20 MHz.

**Se desconecta un Chromecast.** Cambiá de a una cosa, con `uci commit wireless` y `wifi reload` después de cada una, y probá un día:

1. Que el router no lo eche (ya viene así desde la 25.12.6-2): `uci set wireless.default_radio0.disassoc_low_ack='0'`
2. Pasar a 20 MHz: `uci set wireless.radio0.htmode='HT20'`
3. Apagar el ahorro de energía U-APSD: `uci set wireless.default_radio0.uapsd='0'`

Para ver qué pasó en el momento del corte: `logread | grep hostapd`. El celular y el Chromecast tienen que estar en la misma red.

**Se reinicia solo.** Corré `uptime` (dice hace cuánto está prendido) y `logread`. Lo primero a revisar es la fuente.

**No arranca o no aparece.** Seguí el [plan de rescate](RESCATE.md).

## Instalar el firmware

El equipo ya tiene que tener OpenWrt. **Antes, hacé las copias de [RESCATE.md](RESCATE.md).** Desde la carpeta de la descarga:

1. Copialo al router:

   ```
   scp -O wr1043nd-v1-ap-sysupgrade.bin root@IP_DEL_EQUIPO:/tmp/fw.bin
   ```

2. Entrá con `ssh root@IP_DEL_EQUIPO` y verificá:

   ```
   sha256sum /tmp/fw.bin
   sysupgrade -T /tmp/fw.bin && echo BIEN
   ```

   El primero tiene que coincidir con la línea `sysupgrade` de [SHA256SUMS.txt](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/SHA256SUMS.txt), y el segundo dar `BIEN`.

3. Instalá. **No cortes la luz.** Se borra la configuración:

   ```
   sysupgrade -n /tmp/fw.bin
   ```

   Es normal que se corte la conexión, con un mensaje como `Connection failed`.
4. Esperá 5 minutos y buscá la IP nueva en el router principal.
5. Entrá (sin clave) y configurá con `passwd` y `wifi-ap`.
