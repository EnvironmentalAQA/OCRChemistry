"""Chemistry text markup -> HTML (site) and reportlab paragraph markup (PDF).

{H2SO4} -> H<sub>2</sub>SO<sub>4</sub>;  {SO4^2-} -> SO<sub>4</sub><sup>2-</sup>;
{CuSO4•5H2O}: the 5 after • is a coefficient;  digits are subscripts only after a letter, ')' or ']'.
Outside braces: x^-3 / x^2+ -> superscript;  K_a, t_{1/2} -> subscript;  -> and <=> arrows.
"""
import re, html as _html

MINUS = "–"   # OCR prints charges and negative powers with an en dash


def _formula(f, sub, sup):
    out, i = [], 0
    while i < len(f):
        ch = f[i]
        if ch == "^":
            m = re.match(r"\^([0-9]*[+\-–]|[+\-–]?[0-9]+|[•])", f[i:])
            if m:
                out.append(sup(m.group(1).replace("-", MINUS)))
                i += len(m.group(0))
                continue
        if ch.isdigit():
            j = i
            while j < len(f) and f[j].isdigit():
                j += 1
            prev = f[i - 1] if i else ""
            if prev and (prev.isalpha() or prev in ")]"):
                out.append(sub(f[i:j]))
            else:
                out.append(f[i:j])
            i = j
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _apply(s, sub, sup):
    s = s.replace("<=>", "⇌").replace("->", "→")
    s = re.sub(r"_\{([^{}]+)\}", lambda m: sub(m.group(1)), s)
    s = re.sub(r"\^\{([^{}]+)\}", lambda m: sup(m.group(1).replace("-", MINUS)), s)
    s = re.sub(r"\{([^{}]+)\}", lambda m: _formula(m.group(1), sub, sup), s)
    s = re.sub(r"(?<=[A-Za-z∆ΔӨө\)])_([a-z0-9]+)", lambda m: sub(m.group(1)), s)
    s = re.sub(r"(?<=\S)\^([+\-–]?\d+[+\-–]?|[+\-–])", lambda m: sup(m.group(1).replace("-", MINUS)), s)
    s = re.sub(r"(?<=\S)\^(ө|o\b)", lambda m: sup("ө"), s)
    return s


def html(s):
    """Markup -> HTML.  The source may contain <b>, <i>, <br> and &entities;."""
    if not s:
        return ""
    return _apply(s, lambda x: f"<sub>{x}</sub>", lambda x: f"<sup>{x}</sup>")


SYM_CHARS = "⇌⇄≡≈"   # glyphs Arial lacks -> drawn in the symbol font


def pdf(s):
    """Markup -> reportlab paragraph markup (Arial + a symbol font for ⇌)."""
    if not s:
        return ""
    s = _apply(s, lambda x: f"<sub>{x}</sub>", lambda x: f"<super>{x}</super>")
    s = s.replace("<br>", "<br/>")
    s = re.sub(f"([{SYM_CHARS}])", r'<font name="Sym">\1</font>', s)
    return s


def plain(s):
    """Markup -> plain text (search index, titles)."""
    if not s:
        return ""
    s = _apply(s, lambda x: x, lambda x: x)
    s = re.sub(r"<[^>]+>", "", s)
    return _html.unescape(s)


if __name__ == "__main__":
    for t in ["{H2SO4}", "{SO4^2-}", "{[Cu(H2O)6]^2+}", "{CuSO4•5H2O}", "2{Fe2O3} + 3C -> 4Fe", "mol dm^-3", "K_a and t_{1/2}", "{Cr2O7^2-}/{H^+}", "∆_fH", "{NH4^+}", "{Cl^-}", "{2H2O}"]:
        print(t, "=>", html(t))
