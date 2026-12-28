"""Makes brython.min.js and pylib.js from one official Brython release. Run: python src/build_pylib.py

pylib.js holds only the parts of Python's standard library that the lessons use. All of it takes 5 MB.

To update Brython, open https://registry.npmjs.org/brython/VERSION, then copy "version" and "integrity" here.
Run this, then every test, before you share the change.
"""

import base64, hashlib, io, json, os, sys, tarfile, urllib.request

VERSION = '3.15.1'
INTEGRITY = 'sha512-EhVKC0Kye2EVTfcBr+K2hNNnXjZv+h52/EKGvUKKfFHkklMSfjsU7MNW3ZqxjkdkY30ejgHwCHSMILmSBN1C6Q=='
PARTS = (
    'math python_re codecs enum random re sys types _codecs browser json.decoder json.encoder json.scanner json'
).split()
SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)

url = f'https://registry.npmjs.org/brython/-/brython-{VERSION}.tgz'
try:
    package = urllib.request.urlopen(url, timeout=60).read()
except OSError as e:
    sys.exit(f'Could not download Brython {VERSION}: {e}. Nothing was changed.')

# The fingerprint proves this is the exact release we chose, so check it before opening the package.
found = 'sha512-' + base64.b64encode(hashlib.sha512(package).digest()).decode()
if found != INTEGRITY:
    sys.exit(f'This is not the Brython {VERSION} we expected. Its fingerprint is {found}. Nothing was changed.')

with tarfile.open(fileobj=io.BytesIO(package)) as t:
    brython = t.extractfile('package/brython.min.js').read()
    stdlib = t.extractfile('package/brython_stdlib.js').read().decode('utf-8')

everything, _ = json.JSONDecoder().raw_decode(stdlib, stdlib.index('{"$timestamp"'))
lost = [p for p in PARTS if p not in everything]
if lost:
    sys.exit(f'Brython {VERSION} no longer has {lost}. Nothing was changed.')

library = {'$timestamp': everything['$timestamp']} | {p: everything[p] for p in PARTS}
# Python's own random needs many more modules, so we use a short version.
with open(os.path.join(SRC, 'pylib_random.py'), encoding='utf-8') as f:
    library['random'] = ['.py', f.read(), ['browser']]

pylib = (
    '// Parts of the Python standard library that the lessons use, from Brython (BSD licence).\n'
    '__BRYTHON__.use_VFS=true;__BRYTHON__.update_VFS(' + json.dumps(library) + ');'
).encode('utf-8')

for name, data in (('brython.min.js', brython), ('pylib.js', pylib)):
    with open(os.path.join(ROOT, name), 'wb') as f:
        f.write(data)
    print(f'{name}: {len(data) / 1024:.0f} KB, from Brython {VERSION}')
