# Plan de rescate

Para volver al **OpenWrt oficial 22.03.7**, la última versión oficial para el TL-WR1043ND v1. Los archivos están en [rescue/](../../rescue/):

| Archivo | Cuándo se usa |
|---|---|
| `22.03.7-sysupgrade.bin` | El router todavía responde por SSH |
| `22.03.7-factory.bin` | El router no arranca (TFTP o cable serie) |

Ya están verificados contra el SHA-256 oficial ([SHA256SUMS.txt](../../rescue/SHA256SUMS.txt)).

**Nunca borrar ni escribir las particiones `u-boot` y `art`.** Si se pierde `u-boot`, no hay rescate por red. Si se pierde `art`, se pierde el WiFi.

## Antes de instalar

Cambiar `192.168.1.1` por la IP del router si es otra. Los comandos son para PowerShell.

1. **Ver si tiene rescate por red** (paso 3 de abajo). En el router:

   ```sh
   strings /dev/mtd0ro | grep tp_recovery
   ```

   Si muestra `wr1043nv1_tp_recovery.bin`, lo tiene. Si no muestra nada, el último recurso es el cable serie: conviene tenerlo a mano. Si dice `not found`, mirar la etiqueta: lo trae desde la `Ver. 1.8`.
2. **Generar las copias en el router:**

   ```powershell
   ssh root@192.168.1.1 'for p in u-boot art; do n=$(grep -w $p /proc/mtd | cut -d: -f1); cat /dev/${n}ro > /tmp/$p.bin; done; sysupgrade -b /tmp/config.tar.gz; ls -l /tmp/*.bin /tmp/config.tar.gz'
   ```

   Tiene que mostrar `u-boot.bin` de 131072 bytes y `art.bin` de 65536.
3. **Bajarlas a la PC** y guardarlas en un lugar seguro. `art.bin` es única de cada equipo, y `config.tar.gz` tiene la clave del WiFi. **No publicarlas ni compartirlas:**

   ```powershell
   scp -O root@192.168.1.1:/tmp/u-boot.bin root@192.168.1.1:/tmp/art.bin root@192.168.1.1:/tmp/config.tar.gz .
   ```
4. **Dejar esta carpeta bajada en la PC**, por si hay que rescatar sin internet.

## Si algo sale mal

Seguir en orden. Esperar siempre **5 minutos** después de instalar antes de darlo por muerto.

### 1. Arranca, pero no lo encuentro

Conectar la PC por cable, con IP `192.168.77.2` y máscara `255.255.255.0`, y entrar a la IP de rescate:

```powershell
ssh root@192.168.77.1
```

Desde ahí se corrige la configuración, o se borra toda con `firstboot -y && reboot`.

### 2. Ni así responde: modo a prueba de fallos

1. PC por cable a un puerto **LAN**, con IP `192.168.1.2` y máscara `255.255.255.0`.
2. Enchufar el router y, cuando **SYS** empiece a parpadear, apretar **QSS** varias veces hasta que parpadee más rápido.
3. Entrar con `ssh root@192.168.1.1`. Después, una de dos:
   - **Borrar la configuración:** `mount_root && firstboot -y && reboot -f`
   - **Volver a la 22.03.7:** desde otra ventana, en la carpeta `rescue`:

     ```powershell
     scp -O 22.03.7-sysupgrade.bin root@192.168.1.1:/tmp/fw.bin
     ```

     y en el router, comparando antes el resultado con `SHA256SUMS.txt`:

     ```sh
     sha256sum /tmp/fw.bin
     sysupgrade -n /tmp/fw.bin
     ```

Este modo es también el más seguro para volver atrás aunque todo funcione, porque es cuando hay más RAM libre.

### 3. No arranca: rescate por red (TFTP)

Solo si el `u-boot` lo permite (ver "Antes de instalar"). Está documentado, pero no se probó.

1. Renombrar el `22.03.7-factory.bin` a **`wr1043nv1_tp_recovery.bin`**.
2. PC por cable a un puerto **LAN**, con IP `192.168.0.66` y máscara `255.255.255.0`.
3. Abrir un servidor TFTP (Tftpd64) en la carpeta de ese archivo y permitirlo en el firewall de Windows.
4. Con el router apagado, mantener **Reset** apretado, enchufarlo y soltarlo a los pocos segundos.
5. Las luces parpadean mientras carga. **No cortar la luz.** Arranca solo, en `192.168.1.1`.

### 4. Último recurso: cable serie

Hay que abrirlo y usar un adaptador USB-TTL de **3,3 V** (uno de 5 V puede quemarlo), a 115200 8N1. En algunas v1 hay que puentear el pin RX con la resistencia R362.

1. PC con IP `192.168.0.5`, servidor TFTP y el `22.03.7-factory.bin` renombrado a `firmware.bin`.
2. Al ver `Autobooting in 1 seconds`, escribir `tpl`.
3. Ejecutar de a uno. **Si `tftpboot` no informa 8126464 bytes (`7c0000` hex) recibidos, no seguir:**

   ```
   tftpboot 0x81000000 firmware.bin
   erase 0xbf020000 +7c0000
   cp.b 0x81000000 0xbf020000 0x7c0000
   bootm 0xbf020000
   ```

Estas medidas coinciden con el archivo guardado acá: no usarlas con otro firmware.
