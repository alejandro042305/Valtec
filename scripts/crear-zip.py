"""
Crea el .zip para subir a Hostinger con el contenido de dist/.

Uso (después de `npm run build`):
    python scripts/crear-zip.py [ruta-del-zip]

Por defecto lo guarda en la carpeta Documentos, junto a esta carpeta del proyecto.
index.html y .htaccess quedan en la raíz del .zip, como los necesita public_html.
"""
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), 'valtec-hostinger.zip')

if not os.path.isfile(os.path.join(DIST, 'index.html')):
    sys.exit('No existe dist/index.html. Ejecuta primero: npm run build')

tmp = OUT + '.tmp'
count = 0
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
    for folder, _, files in os.walk(DIST):
        for name in files:
            path = os.path.join(folder, name)
            z.write(path, os.path.relpath(path, DIST).replace(os.sep, '/'))
            count += 1
os.replace(tmp, OUT)

with zipfile.ZipFile(OUT) as z:
    names = z.namelist()
    ok = z.testzip() is None and 'index.html' in names and '.htaccess' in names
    ok = ok and not any('\\' in n for n in names)

print(f'{count} archivos, {os.path.getsize(OUT) / 1e6:.1f} MB -> {OUT}')
print('Verificación:', 'correcta' if ok else 'FALLÓ')
sys.exit(0 if ok else 1)
