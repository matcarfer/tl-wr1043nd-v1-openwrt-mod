<h1 align="center">TL-WR1043ND v1: access point y switch</h1>

<h2 align="center"><a href="https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases/latest/download/wr1043nd-v1-ap-sysupgrade.bin">⬇ Descargar el último firmware</a></h2>

<p align="center">
  <b>Español</b> · <a href="README.md">English</a><br><br>
  <a href="https://cafecito.app/matcarfer">☕ Cafecito</a> · <a href="https://link.mercadopago.com.ar/matcarfer">💙 Mercado Pago</a> · <a href="https://ko-fi.com/matcarfer">☕ Ko-fi</a> · <a href="https://www.patreon.com/matcarfer">❤ Patreon</a> · <a href="https://github.com/sponsors/matcarfer">💖 GitHub Sponsors</a><br><br>
OpenWrt reducido al mínimo: convierte un TP-Link TL-WR1043ND v1 en un punto de acceso WiFi portátil. Código abierto.<br>
<b>Solo para el TL-WR1043ND v1</b> (8 MB de flash, 32 MB de RAM). Probado en un equipo real.
</p>

<p align="center">
  <img src="docs/router.jpg" width="70%" alt="TP-Link TL-WR1043ND v1">
</p>

**Cómo se usa:** enchufá cualquiera de sus 5 puertos al router del lugar. Toma la IP solo y reparte WiFi.

| Trae | No trae |
|---|---|
| WiFi 2,4 GHz con WPA2, 20 o 40 MHz | Panel web |
| Switch gigabit de 5 puertos | Firewall, NAT, servidor DHCP |
| Acceso por SSH | USB ni instalador de paquetes |

> **No lo conectes directo al módem ni a internet:** no tiene firewall. Va siempre detrás de otro router.

## Instalar

Hace falta que el equipo ya tenga OpenWrt. Son unos 10 minutos.

1. Hacé las copias de [RESCATE.md](docs/es/RESCATE.md), por si algo sale mal.
2. Copiá el firmware al router y verificá su SHA-256 ([paso a paso](docs/es/GUIA.md#instalar-el-firmware)).
3. Instalalo: `sysupgrade -n /tmp/fw.bin`. **No cortes la luz.** Esto borra la configuración anterior.
4. Entrá por SSH y corré `passwd` y después `wifi-ap`.

> El WiFi arranca apagado y `root` **sin clave**. Ponela apenas entres.

## Documentación

| Documento | Para qué |
|---|---|
| **[Guía de uso](docs/es/GUIA.md)** | Entrar, cambiar WiFi, clave, canal, ancho, IP, y resolver problemas |
| [Potencia](docs/es/POTENCIA.md) | Cuánta tiene, cuánta se puede y si conviene |
| [Antes y después](docs/es/ANTES-Y-DESPUES.md) | Oficial, mod v1 y mod v2: velocidad, RAM, CPU y qué se sacó |
| [Pruebas](docs/es/PRUEBAS.md) | Qué se probó, con resultados |
| [Rescate](docs/es/RESCATE.md) | Si el router no arranca o no aparece |
| [Actualizar](docs/es/ACTUALIZAR.md) | Volver a compilar cuando sale un OpenWrt nuevo |
| [Documento técnico](docs/es/TECNICO.md) | Cómo está hecho y cómo compilarlo |
| [Cambios](docs/es/CAMBIOS.md) | Qué trae cada versión |
| [Pendientes](docs/es/PENDIENTE.md) | Lo que falta |

## Licencia

[GPL-2.0](LICENSE.es), igual que OpenWrt. Hecho por Matías Ferrero ([matcarfer](https://github.com/matcarfer)). Sin relación con TP-Link ni con el proyecto OpenWrt, y sin garantía.
