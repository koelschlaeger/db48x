#!/usr/bin/env python3
# ******************************************************************************
#  gen-r47-keyboard.py                                            DB48X project
# ******************************************************************************
#
#   File Description:
#
#     Build the simulator keyboard image for the SwissMicros R47 layout
#
#     The artwork comes from the C47 project (https://gitlab.com/rpncalculators/c43):
#     key caps, soft keys and footer from res/R47short.png, legends drawn with
#     res/fonts/C47__StandardFont.ttf in the colours of res/c47_pre.css.
#     The key caps are placed at the positions used by mouseMap in
#     sim/sim-window.cpp, so that clicks land on the drawn keys.
#
#   Usage:  python3 tools/gen-r47-keyboard.py [--c47 DIR] [output.png]
#   Output: sim/keyboard-r47.png by default, using the C47 checkout in ../c43
#
# ******************************************************************************
#  (C) 2026 Christophe de Dinechin <christophe@dinechin.org>
#  This software is licensed under the terms outlined in LICENSE.txt
#  The generated image contains C47 artwork, licensed GPL-3.0-only,
#  Copyright The WP43 and C47 Authors
# ******************************************************************************
#  This file is part of DB48X.
#
#  DB48X is free software: you can redistribute it and/or modify
#  it under the terms outlined in the LICENSE.txt file
#
#  DB48X is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# ******************************************************************************

import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT     = Path(__file__).resolve().parent.parent
FALLBACK = [ROOT / 'fonts' / 'FogSans-ddd.ttf',
            Path('/System/Library/Fonts/Supplemental/Arial Unicode.ttf'),
            Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]

W, H       = 698, 878           # Same size as the other simulator keyboards
SOFT_BOT   = 0.105              # Bottom of the soft key strip
FOOT_H     = 24                 # Height of the footer bar
BEZEL      = (32, 32, 31)       # Background of R47short.png
WHITE      = (255, 255, 255)
BLACK      = (0, 0, 0)
F_COLOR    = (0xE5, 0xAE, 0x5A) # $fGold in c47_pre.css
G_COLOR    = (0x7E, 0xB6, 0xBA) # $gBlue
LETTER     = (0xA5, 0xA5, 0xA5) # $letterGrey

# Regions of R47short.png (1026x559)
SOFT_SRC   = (18, 345, 508, 428)        # Soft key strip
FOOT_SRC   = (18, 537, 508, 557)        # "R 47" footer bar
CAP_NARROW = (540, 25, 595, 67)         # A cap of rows 1 and 2, with outline
CAP_WIDE   = (635, 249, 700, 291)       # A cap of rows 4 to 7
CAP_ENTER  = (539, 174, 673, 216)       # The ENTER cap
SHADOW     = 10                         # Shadow below the caps, source pixels

# Key cap rectangles, as in mouseMap (left, right, top, bottom), keys 1-37
NARROW = [(0.047, 0.149), (0.209, 0.311), (0.371, 0.474),
          (0.532, 0.635), (0.692, 0.795), (0.852, 0.956)]
FIVE   = [(0.047, 0.149), (0.242, 0.368), (0.438, 0.563),
          (0.635, 0.761), (0.834, 0.956)]
ROWS = [
    (NARROW, (0.172, 0.222)),
    (NARROW, (0.293, 0.345)),
    ([(0.047, 0.309), (0.370, 0.473), (0.532, 0.633),
      (0.692, 0.794), (0.854, 0.956)], (0.410, 0.466)),
    (FIVE, (0.534, 0.590)),
    (FIVE, (0.656, 0.712)),
    (FIVE, (0.778, 0.835)),
    (FIVE, (0.899, 0.957)),
]

