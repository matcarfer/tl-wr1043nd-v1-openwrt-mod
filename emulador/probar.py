"""Arranca la imagen en QEMU (MIPS 24Kc, 32 MB) y prueba las funciones del access point."""
import os, re, subprocess, sys, time
import pexpect

kernel, disco, ver = sys.argv[1:4]
SSH = ['ssh', '-p', '2222', '-o', 'StrictHostKeyChecking=no', '-o', 'UserKnownHostsFile=/dev/null',
       '-o', 'ConnectTimeout=20', '-o', 'BatchMode=yes', 'root@127.0.0.1']
res, ram = [], []

q = pexpect.spawn('qemu-system-mips', [
    '-M', 'malta', '-cpu', '24Kc', '-m', '32', '-nographic', '-no-reboot', '-kernel', kernel,
    '-drive', f'file={disco},format=raw,if=ide', '-append', 'root=/dev/sda rootfstype=ext4 rootwait rw console=ttyS0',
    '-netdev', 'user,id=n,hostfwd=tcp:127.0.0.1:2222-10.0.2.15:22', '-device', 'pcnet,netdev=n'],
    encoding='utf-8', codec_errors='replace', timeout=120)
q.logfile_read = open('consola.log', 'w')
n = 0

def sh(cmd, t=120):
    global n
    n += 1
    # Las comillas evitan confundir el eco del comando con su salida
    q.sendline(f'echo "INI""_{n}_"; {cmd}; echo "FIN""_{n}_$?_"')
    q.expect(rf'INI_{n}_(.*?)FIN_{n}_(\d+)_', timeout=t)
    return int(q.match.group(2)), q.match.group(1).strip()

def ok(nombre, bien, det=''):
    res.append((nombre, bool(bien), det))
    print('OK  ' if bien else 'MAL ', nombre, det, flush=True)

def mem(nombre):
    o = sh('cat /proc/meminfo')[1]
    d = {k: int(v) for k, v in re.findall(r'(\w+):\s+(\d+) kB', o)}
    ram.append((nombre, d['MemTotal'], d['MemFree'], d['MemAvailable']))
    print('RAM ', *ram[-1], flush=True)

def espera(cmd, t=90):
    fin = time.time() + t
    while time.time() < fin:
        if sh(cmd)[0] == 0:
            return True
        time.sleep(3)
    return False

def cliente():
    return espera("for h in $(ubus list | grep '^hostapd\\.phy'); do ubus call $h get_clients; done | grep -q '\"authorized\": true'")

