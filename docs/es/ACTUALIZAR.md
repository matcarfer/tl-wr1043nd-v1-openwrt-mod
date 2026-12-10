# Actualizar a una versión nueva de OpenWrt

Todo se compila en GitHub, sin instalar nada en la PC. No hay que editar ningún archivo. Probado de punta a punta el 10/12/2026: tardó 58 minutos.

1. Abrí [Actions → Build firmware](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/actions/workflows/build.yml) y apretá **Run workflow**. Dejá la versión vacía para usar la última estable.
2. Esperá cerca de una hora, hasta que quede en verde. Compila el firmware y lo prueba en un emulador.
3. Abrí [Releases](https://github.com/matcarfer/tl-wr1043nd-v1-openwrt-mod/releases), bajá el `sysupgrade.bin` del **borrador** (draft, solo lo ve el dueño) e [instalalo](GUIA.md#instalar-el-firmware).
4. Si anda bien, editá el borrador, apretá **Publish release** y borrá la release anterior. Los links de descarga pasan solos a la nueva.

El emulador no prueba la radio ni el switch reales. Por eso el paso 3 va antes de publicar.

## Desde la terminal

```
gh workflow run build.yml
gh run watch
```

Para una versión en particular: `gh workflow run build.yml -f version=25.12.7`

## Si queda en rojo

Abrí la ejecución: la causa está en el paso que falló. No se crea ningún borrador.

| Dónde | Causa probable | Qué hacer |
|---|---|---|
| `version` | Esa versión no existe | Revisar el número |
| `Configure` | OpenWrt renombró o sacó un paquete | Corregir en [`config.seed`](../../config.seed) la línea que indica |
| `Build` | Falló una descarga o la imagen ya no entra en 8 MB | **Re-run failed jobs**; si se repite, sacar paquetes |
| `test` | Algo dejó de andar | Mirar la tabla en el resumen de la ejecución |

Un aviso sobre el **parche de 24 dBm** (24 dBm patch) no frena la compilación: el tope de potencia vuelve a ser el de OpenWrt para Argentina.

Una serie nueva (por ejemplo, de 25.12 a 26.x) es la que más probablemente necesite arreglos. Algún día OpenWrt puede dejar de soportar equipos de 32 MB; en ese caso queda la última release.
