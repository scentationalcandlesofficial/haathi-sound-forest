"""Cut one ChatGPT picture sheet (several pictures in one image) into separate pictures.

Usage:
  python3 -I split_sheet.py SHEET OUT_DIR [--names a,b,c] [--mode auto|panels|objects]
                            [--cutout] [--keep-labels] [--max 1600]

panels  : pictures that fill boxes separated by plain gutters (what our prompts ask for).
objects : figures standing on plain or paper-textured background, with or without name labels.
auto    : panels first; if no gutters are found, objects.

Writes OUT_DIR/<name>.png for each picture (trimmed, at most --max px on the long side),
and OUT_DIR/_check.jpg, a numbered contact sheet to confirm the cut before anything is used.
--cutout gives figures a transparent background (objects mode only).
Name labels under figures, title banners and thin frame lines are dropped unless --keep-labels.
"""
import argparse
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi


# ---------- panels (gutter) mode ----------

def gutter_color(a):
    h, w, _ = a.shape
    b = max(2, min(h, w) // 100)
    edge = np.concatenate([a[:b].reshape(-1, 3), a[-b:].reshape(-1, 3),
                           a[:, :b].reshape(-1, 3), a[:, -b:].reshape(-1, 3)])
    q = (edge // 8).astype(np.int32)
    keys, counts = np.unique(q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2], return_counts=True)
    k = keys[counts.argmax()]
    sel = (q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2]) == k
    return edge[sel].mean(0)


def runs(flags):
    out, start = [], None
    for i, f in enumerate(flags):
        if f and start is None:
            start = i
        elif not f and start is not None:
            out.append((start, i))
            start = None
    if start is not None:
        out.append((start, len(flags)))
    return out


def split_box(g, box, depth, leaves, min_gap):
    x0, y0, x1, y1 = box
    sub = g[y0:y1, x0:x1]
    for axis in (1, 0):  # columns first, then rows
        frac = sub.mean(axis=0) if axis == 1 else sub.mean(axis=1)
        n = len(frac)
        gaps = [(s, e) for s, e in runs(frac >= 0.985) if e - s >= min_gap and s > 0 and e < n]
        if not gaps:
            continue
        cuts, prev = [], 0
        for s, e in gaps:
            cuts.append((prev, s))
            prev = e
        cuts.append((prev, n))
        cuts = [(s, e) for s, e in cuts if e - s >= 0.04 * n]
        if len(cuts) < 2 or depth >= 5:
            continue
        for s, e in cuts:
            nb = (x0 + s, y0, x0 + e, y1) if axis == 1 else (x0, y0 + s, x1, y0 + e)
            split_box(g, nb, depth + 1, leaves, min_gap)
        return
    leaves.append(box)


def panels(a, tol):
    h, w, _ = a.shape
    gc = gutter_color(a)
    g = (np.abs(a.astype(np.int16) - gc.astype(np.int16)).max(2) <= tol)
    leaves = []
    split_box(g, (0, 0, w, h), 0, leaves, max(6, int(0.008 * min(w, h))))
    out = []
    for x0, y0, x1, y1 in leaves:
        sub = ~g[y0:y1, x0:x1]
        ys, xs = np.nonzero(sub)
        if len(xs) == 0:
            continue
        bx0, by0, bx1, by1 = x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1
        fill = (~g[by0:by1, bx0:bx1]).mean()  # painted panels fill their box; loose figures don't
        out.append([bx0, by0, bx1, by1, fill])
    return out, gc


# ---------- objects mode ----------

