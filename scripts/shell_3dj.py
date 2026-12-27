#!/usr/bin/env python3
"""Body shells from 3DJ CAD (https://www.3dj.app).

    python3 scripts/shell_3dj.py mesa               # print the 3DJ script for one car: its shell with the shared kit folded in
    python3 scripts/shell_3dj.py mesa --compact     # the same without comments or unused kit functions, for a connector with a size limit
    python3 scripts/shell_3dj.py mesa export.zip    # unpack a 3DJ per-part ZIP export into cars/mesa/src/shell/

A car's lower body, glasshouse, cladding and bumpers are modelled in 3DJ's B-Rep kernel from cars/<name>/src/<name>-shell.3dj.js
and shared/shell-kit.3dj.js. Build the printed script in 3DJ, export it as a per-part ZIP and unpack it here;
shared/garage.py then cuts the wheel and axle system into those solids. Export STEP from the same script for
cars/<name>/exports/<name>-shell.step.
"""
import io, os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def script(car):
    src = open(os.path.join(ROOT, 'cars', car, 'src', f'{car}-shell.3dj.js')).read()
    kit = open(os.path.join(ROOT, 'shared', 'shell-kit.3dj.js')).read()
    assert '// @kit\n' in src, 'the shell needs a "// @kit" line where the shared kit goes'
    return src.replace('// @kit\n', kit)


def unpack(car, zpath):
    dst = os.path.join(ROOT, 'cars', car, 'src', 'shell')
    parts = {}
    with zipfile.ZipFile(zpath) as z:                 # read the whole export first: a wrong path or a bad archive must not cost the shell we have
        for n in z.namelist():
            if n.lower().endswith('.stl'):
                part = re.sub(r'[^a-z0-9]+', '-', os.path.splitext(os.path.basename(n))[0].lower()).strip('-')
                part = re.sub(r'^\d+-', '', part)                 # 3DJ numbers the parts: 01-base.stl
                parts[part] = z.read(n)
    if 'base' not in parts:
        sys.exit(f'{zpath}: no base.stl in this export, so {dst} was left as it is')
    os.makedirs(dst, exist_ok=True)
    for f in os.listdir(dst):
        if f.endswith('.stl') and f[:-4] not in parts:
            os.remove(os.path.join(dst, f))
    for part in sorted(parts):
        with open(os.path.join(dst, part + '.stl'), 'wb') as fh:
            fh.write(parts[part])
        print('  ', part + '.stl')


def strip_comments(js):
    out = []
    for line in js.splitlines():
        line = re.sub(r'\s+//(?!\S).*$', '', line.rstrip())     # a trailing comment; "https://" has no space before it
        if line.strip() and not line.lstrip().startswith('//'):
            out.append(line)
    return '\n'.join(out) + '\n'


def statements(js):
    """Top-level statements: a line that starts in column one opens one, indented lines and closing brackets continue it."""
    out = []
    for line in js.splitlines():
        if out and line[:1] in ' \t})]':
            out[-1].append(line)
        else:
            out.append([line])
    return ['\n'.join(g) for g in out]


def declared(stmt):
    first = stmt.split('\n')[0]
    if '\n' in stmt or '=>' in first:
        m = re.match(r'const (\w+)', first)
        return [m.group(1)] if m else []
    return re.findall(r'(?:^const |, )(\w+) = ', first)


def compact(car):
    """The car's script without comments, without indentation, and without the kit functions this car never calls."""
    kit = set(statements(strip_comments(open(os.path.join(ROOT, 'shared', 'shell-kit.3dj.js')).read())))
    stmts = statements(strip_comments(script(car)))
    keep = [st not in kit for st in stmts]
    grew = True
    while grew:                                       # a kept statement can need another kit function, and so on
        grew = False
        text = '\n'.join(st for st, k in zip(stmts, keep) if k)
        for i, st in enumerate(stmts):
            if not keep[i] and any(re.search(r'\b%s\b' % n, text) for n in declared(st)):
                keep[i] = grew = True
    return '\n'.join(line.lstrip() for st, k in zip(stmts, keep) if k for line in st.split('\n')) + '\n'


if __name__ == '__main__':
    if len(sys.argv) == 2:
        sys.stdout.write(script(sys.argv[1]))
    elif sys.argv[2] == '--compact':
        sys.stdout.write(compact(sys.argv[1]))
    else:
        unpack(sys.argv[1], sys.argv[2])