try:
    q.expect('Please press Enter', timeout=300)
    time.sleep(40)
    q.sendline('')
    q.expect(r'root@[^#]*#')
    sh('dmesg -n 1; stty cols 500 2>/dev/null; PS1="# "')
    ok('Arranca con 32 MB', True, sh('uname -r')[1])
    ok('IP por DHCP', espera('ifstatus lan | grep -q 10.0.2.15'))
    ok('IP de rescate', espera('ifstatus rescate | grep -q 192.168.77.1'))
    ok('WiFi apagado de fabrica', sh('uci show wireless | grep -q "radio0.disabled=.1"')[0] == 0)
    # Las placas simuladas son de doble banda; el router real es solo 2,4 GHz
    sh('uci set wireless.radio0.band=2g; uci set wireless.radio1.band=2g; uci set wireless.radio1.country=AR; uci commit wireless')
    ok('Potencia: 20 dBm por defecto', sh('test "$(uci get wireless.radio0.txpower)" = 20')[0] == 0)
    ok('No echa equipos (disassoc_low_ack)', sh('test "$(uci get wireless.default_radio0.disassoc_low_ack)" = 0')[0] == 0)
    ok('Sin cliente SSH ni urngd, con scp', sh('! command -v ssh && ! command -v urngd && command -v scp')[0] == 0)
    mem('Recien arrancado')
    r = subprocess.run(SSH + ['echo hola'], capture_output=True, text=True, timeout=90)
    ok('SSH', 'hola' in r.stdout, r.stderr.strip()[-80:] if 'hola' not in r.stdout else '')

    rc, o = sh("printf 'Prueba AP\\nclave12345\\n\\n\\n' | wifi-ap")
    ok('wifi-ap termina bien', rc == 0, o.splitlines()[-1] if o else '')
    ok('wifi-ap: 20 MHz por defecto', sh('test "$(uci get wireless.radio0.htmode)" = HT20')[0] == 0)
    ok('wifi-ap: rechaza clave corta', sh("printf 'x\\ncorta\\n\\n\\n' | wifi-ap")[0] != 0)
    sh("uci set network.prueba=interface; uci set network.prueba.proto=none; uci commit network; /etc/init.d/network reload")
    sh("uci set wireless.radio1.disabled=0; uci set wireless.radio1.channel=6; uci set wireless.radio1.htmode=HT20; "
       "uci set wireless.default_radio1.mode=sta; uci set wireless.default_radio1.network=prueba; "
       "uci set wireless.default_radio1.ssid='Prueba AP'; uci set wireless.default_radio1.encryption=psk2; "
       "uci set wireless.default_radio1.key=clave12345; uci set wireless.default_radio1.disabled=0; uci commit wireless; wifi reload")
    ok('Un cliente se conecta (WPA2, 20 MHz)', cliente())
    if not res[-1][1]:
        print(sh('logread | tail -n 60; uci show wireless; ubus list; ip link', 60)[1])
    # El parche de potencia es opcional: puede no aplicar en un OpenWrt nuevo
    if not os.environ.get('SIN_24DBM'):
        ok('Potencia: tope de 24 dBm en Argentina', espera("iw reg get | grep -A1 'country AR' | grep -q '2402 - 2482 @ 40), (N/A, 24)'", 20), sh('iw reg get | head -4')[1].replace('\n', ' '))
    mem('WiFi prendido')
    sh("printf 'Prueba AP\\nclave12345\\n11\\n40\\n' | wifi-ap; uci set wireless.radio1.channel=11; uci commit wireless; wifi reload")
    ok('wifi-ap: cambia a 40 MHz', sh('test "$(uci get wireless.radio0.htmode)" = HT40-')[0] == 0)
    time.sleep(10)
    ok('Un cliente se conecta (40 MHz)', cliente())

    blob = os.urandom(20 << 20)
    open('blob', 'wb').write(blob)
    ps = [subprocess.Popen(SSH + ['cat >/dev/null'], stdin=open('blob', 'rb'), stderr=subprocess.DEVNULL) for _ in range(3)]
    time.sleep(8)
    mem('3 transferencias a la vez')
    for p in ps:
        p.wait(timeout=600)
    ok('3 transferencias a la vez', all(p.returncode == 0 for p in ps))
    p = subprocess.run(SSH + ['cat >/tmp/fw.bin'], input=blob[:5 << 20], timeout=300)
    ok('Subir un firmware de 5 MB a /tmp', p.returncode == 0 and sh('test $(wc -c </tmp/fw.bin) = 5242880')[0] == 0)
    mem('Con un firmware de 5 MB en /tmp')
    sh('rm /tmp/fw.bin')

    sh("printf '10.0.2.50\\n\\n10.0.2.2\\n' | ip-ap")
    ok('ip-ap: IP fija', espera('ip -4 addr show br-lan | grep -q 10.0.2.50'))
    ok('Llega al router principal', espera('ping -c 2 -W 2 10.0.2.2'))
    ok('ip-ap: rechaza IP invalida', sh("printf '10.0.2.999\\n' | ip-ap")[0] != 0)
    sh("printf '\\n' | ip-ap")
    ok('ip-ap: vuelve a DHCP', espera('ip -4 addr show br-lan | grep -q 10.0.2.15'))
    o = sh("dmesg | grep -ciE 'out of memory|oom-kill|page allocation failure'")[1]
    ok('Sin errores de memoria', o.strip() == '0', o.strip())
    mem('Al final')
    print(sh('for p in hostapd wpa_supplicant urngd ntpd netifd; do for i in $(pidof $p); do echo $p; grep -E "VmRSS|RssAnon" /proc/$i/status; done; done')[1])
    sh('uci -q delete wireless.default_radio1; uci set wireless.radio1.disabled=1; uci commit wireless; wifi reload; sleep 10')
    mem('Solo el access point')
    sh('rm /usr/sbin/wpa_supplicant; /etc/init.d/wpad restart; sleep 8; wifi; sleep 15')
    mem('Sin cliente de WiFi')
    ok('El WiFi sigue andando sin el cliente', espera("ubus list | grep -q '^hostapd\\.phy'", 40))
    print(sh('ps w; lsmod', 60)[1])
except Exception as e:
    ok('Prueba completa', False, f'{type(e).__name__}')
    print(str(e)[-1500:])
finally:
    q.close(force=True)

md = [f'## OpenWrt {ver} en emulador', '', '| Prueba | Resultado | Detalle |', '|---|---|---|']
md += [f'| {a} | {"OK" if b else "MAL"} | {c} |' for a, b, c in res]
md += ['', '| RAM (KB) | Total | Libre | Disponible |', '|---|---|---|---|']
md += [f'| {a} | {b} | {c} | {d} |' for a, b, c, d in ram]
t = '\n'.join(md) + '\n'
open('resultado.md', 'w').write(t)
print(t)
if os.environ.get('GITHUB_STEP_SUMMARY'):
    open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(t)
sys.exit(0 if all(b for _, b, _ in res) else 1)
