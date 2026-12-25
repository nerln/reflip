"""Invisible-character cleaner: the negative control.

Every "Claude watermark remover" website does this and nothing else: delete zero-width
characters, soft hyphens and exotic spaces. It cannot touch a SynthID watermark, which
lives in the choice of words, not in the characters. It is here so that the benchmark
can show that (the detector does not move), and as a courtesy cleaner for text that
really does carry copy-paste junk. `scan` powers `reflip check`.
"""
from __future__ import annotations

import re
import unicodedata

from . import Options, TransformResult, register

INVISIBLE = frozenset(
    [0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0x2060, 0x2061, 0x2062, 0x2063, 0x2064,
     0xFEFF, 0x00AD, 0x180E, 0x061C, 0x034F,
     0x202A, 0x202B, 0x202C, 0x202D, 0x202E, 0x2066, 0x2067, 0x2068, 0x2069]   # text-direction controls
)
_TAG_LO, _TAG_HI = 0xE0000, 0xE007F   # tag characters: a whole hidden sentence can be written in them
EXOTIC_SPACES = frozenset(
    [0x00A0, 0x202F, 0x2007, 0x2009, 0x200A, 0x3000, 0x2002, 0x2003, 0x2004, 0x2005,
     0x2006, 0x2008, 0x205F, 0x1680]
)
_VS_LO, _VS_HI = 0xFE00, 0xFE0F  # variation selectors: kept after emoji-range characters
_FENCE = re.compile(r"```.*?```", re.S)


def _name(ch: str) -> str:
    try:
        return unicodedata.name(ch)
    except ValueError:
        return f"U+{ord(ch):04X}"


# The flags of England, Scotland and Wales are a black flag followed by tag characters: those stay.
_FLAG = re.compile("\U0001F3F4[\U000E0020-\U000E007E]+\U000E007F")


def _targets(text: str):
    """Every character with whether it is one of those looked for."""
    flags = [m.span() for m in _FLAG.finditer(text)] if "\U0001F3F4" in text else []
    prev = None
    for i, ch in enumerate(text):
        o = ord(ch)
        hit = (o in INVISIBLE or o in EXOTIC_SPACES
               or (_TAG_LO <= o <= _TAG_HI and not any(a <= i < b for a, b in flags))
               # a variation selector is kept after emoji-range characters
               or (_VS_LO <= o <= _VS_HI and not (prev is not None and ord(prev) >= 0x2600)))
        yield ch, hit
        prev = ch


def scan(text: str) -> dict[str, int]:
    """Counts of invisible / exotic characters, by Unicode name."""
    found: dict[str, int] = {}
    for ch, hit in _targets(text):
        if hit:
            n = _name(ch)
            found[n] = found.get(n, 0) + 1
    return found


def _clean_segment(seg: str) -> tuple[str, int]:
    out = []
    n = 0
    for ch, hit in _targets(seg):
        if hit:
            n += 1
            if ord(ch) in EXOTIC_SPACES:
                out.append(" ")
        else:
            out.append(ch)
    return "".join(out), n


def clean(text: str) -> tuple[str, int]:
    """Remove invisible characters outside fenced code blocks; exotic spaces become spaces."""
    out = []
    n = 0
    pos = 0
    for m in _FENCE.finditer(text):
        seg, k = _clean_segment(text[pos:m.start()])
        out.append(seg)
        n += k
        out.append(m.group(0))
        pos = m.end()
    seg, k = _clean_segment(text[pos:])
    out.append(seg)
    n += k
    return "".join(out), n


@register("unicode")
def unicode_transform(text: str, opts: Options) -> TransformResult:
    found = scan(text)
    new, n = clean(text)
    return TransformResult(text=new, edits=n, notes={"found": found})