# R47 legends from kbd_std_R47f_g in C47 src/c47/assign.c, as rendered by
# the C47 simulator: primary, f shifted, g shifted, alpha letter.
# Some characters are glyphs of the C47 font, e.g. √Ϳ for the square root of x
KEYS = [
    ('x²',    'ⅈ',       '→R',    'A'),
    ('√Ϳ',    'ⅈ⊚',      '→P',    'B'),
    ('1/x',   'x!',      '.ms',   'C'),
    ('yˣ',    '∜Ȳ',      '.d',    'D'),
    ('LOG',   '10ˣ',     '→I',    'E'),
    ('LN',    'ⅇˣ',      '#',     'F'),

    ('STO',   '|x|',     '∡',     'G'),
    ('RCL',   '%',       'Δ%',    'H'),
    ('R↓',    'π',       'R↑',    'I'),
    ('DRG',   'USER',    'ASN',   'J'),
    ('f',     '',        'HOME',  ''),
    ('g',     '',        'CUST',  ''),

    ('ENTER', 'COMPLEX', 'CPX',   ''),
    ('x⇄y',   'LASTx',   'STK',   'K'),
    ('CHS',   'DISP',    'TRG',   'L'),
    ('EEX',   'PFX',     'EXP',   'M'),
    ('←',     '⎌',       'CLR',   ''),

    ('XEQ',   'α',       'GTO',   ''),
    ('7',     'SIN',     'ASIN',  'N'),
    ('8',     'COS',     'ACOS',  'O'),
    ('9',     'TAN',     'ATAN',  'P'),
    ('÷',     'STAT',    'PLOT',  'Q'),

    ('↑',     '⇌⭡',      'REGS',  ''),
    ('4',     'BASE',    'BITS',  'R'),
    ('5',     'INTS',    'REAL',  'S'),
    ('6',     'MATX',    'X.FN',  'T'),
    ('×',     'EQN',     'ADV',   'U'),

    ('↓',     '⇌⭣',      'FLGS',  ''),
    ('1',     'PREF',    'KEYS',  'V'),
    ('2',     'CONV',    'CLK',   'W'),
    ('3',     'FLAG',    'α.FN',  'X'),
    ('-',     'PROB',    'FIN',   'Y'),

    ('EXIT',  'OFF',     'INFO',  ''),
    ('0',     'VIEW',    'I/O',   'Z'),
    ('.',     'SHOW',    'a b/c', ','),
    ('R/S',   'PRGM',    'P.FN',  '?'),
    ('+',     'CAT',     'CNST',  '␣'),
]


class Text:
    """Draw text with the C47 font, falling back for glyphs it does not have"""

    def __init__(self, font, size):
        self.fonts = [ImageFont.truetype(str(font), size)]
        self.fonts += [ImageFont.truetype(str(f), size)
                       for f in FALLBACK if f.exists()]
        self.missing = [f.getmask('\uffff').getbbox() for f in self.fonts]

    def font(self, ch):
        for f, missing in zip(self.fonts, self.missing):
            box = f.getmask(ch).getbbox()
            if box and box != missing:
                return f
        return self.fonts[0]

    def width(self, txt):
        return sum(self.font(c).getlength(c) for c in txt)

    def draw(self, d, x, y, txt, fill, anchor='mm'):
        w = self.width(txt)
        if anchor[0] == 'm':
            x -= w / 2
        elif anchor[0] == 'r':
            x -= w
        for c in txt:
            f = self.font(c)
            d.text((x, y), c, font=f, fill=fill, anchor='l' + anchor[1])
            x += f.getlength(c)


def fitted(sizes, txt, room):
    """Pick the largest font size whose rendering of txt fits in room"""
    for t in sizes:
        if t.width(txt) <= room:
            return t
    return sizes[-1]