def paper_mask(a):
    lab = cv2.cvtColor(a, cv2.COLOR_RGB2LAB).astype(np.float32)
    q = (lab // 6).astype(np.int32)
    key = q[..., 0] * 10000 + q[..., 1] * 100 + q[..., 2]
    keys, counts = np.unique(key, return_counts=True)
    order = counts.argsort()[::-1]
    total, acc, pal = key.size, 0, []
    for i in order:
        k = keys[i]
        L, A, B = k // 10000, (k // 100) % 100, k % 100
        if L * 6 < 150:  # paper is light (OpenCV L is 0..255)
            continue
        pal.append(np.array([L, A, B], np.float32) * 6 + 3)
        acc += counts[i]
        if acc > 0.45 * total or len(pal) >= 24:
            break
    bg = np.zeros(a.shape[:2], bool)
    for p in pal:
        bg |= np.sqrt(((lab - p) ** 2).sum(2)) < 16
    return bg


LABEL_L = 205  # OpenCV LAB lightness: name tags and scrolls are pale, painted figures are darker


def pale_run(pale, dip=4):
    """Length of the pale band at the start of `pale`, letting text lines dip for a few rows."""
    end, miss = 0, 0
    for i, p in enumerate(pale):
        if p:
            end, miss = i + 1, 0
        else:
            miss += 1
            if miss > dip:
                break
    return end


def merge_close(comps, gap, small=1.0):
    """Join parts of one figure (a tail, whiskers, a held book) that came out as separate pieces.
    Only a piece under `small` x the other's box area is joined, so two neighbouring figures stay apart."""
    changed = True
    while changed:
        changed = False
        for i in range(len(comps)):
            for j in range(i + 1, len(comps)):
                a, b = comps[i]['box'], comps[j]['box']
                dx = max(0, max(a[0], b[0]) - min(a[2], b[2]))
                dy = max(0, max(a[1], b[1]) - min(a[3], b[3]))
                aa = (a[2] - a[0]) * (a[3] - a[1])
                ab = (b[2] - b[0]) * (b[3] - b[1])
                if dx <= gap and dy <= gap and min(aa, ab) <= small * max(aa, ab):
                    box = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    comps[i] = dict(box=box, ids=comps[i]['ids'] + comps[j]['ids'],
                                    w=box[2] - box[0], h=box[3] - box[1])
                    del comps[j]
                    changed = True
                    break
            if changed:
                break
    return comps


def objects(a, keep_labels):
    h, w, _ = a.shape
    fine = (~paper_mask(a)).astype(np.uint8)
    # coarse mask: thick opening removes frame lines and paper speckle so figures separate cleanly
    ko = max(5, int(0.006 * min(w, h))) | 1
    coarse = cv2.morphologyEx(fine, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ko, ko)))
    coarse = ndi.binary_fill_holes(coarse)
    lab, n = ndi.label(coarse)
    light = cv2.cvtColor(a, cv2.COLOR_RGB2LAB)[..., 0]
    comps = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        ys, xs = sl
        m = lab[sl] == i
        area = m.sum()
        if area < 0.0015 * h * w:
            continue
        if area / ((xs.stop - xs.start) * (ys.stop - ys.start)) < 0.08:  # thin frame lines
            continue
        if not keep_labels:
            L = light[sl]
            if np.median(L[m]) > LABEL_L:  # pale name tag or title scroll on its own
                lab[sl][m] = 0
                continue
            # a pale name tag fused to the bottom (or a title fused to the top) of a figure: cut it off
            rows = np.array([np.median(L[r][m[r]]) if m[r].sum() > 3 else np.nan for r in range(m.shape[0])])
            pale = np.isnan(rows) | (rows > LABEL_L)  # near-empty rows don't break a pale band
            nb = len(rows)
            bot = pale_run(pale[::-1])
            top = pale_run(pale)
            y0c, y1c = 0, nb
            if 0.12 * nb <= bot <= 0.45 * nb:
                y1c = nb - bot
            if 0.12 * nb <= top <= 0.45 * nb:
                y0c = top
            if (y0c, y1c) != (0, nb):
                cut = np.zeros_like(m)
                cut[y0c:y1c] = True
                lab[sl][m & ~cut] = 0
                m = m & cut
        yy, xx = np.nonzero(m)
        if len(xx) == 0:
            continue
        box = [xs.start + xx.min(), ys.start + yy.min(), xs.start + xx.max() + 1, ys.start + yy.max() + 1]
        comps.append(dict(box=box, ids=[i], w=box[2] - box[0], h=box[3] - box[1]))
    comps = merge_close(comps, max(3, int(0.004 * min(w, h))))  # rejoin pieces split by text or thin parts
    if not keep_labels:
        figs = []
        for c in comps:
            x0, y0, x1, y1 = c['box']
            label = False
            if c['w'] / c['h'] > 2.5:  # banners, title strips
                label = True
            for o in comps:
                if o is c:
                    continue
                ox0, oy0, ox1, oy1 = o['box']
                overlap = min(x1, ox1) - max(x0, ox0)
                if (overlap > 0.5 * c['w'] and o['h'] > 1.5 * c['h'] and 0 <= y0 - oy1 < 0.25 * o['h']):
                    label = True  # small box just under a bigger figure: its name label
            if not label:
                figs.append(c)
        comps = figs
    comps = merge_close(comps, int(0.015 * min(w, h)), small=0.25)
    # alpha for --cutout: the fine mask near each figure, so thin whiskers and tails survive
    alpha = ndi.binary_fill_holes(cv2.morphologyEx(fine, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)))
    near = np.zeros((h, w), np.int32)
    grow = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ko * 3, ko * 3))
    for c in comps:
        m = np.isin(lab, c['ids']).astype(np.uint8)
        m = cv2.dilate(m, grow).astype(bool) & alpha
        x0, y0, x1, y1 = c['box']
        keep = np.zeros_like(m)
        keep[max(0, y0 - ko):y1 + ko, max(0, x0 - ko):x1 + ko] = True  # stay clear of a cut-off name tag
        m &= keep
        near[m] = c['ids'][0]
        c['id'] = c['ids'][0]
    return comps, near


# ---------- shared ----------

