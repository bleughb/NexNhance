"""NexNhance bootstrap: fetch the one pinned NexClash release, safely. Standard library only.

    python bootstrap.py                 show what would be downloaded and where. Downloads nothing.
    python bootstrap.py --yes           download it, check size and SHA-256 against PIN.json, unpack. Only after the
                                        user said yes.
    python bootstrap.py --dest FOLDER   use FOLDER instead of nexnhance-work (or an existing nexhance-work) in the home folder (with or without --yes)
    python bootstrap.py --zip FILE      use a copy of the release zip the user downloaded themselves (no network)
    python bootstrap.py --selftest      made-up zips, no network: the checks refuse what they should

It installs nothing and runs nothing from the zip. Anything that does not match the pin is refused and nothing is kept.
"""
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_MEMBER = 64 * 1024 * 1024         # no file in the release is near this
MAX_TOTAL = 512 * 1024 * 1024


class Refused(Exception):
    pass


def load_pin(path=None):
    pin = json.load(open(path or os.path.join(HERE, 'PIN.json'), encoding='utf-8'))
    for k in ('version', 'tag', 'url', 'bytes', 'sha256', 'licence', 'source'):
        if k not in pin:
            raise Refused('PIN.json has no %r' % k)
    if not pin['url'].startswith('https://github.com/bleughb/nexclash/releases/download/'):
        raise Refused('PIN.json url is not a NexClash release address: %s' % pin['url'])
    return pin


def destination(pin, dest=None):
    """The toolkit folder: <work>/nexclash-<version>. Refused: a drive root, inside NexNhance, a path with '..'."""
    old = os.path.join(os.path.expanduser('~'), 'nexhance-work')     # the folder's name before the rename to NexNhance
    work = dest or (old if os.path.isdir(old) else os.path.join(os.path.expanduser('~'), 'nexnhance-work'))
    if '..' in work.replace('\\', '/').split('/'):
        raise Refused('the destination may not contain "..": %s' % work)
    work = os.path.abspath(work)
    if os.path.dirname(work) == work:
        raise Refused('the destination may not be the root of a drive: %s' % work)
    here = os.path.normcase(HERE) + os.sep
    if (os.path.normcase(work) + os.sep).startswith(here):
        raise Refused('the destination may not be inside the NexNhance folder: %s' % work)
    return work, os.path.join(work, 'nexclash-' + pin['version'])


def already_there(pin, folder):
    v = os.path.join(folder, 'VERSION')
    return os.path.isfile(v) and open(v).read().strip() == pin['version']


def plan(pin, work, folder):
    return '\n'.join([
        'What would be downloaded (nothing has been downloaded):',
        '  name      %s %s' % (pin.get('name', 'NexClash'), pin['version']),
        '  licence   %s' % pin['licence'],
        '  source    %s' % pin['source'],
        '  file      %s' % pin['url'],
        '  size      %d bytes (%.1f MB)' % (pin['bytes'], pin['bytes'] / 1e6),
        '  SHA-256   %s' % pin['sha256'],
        '  goes to   %s' % folder,
        '  game work %s%s<game>   (one folder per game, never inside the toolkit folder)' % (work, os.sep),
        'Nothing is installed. AI agent: show this to the user and ask "shall I download it, or will you?".',
        'After a yes: python bootstrap.py --yes' + (' --dest "%s"' % work if '--dest' in sys.argv else ''),
        'Or the user downloads the file themselves and you run: python bootstrap.py --zip FILE'])


def download(pin):
    import urllib.request
    req = urllib.request.Request(pin['url'], headers={'User-Agent': 'nexnhance-bootstrap'})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read(pin['bytes'] + 1)


def check_zip(pin, data):
    got = hashlib.sha256(data).hexdigest()
    if len(data) != pin['bytes'] or got != pin['sha256']:
        raise Refused('this is not the pinned release (%d bytes, SHA-256 %s; the pin says %d bytes, %s). Nothing kept.'
                      % (len(data), got, pin['bytes'], pin['sha256']))
    return got


def unpack(pin, data, folder):
    """Every member must sit under nexclash-<version>/ with a plain relative name. Unpacked beside the destination, then moved."""
    top = 'nexclash-%s/' % pin['version']
    z = zipfile.ZipFile(io.BytesIO(data))
    total, members = 0, []
    for info in z.infolist():
        name = info.filename
        parts = name.split('/')
        if not name.startswith(top) or '\\' in name or ':' in name or name.startswith('/') or '..' in parts or '' in parts[:-1]:
            raise Refused('the zip holds a path that is not allowed: %r. Nothing kept.' % name)
        if (info.external_attr >> 16) & 0o170000 == 0o120000:
            raise Refused('the zip holds a link: %r. Nothing kept.' % name)
        total += info.file_size
        if info.file_size > MAX_MEMBER or total > MAX_TOTAL:
            raise Refused('the zip unpacks to more than is allowed (%r). Nothing kept.' % name)
        members.append(info)
    if z.read(top + 'VERSION').decode().strip() != pin['version']:
        raise Refused('the VERSION file in the zip is not %s. Nothing kept.' % pin['version'])
    os.makedirs(os.path.dirname(folder), exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='.nexclash-unpack-', dir=os.path.dirname(folder))
    try:
        for info in members:
            rel = info.filename[len(top):]
            if not rel:
                continue
            out = os.path.join(tmp, *rel.split('/'))
            if info.is_dir():
                os.makedirs(out, exist_ok=True)
                continue
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, 'wb') as f:
                f.write(z.read(info))
        os.rename(tmp, folder)
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    return folder