def paste_cap(img, src, box, x0, y0, x1, y1):
    """Scale a cap of src, with its shadow, onto the rectangle x0,y0,x1,y1"""
    l, t, r, b = box
    cap = src.crop((l, t, r, b + SHADOW))
    sy = (y1 - y0) / (b - t)
    size = (round(x1 - x0), round((b - t + SHADOW) * sy))
    img.paste(cap.resize(size, Image.LANCZOS), (round(x0), round(y0)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--c47', default=str(ROOT.parent / 'c43'),
                        help='C47 source checkout (default: ../c43)')
    parser.add_argument('output', nargs='?',
                        default=str(ROOT / 'sim' / 'keyboard-r47.png'))
    args = parser.parse_args()
    c47 = Path(args.c47)
    src = Image.open(c47 / 'res' / 'R47short.png').convert('RGB')
    font = c47 / 'res' / 'fonts' / 'C47__StandardFont.ttf'

    img = Image.new('RGB', (W, H), BEZEL)
    soft_h = round(SOFT_BOT * H)
    img.paste(src.crop(SOFT_SRC).resize((W, soft_h), Image.LANCZOS), (0, 0))
    img.paste(src.crop(FOOT_SRC).resize((W, FOOT_H), Image.LANCZOS),
              (0, H - FOOT_H))
    d = ImageDraw.Draw(img)

    # Font sizes of res/c47_pre.css (key 22px, numeric key 33px, shifted
    # 18px), scaled from the 55x42 caps of R47short.png to the caps here
    scale   = 1.16
    big     = [Text(font, round(s * scale)) for s in (22, 20, 18, 16)]
    numeric = [Text(font, round(s * scale)) for s in (33, 30, 27)]
    shift   = [Text(font, round(s * scale)) for s in (18, 17, 16, 15, 14)]
    letter  = Text(font, round(14 * scale))

    keys = iter(KEYS)
    for caps, (top, bot) in ROWS:
        y0, y1 = top * H, bot * H
        for i, (left, right) in enumerate(caps):
            primary, fs, gs, alpha = next(keys)
            x0, x1 = left * W, right * W

            # Shifted legends may use half of the gap to each neighbour
            lgap = (left - caps[i-1][1]) * W if i else 2 * left * W
            rgap = ((caps[i+1][0] - right) * W if i + 1 < len(caps)
                    else 2 * (1 - right) * W)
            lx = x0 - lgap / 2 + 4
            rx = x1 + rgap / 2 - 4
            box = (CAP_ENTER if primary == 'ENTER'
                   else CAP_NARROW if caps is NARROW
                   else CAP_WIDE)
            paste_cap(img, src, box, x0, y0, x1, y1)

            # f and g are coloured keys on the R47
            ink = WHITE
            if primary in ('f', 'g'):
                d.rounded_rectangle((x0 + 4, y0 + 4, x1 - 4, y1 - 5),
                                    radius=5,
                                    fill=F_COLOR if primary == 'f' else G_COLOR)
                ink = BLACK
            sizes = numeric if primary in '0123456789.+-×÷' else big
            t = fitted(sizes, primary, x1 - x0 - 12)
            t.draw(d, (x0 + x1) / 2, (y0 + y1) / 2 - 2, primary, ink)

            # Shifted legends above the cap: f on the left, g on the right
            ly = y0 - 15
            room = rx - lx
            if fs and gs:
                # Keep the pair over its key, spread into the gaps if needed
                t = fitted(shift, fs + '  ' + gs, room)
                spread = max(0, t.width(fs + '  ' + gs) - (x1 - x0)) / 2
                t.draw(d, max(lx, x0 - spread), ly, fs, F_COLOR, 'lm')
                t.draw(d, min(rx, x1 + spread), ly, gs, G_COLOR, 'rm')
            elif gs:
                t = fitted(shift, gs, room)
                t.draw(d, (x0 + x1) / 2, ly, gs, G_COLOR)

            # Alpha letter at the bottom right of the cap
            if alpha:
                letter.draw(d, x1 + 3, y1 - 1, alpha, LETTER, 'ls')

    img.save(args.output)
    print(f'Wrote {args.output}')


if __name__ == '__main__':
    main()