def reading_order(items):
    items = sorted(items, key=lambda c: (c['box'][1] + c['box'][3]) / 2)
    rows, row = [], []
    for c in items:
        cy = (c['box'][1] + c['box'][3]) / 2
        if row:
            ry0 = min(r['box'][1] for r in row)
            ry1 = max(r['box'][3] for r in row)
            if cy > ry1 - 0.1 * (ry1 - ry0):
                rows.append(row)
                row = []
        row.append(c)
    if row:
        rows.append(row)
    return [c for r in rows for c in sorted(r, key=lambda c: c['box'][0])]


def fit(im, mx):
    w, h = im.size
    s = min(1, mx / max(w, h))
    return im if s == 1 else im.resize((round(w * s), round(h * s)), Image.LANCZOS)


def check_sheet(paths, out):
    T = 300
    cols = min(4, len(paths))
    rows = (len(paths) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * T, rows * (T + 30)), 'white')
    dr = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
    except OSError:
        font = ImageFont.load_default()
    for n, p in enumerate(paths):
        im = Image.open(p)
        bg = Image.new('RGB', im.size, (225, 225, 225))
        if im.mode == 'RGBA':
            bg.paste(im, mask=im.split()[3])
        else:
            bg.paste(im.convert('RGB'))
        bg.thumbnail((T - 10, T - 10))
        x, y = (n % cols) * T, (n // cols) * (T + 30)
        sheet.paste(bg, (x + (T - bg.width) // 2, y + 30 + (T - bg.height) // 2))
        dr.text((x + 6, y + 5), f'{n + 1}. {os.path.basename(p)}', fill='black', font=font)
    sheet.save(out, quality=85)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('sheet')
    ap.add_argument('out')
    ap.add_argument('--names', default='')
    ap.add_argument('--mode', default='auto', choices=['auto', 'panels', 'objects'])
    ap.add_argument('--cutout', action='store_true')
    ap.add_argument('--keep-labels', action='store_true')
    ap.add_argument('--tol', type=int, default=22)
    ap.add_argument('--max', type=int, default=1600)
    ap.add_argument('--boxes', default='', help='hand-set crops: "x0,y0,x1,y1;..." (overrides detection)')
    o = ap.parse_args()

    a = np.array(Image.open(o.sheet).convert('RGB'))
    h, w, _ = a.shape
    mode, items, lab = o.mode, [], None
    if o.boxes:  # hand-set crops after looking at the sheet: "x0,y0,x1,y1;x0,y0,x1,y1"
        mode = 'manual'
        items = [dict(box=[int(v) for v in b.split(',')]) for b in o.boxes.split(';') if b.strip()]
    if mode in ('auto', 'panels'):
        boxes, _ = panels(a, o.tol)
        boxes = [b for b in boxes if (b[2] - b[0]) * (b[3] - b[1]) > 0.02 * w * h]
        if not o.keep_labels:
            boxes = [b for b in boxes if not ((b[3] - b[1]) < 0.12 * h and (b[2] - b[0]) / (b[3] - b[1]) > 3)]
        solid = bool(boxes) and float(np.median([b[4] for b in boxes])) > 0.75
        if mode == 'panels' or (len(boxes) >= 2 and solid):
            mode = 'panels'
            items = [dict(box=b[:4]) for b in boxes]
        else:
            mode = 'objects'
    if mode == 'objects':
        items, lab = objects(a, o.keep_labels)

    if mode != 'manual':
        items = reading_order(items)
    names = [s.strip() for s in o.names.split(',') if s.strip()]
    os.makedirs(o.out, exist_ok=True)
    paths = []
    for n, c in enumerate(items):
        x0, y0, x1, y1 = c['box']
        if mode == 'panels':
            ins = 2  # step inside the painted edge
            x0, y0, x1, y1 = x0 + ins, y0 + ins, x1 - ins, y1 - ins
        elif mode == 'objects':
            pad = int(0.04 * max(x1 - x0, y1 - y0))
            x0, y0, x1, y1 = max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad)
        crop = Image.fromarray(a[y0:y1, x0:x1])
        if mode == 'objects' and o.cutout:
            m = (lab[y0:y1, x0:x1] == c['id']).astype(np.uint8) * 255
            m = cv2.GaussianBlur(m, (3, 3), 0)
            crop = crop.convert('RGBA')
            crop.putalpha(Image.fromarray(m))
        name = names[n] if n < len(names) else f'{n + 1:02d}'
        p = os.path.join(o.out, f'{name}.png')
        fit(crop, o.max).save(p, optimize=True)
        paths.append(p)
    if paths:
        check_sheet(paths, os.path.join(o.out, '_check.jpg'))
    print(f'{mode}: {len(paths)} pictures -> {o.out}')
    for p in paths:
        print('  ', os.path.basename(p), Image.open(p).size)
    if names and len(names) != len(paths):
        print(f'NOTE: {len(names)} names given but {len(paths)} pictures found. Check _check.jpg.')


if __name__ == '__main__':
    main()
