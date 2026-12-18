# -*- coding: utf-8 -*-
"""Công thức (MathML) dùng trong báo cáo. Chuyển sang OMML bằng MML2OMML.XSL của Office."""

M = 'xmlns="http://www.w3.org/1998/Math/MathML"'


def _w(body):
    return f'<math {M}><mstyle displaystyle="true">{body}</mstyle></math>'


TH = '<mi>&#x3B8;</mi>'
THK = '<msub><mi>&#x3B8;</mi><mi>k</mi></msub>'
THH = '<mover accent="true"><mi>&#x3B8;</mi><mo>^</mo></mover>'
PI = lambda x: f'<msub><mi>P</mi><mi>i</mi></msub><mo>(</mo>{x}<mo>)</mo>'
SUMK = '<munderover><mo>&#x2211;</mo><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><mn>41</mn></munderover>'
LPI = f'<mi>L</mi><mo>(</mo><mi mathvariant="bold">u</mi><mo>|</mo>{THK}<mo>)</mo><mi>&#x3C0;</mi><mo>(</mo>{THK}<mo>)</mo>'

EQ = {
    # (2.1) Rasch 1PL
    'rasch': _w(f'{PI(TH)}<mo>=</mo><mi>P</mi><mo>(</mo><msub><mi>X</mi><mi>i</mi></msub><mo>=</mo><mn>1</mn><mo>|</mo>{TH}<mo>,</mo><msub><mi>b</mi><mi>i</mi></msub><mo>)</mo><mo>=</mo>'
                f'<mfrac><mn>1</mn><mrow><mn>1</mn><mo>+</mo><msup><mi>e</mi><mrow><mo>&#x2212;</mo><mo>(</mo>{TH}<mo>&#x2212;</mo><msub><mi>b</mi><mi>i</mi></msub><mo>)</mo></mrow></msup></mrow></mfrac>'),
    # (2.2) Item information
    'info': _w(f'<msub><mi>I</mi><mi>i</mi></msub><mo>(</mo>{TH}<mo>)</mo><mo>=</mo>{PI(TH)}<mo>[</mo><mn>1</mn><mo>&#x2212;</mo>{PI(TH)}<mo>]</mo>'),
    # (2.3) Imax
    'imax': _w(f'<munder><mi>max</mi>{TH}</munder><msub><mi>I</mi><mi>i</mi></msub><mo>(</mo>{TH}<mo>)</mo><mo>=</mo><msub><mi>I</mi><mi>i</mi></msub><mo>(</mo><msub><mi>b</mi><mi>i</mi></msub><mo>)</mo><mo>=</mo><mn>0,5</mn><mo>&#xB7;</mo><mn>0,5</mn><mo>=</mo><mn>0,25</mn>'),
    # (2.4) posterior precision bound
    'sebound': _w(f'<mi>SE</mi><mo>(</mo>{THH}<mo>)</mo><mo>&#x2248;</mo><mfrac><mn>1</mn><msqrt><mrow><mfrac><mn>1</mn><msup><mi>&#x3C3;</mi><mn>2</mn></msup></mfrac><mo>+</mo><munderover><mo>&#x2211;</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>I</mi><mi>i</mi></msub><mo>(</mo>{THH}<mo>)</mo></mrow></msqrt></mfrac>'
                  f'<mo>&#x2265;</mo><mfrac><mn>1</mn><msqrt><mrow><mn>1</mn><mo>+</mo><mn>0,25</mn><mi>n</mi></mrow></msqrt></mfrac>'),
    # (2.5) grid
    'grid': _w(f'{THK}<mo>=</mo><mo>&#x2212;</mo><mn>4</mn><mo>+</mo><mn>0,2</mn><mo>(</mo><mi>k</mi><mo>&#x2212;</mo><mn>1</mn><mo>)</mo><mo>,</mo><mspace width="1em"/><mi>k</mi><mo>=</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo>,</mo><mo>&#x2026;</mo><mo>,</mo><mn>41</mn><mo>;</mo><mspace width="1em"/><mi>&#x3C0;</mi><mo>(</mo>{THK}<mo>)</mo><mo>&#x221D;</mo><msup><mi>e</mi><mrow><mo>&#x2212;</mo><msubsup><mi>&#x3B8;</mi><mi>k</mi><mn>2</mn></msubsup><mo>/</mo><mn>2</mn></mrow></msup>'),
    # (2.6) likelihood
    'lik': _w(f'<mi>L</mi><mo>(</mo><mi mathvariant="bold">u</mi><mo>|</mo>{THK}<mo>)</mo><mo>=</mo><munderover><mo>&#x220F;</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover>'
              f'<msub><mi>P</mi><mi>i</mi></msub><msup><mrow><mo>(</mo>{THK}<mo>)</mo></mrow><msub><mi>u</mi><mi>i</mi></msub></msup><msup><mrow><mo>[</mo><mn>1</mn><mo>&#x2212;</mo><msub><mi>P</mi><mi>i</mi></msub><mo>(</mo>{THK}<mo>)</mo><mo>]</mo></mrow><mrow><mn>1</mn><mo>&#x2212;</mo><msub><mi>u</mi><mi>i</mi></msub></mrow></msup>'),
    # (2.7) EAP
    'eap': _w(f'<msub>{THH}<mi>EAP</mi></msub><mo>=</mo><mfrac><mrow>{SUMK}{THK}<mo>&#xB7;</mo>{LPI}</mrow><mrow>{SUMK}{LPI}</mrow></mfrac>'),
    # (2.8) SE
    'se': _w(f'<mi>SE</mi><mo>(</mo>{THH}<mo>)</mo><mo>=</mo><msqrt><mfrac><mrow>{SUMK}<msup><mrow><mo>(</mo>{THK}<mo>&#x2212;</mo><msub>{THH}<mi>EAP</mi></msub><mo>)</mo></mrow><mn>2</mn></msup><mo>&#xB7;</mo>{LPI}</mrow><mrow>{SUMK}{LPI}</mrow></mfrac></msqrt>'),
    # (2.9) Levenshtein similarity
    'lev': _w('<msub><mi>sim</mi><mi>L</mi></msub><mo>(</mo><mi>a</mi><mo>,</mo><mi>b</mi><mo>)</mo><mo>=</mo><mn>1</mn><mo>&#x2212;</mo><mfrac><mrow><msub><mi>d</mi><mi>L</mi></msub><mo>(</mo><mi>a</mi><mo>,</mo><mi>b</mi><mo>)</mo></mrow><mrow><mi>max</mi><mo>(</mo><mo>|</mo><mi>a</mi><mo>|</mo><mo>,</mo><mo>|</mo><mi>b</mi><mo>|</mo><mo>)</mo></mrow></mfrac>'),
    # (2.10) trigram
    'trgm': _w('<msub><mi>sim</mi><mi>T</mi></msub><mo>(</mo><mi>a</mi><mo>,</mo><mi>b</mi><mo>)</mo><mo>=</mo><mfrac><mrow><mo>|</mo><mi>T</mi><mo>(</mo><mi>a</mi><mo>)</mo><mo>&#x2229;</mo><mi>T</mi><mo>(</mo><mi>b</mi><mo>)</mo><mo>|</mo></mrow><mrow><mo>|</mo><mi>T</mi><mo>(</mo><mi>a</mi><mo>)</mo><mo>&#x222A;</mo><mi>T</mi><mo>(</mo><mi>b</mi><mo>)</mo><mo>|</mo></mrow></mfrac>'),
    # (2.11) cosine
    'cos': _w('<mi>cos</mi><mo>(</mo><mi mathvariant="bold">u</mi><mo>,</mo><mi mathvariant="bold">v</mi><mo>)</mo><mo>=</mo><mfrac><mrow><munderover><mo>&#x2211;</mo><mrow><mi>j</mi><mo>=</mo><mn>1</mn></mrow><mi>d</mi></munderover><msub><mi>u</mi><mi>j</mi></msub><msub><mi>v</mi><mi>j</mi></msub></mrow><mrow><msqrt><mrow><munderover><mo>&#x2211;</mo><mrow><mi>j</mi><mo>=</mo><mn>1</mn></mrow><mi>d</mi></munderover><msubsup><mi>u</mi><mi>j</mi><mn>2</mn></msubsup></mrow></msqrt><mo>&#xB7;</mo><msqrt><mrow><munderover><mo>&#x2211;</mo><mrow><mi>j</mi><mo>=</mo><mn>1</mn></mrow><mi>d</mi></munderover><msubsup><mi>v</mi><mi>j</mi><mn>2</mn></msubsup></mrow></msqrt></mrow></mfrac>'),
}
