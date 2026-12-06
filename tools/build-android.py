"""Build Ooz IG (student) or Ooz IG Admin APK from the WebView template.
usage: python3 build-android.py student|admin VERSION TEMPLATE.apk KEYDIR OUT.apk"""
import sys, os, zipfile, io, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apkpatch import patch_axml, patch_arsc, build_zip, sign_v2, load_key
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, '..', 'server', 'public')
kind, version, tpl, keydir, out = sys.argv[1:6]
code = sum(int(x) * m for x, m in zip(version.split('.'), (10000, 100, 1)))
PKG = {'student': 'com.ooz.ig', 'admin': 'com.ooz.igadmin'}[kind]
LABEL = {'student': 'Ooz IG', 'admin': 'Ooz IG Admin'}[kind]
API = 'https://ooz-ig-server.vercel.app/api'

src = zipfile.ZipFile(tpl)
entries = []
# 1. manifest and resources
man, hit = patch_axml(src.read('AndroidManifest.xml'), {'com.ooz.student': PKG, '.MainActivity': 'com.ooz.student.MainActivity', '1.0.3': version}, {'versionCode': code})
assert hit == 3, hit
entries.append(('AndroidManifest.xml', man))
arsc, hit = patch_arsc(src.read('resources.arsc'), {'مساعد الطالب': LABEL})
assert hit >= 1, 'label string not found'
entries.append(('resources.arsc', arsc))
entries.append(('classes.dex', src.read('classes.dex')))
# 2. icons
icon = Image.open(os.path.join(HERE, 'icon-1024.png')).convert('RGBA')
def badge(im):
    if kind != 'admin': return im
    im = im.copy(); d = ImageDraw.Draw(im); w = im.size[0]
    d.rounded_rectangle((w * .50, w * .74, w * .96, w * .94), radius=w * .08, fill=(227, 192, 122, 255))
    from PIL import ImageFont
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(w * .12))
    except Exception: f = ImageFont.load_default()
    d.text((w * .73, w * .84), 'ADMIN', fill=(26, 18, 6, 255), font=f, anchor='mm')
    return im
fg_src = Image.open(os.path.join(HERE, 'head.png')).convert('RGBA')
for name in src.namelist():
    if not name.startswith('res/'): continue
    data = src.read(name)
    if name.endswith('.png'):
        im0 = Image.open(io.BytesIO(data)); s = im0.size
        base = os.path.basename(name)
        if base == 'ic_launcher.png': im = badge(icon).resize(s, Image.LANCZOS)
        elif base == 'ic_launcher_round.png':
            im = badge(icon).resize(s, Image.LANCZOS); m = Image.new('L', s, 0); ImageDraw.Draw(m).ellipse((0, 0, s[0] - 1, s[1] - 1), fill=255); im.putalpha(m)
        elif base == 'ic_launcher_foreground.png':
            im = Image.new('RGBA', s, (0, 0, 0, 0)); f = fg_src.copy(); f.thumbnail((int(s[0] * .64), int(s[1] * .64)), Image.LANCZOS)
            im.alpha_composite(f, ((s[0] - f.size[0]) // 2, (s[1] - f.size[1]) // 2)); im = badge(im) if kind == 'admin' else im
        elif base == 'ic_bg_img.png':
            im = Image.new('RGB', s, (11, 39, 37)); g = Image.radial_gradient('L').resize(s); im = Image.composite(Image.new('RGB', s, (8, 26, 25)), Image.new('RGB', s, (26, 80, 76)), g)
        else: im = im0
        b = io.BytesIO(); im.save(b, 'PNG', optimize=True); data = b.getvalue()
    entries.append((name, data))
# 3. web assets
files = []
for root, _, fs in os.walk(PUB):
    for f in fs:
        p = os.path.join(root, f); rel = os.path.relpath(p, PUB).replace(os.sep, '/')
        if kind == 'student' and rel.startswith('admin/'): continue
        if kind == 'admin' and (rel.startswith('img/') and rel not in ('img/icon-192.png', 'img/icon-512.png')): continue
        if rel in ('manifest.webmanifest',) and kind == 'admin': continue
        files.append((rel, open(p, 'rb').read()))
assets = []
for rel, data in sorted(files):
    if rel == 'js/config.js':
        data = ("window.IG_API = '%s';\n" % API).encode()
    if kind == 'admin':
        if rel == 'index.html': continue
        if rel == 'admin/index.html':
            data = data.decode().replace('href="../', 'href="').replace('src="../', 'src="').replace('href="admin.css"', 'href="admin/admin.css"').replace('src="admin.js"', 'src="admin/admin.js"').encode()
            rel = 'index.html'
        if rel == 'admin/admin.js': data = data.replace(b"'../img/", b"'img/").replace(b'"../img/', b'"img/')
        if rel == 'admin/admin.css': pass
    assets.append(('assets/app/' + rel, data))
if kind == 'admin':
    assets = [(n, d.replace(b'src="../img/', b'src="img/') if n.endswith('.js') else d) for n, d in assets]
entries += assets
apk = build_zip(entries)
key, cert = load_key(keydir)
open(out, 'wb').write(sign_v2(apk, key, cert))
print(out, len(open(out, 'rb').read()) // 1024, 'KB', PKG, version, code)
