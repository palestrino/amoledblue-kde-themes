#!/usr/bin/env python3
"""Build the Windows 7 Aero Xcursor theme for KDE Plasma from the original
Windows 7 Aero .cur/.ani files (bartekl1/windows-ui-assets collection).

Pure Python + PIL + xcursorgen (no ImageMagick needed).
- .cur/.ani are parsed directly (DIB bitmaps, RIFF ANI chunks).
- Each cursor is emitted at 32px and 48px (both sizes are inside the .cur).
- Animated cursors (busy/working) keep their original frame delays.
- The monochrome I-beam and crosshair get a 1px white outline: on Windows
  they are rendered with XOR (inverting against any background), which
  Xcursor cannot do — without the outline they would be invisible on the
  user's black AMOLED desktop.
"""
import os
import struct
import subprocess
import sys

from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
WIN = os.path.join(HERE, 'win')
BUILD = os.path.join(HERE, 'build')
PNGDIR = os.path.join(BUILD, 'png')
CURSOR_DIR = os.path.join(HERE, 'theme', 'Windows-7-Aero', 'cursors')


def decode_dib(data, off):
    """Decode one DIB cursor image. Returns a PIL RGBA image."""
    (hsize, w, h2, _planes, bpp, _comp, _imgsize) = struct.unpack(
        '<IiiHHII', data[off:off + 24])
    h = h2 // 2
    assert hsize == 40, f'bad DIB header size {hsize}'
    ncolors = (1 << bpp) if bpp <= 8 else 0
    pal_off = off + 40
    pal = []
    for i in range(ncolors):
        b, g, r, _a = data[pal_off + i * 4: pal_off + i * 4 + 4]
        pal.append((r, g, b))
    xor_off = pal_off + ncolors * 4
    if bpp == 32:
        row = w * 4
        px = bytearray(w * h * 4)
        has_alpha = False
        for y in range(h):
            src = xor_off + (h - 1 - y) * row
            for x in range(w):
                b, g, r, a = data[src + x * 4: src + x * 4 + 4]
                if a:
                    has_alpha = True
                i = (y * w + x) * 4
                px[i:i + 4] = bytes([r, g, b, a])
        and_off = xor_off + h * row
        and_row = ((w + 31) // 32) * 4
        if not has_alpha:
            for y in range(h):
                src = and_off + (h - 1 - y) * and_row
                for x in range(w):
                    if (data[src + x // 8] >> (7 - x % 8)) & 1:
                        px[(y * w + x) * 4 + 3] = 0
        return Image.frombytes('RGBA', (w, h), bytes(px))
    if bpp == 1:
        # Monochrome cursors use the classic AND/XOR rule:
        # final = (screen AND AND_mask) XOR XOR_bitmap, so:
        #   AND=0 -> opaque, color = palette[XOR bit]
        #   AND=1, XOR=0 -> screen shows through (transparent)
        #   AND=1, XOR=1 -> screen inverted. Xcursor has no XOR, so the
        #   inverting pixels are drawn black (their look on light
        #   backgrounds); add_white_outline() then makes them visible
        #   on dark backgrounds too.
        row = ((w + 31) // 32) * 4
        px = bytearray(w * h * 4)
        for y in range(h):
            xsrc = xor_off + (h - 1 - y) * row
            asrc = xor_off + h * row + (h - 1 - y) * row
            for x in range(w):
                xbit = (data[xsrc + x // 8] >> (7 - x % 8)) & 1
                abit = (data[asrc + x // 8] >> (7 - x % 8)) & 1
                i = (y * w + x) * 4
                if abit == 0:
                    r, g, b = pal[xbit]
                    px[i:i + 4] = bytes([r, g, b, 255])
                elif xbit == 1:
                    px[i:i + 4] = bytes([0, 0, 0, 255])
        return Image.frombytes('RGBA', (w, h), bytes(px))
    raise ValueError(f'unsupported cursor bpp {bpp}')


def load_cur_bytes(d):
    """Parse .cur/.ico bytes. Returns list of {'size','hotspot','image'}."""
    _res, _typ, count = struct.unpack('<HHH', d[:6])
    out = []
    for i in range(count):
        w, h, _c, _r, hx, hy, size, off = struct.unpack(
            '<BBBBHHII', d[6 + i * 16:22 + i * 16])
        w = w or 256
        h = h or 256
        out.append({'size': (w, h), 'hotspot': (hx, hy),
                    'image': decode_dib(d, off)})
    return out


def load_cur(path):
    return load_cur_bytes(open(path, 'rb').read())


def load_ani(path):
    """Parse a .ani file. Returns (jiffies, [frame, ...]) where each frame
    is a list of {'size','hotspot','image'} like load_cur."""
    d = open(path, 'rb').read()
    assert d[:4] == b'RIFF' and d[8:12] == b'ACON'
    off = 12
    jiffies = 3
    rates = None
    seq = None
    frames = []
    while off < len(d):
        cid = d[off:off + 4]
        size = struct.unpack('<I', d[off + 4:off + 8])[0]
        body = d[off + 8:off + 8 + size]
        if cid == b'anih':
            (_cb, _nf, _ns, _w, _h, _bpp, _pl, jiffies, _fl) = \
                struct.unpack('<9I', body[:36])
        elif cid == b'rate':
            rates = struct.unpack(f'<{size // 4}I', body[:size // 4 * 4])
        elif cid == b'seq':
            seq = struct.unpack(f'<{size // 4}I', body[:size // 4 * 4])
        elif cid == b'LIST' and body[:4] == b'fram':
            o2 = 4
            while o2 < len(body):
                fs = struct.unpack('<I', body[o2 + 4:o2 + 8])[0]
                fbody = body[o2 + 8:o2 + 8 + fs]
                frames.append(load_cur_bytes(fbody))
                o2 += 8 + fs + (fs % 2)
        off += 8 + size + (size % 2)
    if seq is not None:
        frames = [frames[i] for i in seq]
    return jiffies, rates, frames


def add_white_outline(im):
    """1px white outline around the opaque shape (for black mono cursors)."""
    alpha = im.split()[3]
    dilated = alpha.filter(ImageFilter.MaxFilter(3))
    halo = Image.new('RGBA', im.size, (255, 255, 255, 255))
    halo.putalpha(dilated)
    out = Image.alpha_composite(halo, im)
    return out


def save_png(im, name):
    path = os.path.join(PNGDIR, name)
    im.save(path)
    return path


def pick(frames, size):
    """Pick the image of the given nominal size from a .cur entry list."""
    for f in frames:
        if f['size'] == (size, size):
            return f
    return frames[0]


# name -> (source file, kind, outline?)
STATIC = {
    'left_ptr': ('aero_arrow.cur', 'cur', False),
    'pointer': ('aero_link.cur', 'cur', False),
    'help': ('aero_helpsel.cur', 'cur', False),
    'move': ('aero_move.cur', 'cur', False),
    'size_ver': ('aero_ns.cur', 'cur', False),
    'size_hor': ('aero_ew.cur', 'cur', False),
    'size_fdiag': ('aero_nwse.cur', 'cur', False),
    'size_bdiag': ('aero_nesw.cur', 'cur', False),
    'not-allowed': ('aero_unavail.cur', 'cur', False),
    'up_arrow': ('aero_up.cur', 'cur', False),
    'pencil': ('aero_pen.cur', 'cur', False),
    'text': ('beam_m.cur', 'cur', True),
    'crosshair': ('cross_m.cur', 'cur', True),
}
ANIMATED = {
    'watch': ('aero_busy.ani', ),
    'left_ptr_watch': ('aero_working.ani', ),
}
ALIASES = {
    'left_ptr': ['arrow', 'default', 'top_left_arrow'],
    'pointer': ['hand2', 'hand1', 'link'],
    'help': ['question_arrow'],
    'watch': ['wait'],
    'left_ptr_watch': ['progress'],
    'move': ['size_all', 'fleur', 'all-scroll'],
    'size_ver': ['ns-resize', 'row-resize', 'sb_v_double_arrow',
                 'v_double_arrow'],
    'size_hor': ['ew-resize', 'col-resize', 'sb_h_double_arrow',
                 'h_double_arrow'],
    'size_fdiag': ['nwse-resize', 'fd_double_arrow'],
    'size_bdiag': ['nesw-resize', 'bd_double_arrow'],
    'not-allowed': ['no-drop', 'dnd-no-drop', 'forbidden'],
    'up_arrow': ['sb_up_arrow'],
    'text': ['xterm', 'ibeam'],
    'crosshair': ['cross'],
}


def build_static(name, src, outline):
    frames = load_cur(os.path.join(WIN, src))
    lines = []
    for size in (32, 48):
        f = pick(frames, size)
        im = f['image']
        if outline:
            im = add_white_outline(im)
        png = save_png(im, f'{name}-{size}.png')
        hx, hy = f['hotspot']
        lines.append(f'{size} {hx} {hy} {png}')
    return lines


def build_animated(name, src):
    jiffies, _rates, frames = load_ani(os.path.join(WIN, src))
    delay = max(1, round(jiffies * 1000 / 60))
    lines = []
    for fi, fr in enumerate(frames):
        for size in (32, 48):
            f = pick(fr, size)
            png = save_png(f['image'], f'{name}-{size}-f{fi:02d}.png')
            hx, hy = f['hotspot']
            lines.append(f'{size} {hx} {hy} {png} {delay}')
    return lines, len(frames), delay


def main():
    os.makedirs(PNGDIR, exist_ok=True)
    os.makedirs(CURSOR_DIR, exist_ok=True)
    built = {}
    for name, (src, _kind, outline) in STATIC.items():
        built[name] = build_static(name, src, outline)
        print(f'{name}: static from {src}')
    for name, (src,) in ANIMATED.items():
        lines, nframes, delay = build_animated(name, src)
        built[name] = lines
        print(f'{name}: animated from {src} ({nframes} frames, {delay} ms)')
    # vertical-text: I-beam rotated 90 degrees
    frames = load_cur(os.path.join(WIN, 'beam_m.cur'))
    lines = []
    for size in (32, 48):
        f = pick(frames, size)
        im = add_white_outline(f['image']).rotate(90, expand=True)
        png = save_png(im, f'vertical-text-{size}.png')
        hx, hy = f['hotspot']
        lines.append(f'{size} {hy} {hx} {png}')
    built['vertical-text'] = lines
    print('vertical-text: rotated I-beam')
    # run xcursorgen
    for name, lines in built.items():
        cfg = os.path.join(BUILD, f'{name}.conf')
        with open(cfg, 'w') as fh:
            fh.write('\n'.join(lines) + '\n')
        out = os.path.join(CURSOR_DIR, name)
        r = subprocess.run(['xcursorgen', cfg, out],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(f'xcursorgen failed for {name}: {r.stderr}', file=sys.stderr)
            sys.exit(1)
        print(f'xcursorgen: {name} ({os.path.getsize(out)} bytes)')
    # aliases as symlinks
    for target, names in ALIASES.items():
        for alias in names:
            link = os.path.join(CURSOR_DIR, alias)
            if os.path.lexists(link):
                os.remove(link)
            os.symlink(target, link)
    # dnd aliases
    for alias, target in [('dnd-move', 'move'), ('dnd-link', 'pointer'),
                          ('dnd-none', 'not-allowed'),
                          ('dnd-copy', 'left_ptr')]:
        link = os.path.join(CURSOR_DIR, alias)
        if os.path.lexists(link):
            os.remove(link)
        os.symlink(target, link)
    print(f'done: {len(built)} cursors + aliases in {CURSOR_DIR}')


if __name__ == '__main__':
    main()