def fetch(pin, work, folder, data=None, get=download):
    if os.path.exists(folder):
        if already_there(pin, folder):
            return folder, None
        raise Refused('%s exists and does not hold NexClash %s. Move it away or name another --dest.' % (folder, pin['version']))
    data = data if data is not None else get(pin)
    got = check_zip(pin, data)
    return unpack(pin, data, folder), got


def done(pin, work, folder, got):
    lines = ['NexClash %s is in: %s' % (pin['version'], folder)]
    lines += ['  checked: %d bytes, SHA-256 %s, VERSION %s' % (pin['bytes'], got, pin['version'])] if got else \
             ['  (already there from an earlier run; nothing downloaded)']
    lines += ['Nothing was installed and nothing from the zip was run.',
              'Next, AI agent: open AGENTS.md in that folder and follow it. Its first step is the dependency check.',
              'Keep each game in its own folder under %s, never inside the toolkit folder.' % work]
    return '\n'.join(lines)


def selftest():
    bad = []
    with tempfile.TemporaryDirectory() as t:
        def made(names, version='9.9.9', top=None):
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, 'w') as z:
                for n, d in names:
                    z.writestr((top or 'nexclash-9.9.9/') + n if not n.startswith('!') else n[1:], d)
            return buf.getvalue()
        good = made([('VERSION', '9.9.9\n'), ('AGENTS.md', 'x'), ('tools/a.py', 'y')])
        pin = {'version': '9.9.9', 'tag': 'v9.9.9', 'url': 'https://github.com/bleughb/nexclash/releases/download/v9.9.9/n.zip',
               'bytes': len(good), 'sha256': hashlib.sha256(good).hexdigest(), 'licence': 'L', 'source': 'S'}
        work, folder = destination(pin, os.path.join(t, 'w'))
        calls = []
        try:
            fetch(pin, work, folder, get=lambda p: calls.append(1) or good + b'x')
            bad.append('a different zip was kept')
        except Refused:
            pass
        if os.path.exists(folder):
            bad.append('a refused zip left a folder')
        for label, names in (('a path with ..', [('VERSION', '9.9.9\n'), ('!nexclash-9.9.9/../evil', 'x')]),
                             ('a path outside the top folder', [('VERSION', '9.9.9\n'), ('!other/file', 'x')]),
                             ('an absolute path', [('VERSION', '9.9.9\n'), ('!/abs', 'x')]),
                             ('the wrong VERSION', [('VERSION', '1.2.3\n')])):
            data = made(names)
            p2 = dict(pin, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            try:
                fetch(p2, work, folder, data=data)
                bad.append('kept a zip with %s' % label)
            except (Refused, KeyError):
                pass
            if os.path.exists(folder) or [n for n in os.listdir(work) if n.startswith('.nexclash-unpack-')] if os.path.isdir(work) else False:
                bad.append('%s: files left behind' % label)
        got = fetch(pin, work, folder, get=lambda p: good)
        if got[0] != folder or sorted(os.listdir(folder)) != ['AGENTS.md', 'VERSION', 'tools'] or not already_there(pin, folder):
            bad.append('the pinned zip was not unpacked as expected')
        if fetch(pin, work, folder, get=lambda p: bad.append('downloaded again'))[1] is not None:
            bad.append('an existing copy was not reused')
        for label, d in (('inside NexNhance', os.path.join(HERE, 'work')), ('a drive root', os.path.abspath(os.sep)),
                         ('a path with ..', os.path.join(t, '..', 'x'))):
            try:
                destination(pin, d)
                bad.append('destination %s was accepted' % label)
            except Refused:
                pass
        try:
            load_pin_text = dict(pin, url='https://example.com/n.zip')
            p = os.path.join(t, 'pin.json')
            json.dump(load_pin_text, open(p, 'w'))
            load_pin(p)
            bad.append('a pin pointing somewhere else was accepted')
        except Refused:
            pass
    real = load_pin()
    if len(real['sha256']) != 64 or 'nexclash-%s.zip' % real['version'] not in real['url'] or real['tag'] != 'v' + real['version']:
        bad.append('PIN.json: version, tag, url and sha256 do not agree')
    return bad


def main(argv):
    if '--selftest' in argv:
        bad = selftest()
        print('bootstrap selftest: %s' % ('FAIL %s' % bad if bad else 'PASS'))
        return 1 if bad else 0
    if '-h' in argv or '--help' in argv:
        print(__doc__)
        return 0

    def value(flag):
        if flag not in argv:
            return None
        i = argv.index(flag)
        if i + 1 >= len(argv):
            raise Refused('%s needs a value' % flag)
        return argv[i + 1]
    try:
        pin = load_pin()
        work, folder = destination(pin, value('--dest'))
        zip_file = value('--zip')
        if not zip_file and '--yes' not in argv:
            print(plan(pin, work, folder))
            return 0
        data = open(zip_file, 'rb').read() if zip_file else None
        if not zip_file and not os.path.exists(folder):
            print('downloading %s (%d bytes)' % (pin['url'], pin['bytes']))
        folder, got = fetch(pin, work, folder, data=data)
        print(done(pin, work, folder, got))
        return 0
    except Refused as e:
        print('REFUSED: %s' % e)
        return 2
    except OSError as e:
        print('FAILED: %s\nNothing was installed. The user can download the file themselves and run: '
              'python bootstrap.py --zip FILE' % e)
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
