r"""Theme-adaptive 5-layer ``.euclid-graphic`` SVG figure generators for ``geometor.kayser``.

Produces four calibrated, zero-JavaScript vector figures built strictly from exact
symbolic computations in :mod:`geometor.kayser`:

1. ``kayser_lambdoma_diamond.svg`` — :math:`8 \times 8` Diamond Lambdoma
   :math:`(p - q, p + q)` anchored at :math:`(0, 0)` with projective
   *Tonwertstrahlen* rays and prime-limit color coding.
2. ``kayser_dur_moll_duality.svg`` — Projective *Dur* (Major :math:`4:5:6`) vs
   *Moll* (Minor :math:`15:12:10`) reciprocal involution and monochord harmonic
   conjugate transversal :math:`(1, 2; 4/3, 0) = -1`.
3. ``kayser_teilungskanon.svg`` — Pure straightedge-only Villard de Honnecourt
   harmonic square rendered directly through :func:`geometor.explorer.render.render_model_svg`.
4. ``kayser_ektypik_complication.svg`` — Victor Goldschmidt's Law of Complication
   (:math:`N_0 \to N_3`) Farey / Stern–Brocot mediant arcs and crystal-zone face spreads.

Note:
    Never overwrites ``docsrc/_static/medallion.svg`` (preserved from Portrait Study 44).
"""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp
from geometor.explorer.render import render_model_svg

from .duality import compute_harmonic_means, prove_dur_moll_duality, verify_transversal_invariance
from .ektypik import complication_series, verify_complication_series
from .lambdoma import lambdoma_lattice, tonwertstrahlen
from .teilungskanon import build_teilungskanon_model

__all__ = [
    "generate_all_figures",
    "render_dur_moll_duality_svg",
    "render_ektypik_complication_svg",
    "render_lambdoma_diamond_svg",
    "render_teilungskanon_svg",
]


def _fmt(value: float) -> str:
    """Format a coordinate float cleanly without trailing noise."""
    if abs(value - round(value)) < 1e-6:
        return str(round(value))
    return f"{value:.2f}"


def _num(expr: sp.Expr) -> float:
    """Convert an exact SymPy expression to float strictly at SVG serialization."""
    return float(sp.N(sp.re(expr), 20))


def _kayser_css_block() -> str:
    """Return theme-adaptive ``--geom-*`` CSS rules shared by analytic Kayser figures."""
    return """  <style>
    .kayser-diagram {
      --geom-canvas-bg: transparent;
      --geom-fg: #e2e8f0;
      --geom-muted: #94a3b8;
      --geom-grid: rgba(148, 163, 184, 0.22);
      --geom-axis: #94a3b8;
      --geom-accent: #e8b85a;
      --geom-accent-bg: rgba(232, 184, 90, 0.16);
      --geom-assert: #5ec27e;
      --geom-assert-bg: rgba(94, 194, 126, 0.14);
      --geom-coincide: #38bdf8;
      --geom-coincide-bg: rgba(56, 189, 248, 0.14);
      --geom-rose: #fb7185;
      --geom-rose-bg: rgba(251, 113, 133, 0.14);
      --geom-panel-stroke: rgba(148, 163, 184, 0.28);
      --geom-point-stroke: #0f172a;
      --geom-font-sans: 'Fira Sans Condensed', 'Fira Sans', system-ui, sans-serif;
      --geom-font-mono: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-family: var(--geom-font-sans);
    }
    @media (prefers-color-scheme: light) {
      .kayser-diagram {
        --geom-fg: #18181b;
        --geom-muted: #52525b;
        --geom-grid: rgba(82, 82, 91, 0.18);
        --geom-axis: #52525b;
        --geom-accent: #b07f10;
        --geom-accent-bg: rgba(176, 127, 16, 0.14);
        --geom-assert: #15803d;
        --geom-assert-bg: rgba(21, 128, 61, 0.12);
        --geom-coincide: #0284c7;
        --geom-coincide-bg: rgba(2, 132, 199, 0.12);
        --geom-rose: #be123c;
        --geom-rose-bg: rgba(190, 18, 60, 0.12);
        --geom-panel-stroke: rgba(82, 82, 91, 0.24);
        --geom-point-stroke: #ffffff;
      }
    }
    body.light-mode .kayser-diagram,
    [data-theme="light"] .kayser-diagram,
    [data-geom-theme="light"] .kayser-diagram {
      --geom-fg: #18181b;
      --geom-muted: #52525b;
      --geom-grid: rgba(82, 82, 91, 0.18);
      --geom-axis: #52525b;
      --geom-accent: #b07f10;
      --geom-accent-bg: rgba(176, 127, 16, 0.14);
      --geom-assert: #15803d;
      --geom-assert-bg: rgba(21, 128, 61, 0.12);
      --geom-coincide: #0284c7;
      --geom-coincide-bg: rgba(2, 132, 199, 0.12);
      --geom-rose: #be123c;
      --geom-rose-bg: rgba(190, 18, 60, 0.12);
      --geom-panel-stroke: rgba(82, 82, 91, 0.24);
      --geom-point-stroke: #ffffff;
    }
    .kayser-diagram .title {
      fill: var(--geom-fg);
      font-size: 14.5px;
      font-weight: 700;
    }
    .kayser-diagram .subtitle {
      fill: var(--geom-muted);
      font-size: 11px;
    }
    .kayser-diagram .tick-label {
      fill: var(--geom-muted);
      font-family: var(--geom-font-mono);
      font-size: 10px;
    }
    .kayser-diagram .node-label {
      fill: var(--geom-fg);
      font-family: var(--geom-font-mono);
      font-size: 9.5px;
      font-weight: 600;
    }
    .kayser-diagram .note-label {
      fill: var(--geom-fg);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 600;
    }
    .kayser-diagram .gold-label {
      fill: var(--geom-accent);
      font-family: var(--geom-font-mono);
      font-size: 10.5px;
      font-weight: 700;
    }
    .kayser-diagram .green-label {
      fill: var(--geom-assert);
      font-family: var(--geom-font-mono);
      font-size: 10.5px;
      font-weight: 700;
    }
    .kayser-diagram .cyan-label {
      fill: var(--geom-coincide);
      font-family: var(--geom-font-mono);
      font-size: 10.5px;
      font-weight: 700;
    }
    .kayser-diagram .rose-label {
      fill: var(--geom-rose);
      font-family: var(--geom-font-mono);
      font-size: 10.5px;
      font-weight: 700;
    }
  </style>"""


def _limit_color(limit: int) -> str:
    """Map an exact prime limit to its canonical ``--geom-*`` stroke/fill token."""
    if limit <= 2:
        return "var(--geom-accent)"
    if limit == 3:
        return "var(--geom-assert)"
    if limit == 5:
        return "var(--geom-coincide)"
    return "var(--geom-rose)"


def render_lambdoma_diamond_svg(order: int = 8) -> str:
    r"""Render the :math:`8 \times 8` Diamond Lambdoma with projective *Tonwertstrahlen* rays.

    Plots every node :math:`(p, q)` at its exact diamond coordinate :math:`(p - q, p + q)`
    anchored at origin :math:`(0, 0)`, draws the projective pencil of constant-ratio rays
    from :math:`(0, 0)`, highlights the *Dur* (:math:`p > q`) and *Moll* (:math:`p < q`)
    wings, and color-codes nodes by exact prime limit (2-, 3-, 5-, and 7-limit).

    Args:
        order: Lattice order :math:`N` (default ``8``).

    Returns:
        Valid 5-layer ``.euclid-graphic`` SVG string with zero inline ``<script>``.
    """
    grid = lambdoma_lattice(order)
    rays = tonwertstrahlen(order)

    cx = 440.0
    oy = 76.0
    step_x = 46.0
    step_y = 26.0

    def map_d(dx: int, dy: int) -> tuple[float, float]:
        return (cx + dx * step_x, oy + dy * step_y)

    # Outer diamond boundary: (1,1)->(N,1)->(N,N)->(1,N)
    c_top = map_d(0, 2)
    c_right = map_d(order - 1, order + 1)
    c_bot = map_d(0, 2 * order)
    c_left = map_d(-(order - 1), order + 1)
    diamond_poly = " ".join(
        f"{_fmt(x)},{_fmt(y)}" for x, y in (c_top, c_right, c_bot, c_left)
    )
    dur_wing = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in (c_top, c_right, c_bot))
    moll_wing = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in (c_top, c_bot, c_left))

    graphics_lines = [
        f'    <polygon points="{dur_wing}" fill="var(--geom-accent-bg)" opacity="0.32"/>',
        f'    <polygon points="{moll_wing}" fill="var(--geom-coincide-bg)" opacity="0.32"/>',
        f'    <polygon points="{diamond_poly}" fill="none" stroke="var(--geom-panel-stroke)" '
        'stroke-width="1.3"/>',
    ]

    # Highlight the 4:5:6 Major and 1/4:1/5:1/6 Minor generating rays + unison spine
    key_rays = {
        sp.Rational(1, 1): ("var(--geom-accent)", 2.3),
        sp.Rational(2, 1): ("var(--geom-accent)", 1.5),
        sp.Rational(1, 2): ("var(--geom-accent)", 1.5),
        sp.Rational(3, 2): ("var(--geom-assert)", 1.9),
        sp.Rational(2, 3): ("var(--geom-assert)", 1.9),
        sp.Rational(4, 3): ("var(--geom-assert)", 1.5),
        sp.Rational(3, 4): ("var(--geom-assert)", 1.5),
        sp.Rational(5, 4): ("var(--geom-coincide)", 1.8),
        sp.Rational(4, 5): ("var(--geom-coincide)", 1.8),
        sp.Rational(6, 5): ("var(--geom-coincide)", 1.4),
        sp.Rational(5, 6): ("var(--geom-coincide)", 1.4),
        sp.Rational(7, 4): ("var(--geom-rose)", 1.3),
        sp.Rational(4, 7): ("var(--geom-rose)", 1.3),
    }

    highlights_lines: list[str] = [
        f'    <circle cx="{_fmt(cx)}" cy="{_fmt(oy)}" r="9.5" '
        'fill="var(--geom-accent-bg)" stroke="var(--geom-accent)" stroke-width="1.4"/>',
    ]

    elements_lines: list[str] = []
    # Subtle lattice grid diagonals along constant p and constant q
    for k in range(1, order + 1):
        p1 = map_d(k - 1, k + 1)
        p2 = map_d(k - order, k + order)
        elements_lines.append(
            f'    <line x1="{_fmt(p1[0])}" y1="{_fmt(p1[1])}" '
            f'x2="{_fmt(p2[0])}" y2="{_fmt(p2[1])}" '
            'stroke="var(--geom-grid)" stroke-width="0.9"/>'
        )
        q1 = map_d(1 - k, 1 + k)
        q2 = map_d(order - k, order + k)
        elements_lines.append(
            f'    <line x1="{_fmt(q1[0])}" y1="{_fmt(q1[1])}" '
            f'x2="{_fmt(q2[0])}" y2="{_fmt(q2[1])}" '
            'stroke="var(--geom-grid)" stroke-width="0.9"/>'
        )

    # Projective Tonwertstrahlen rays from anchor (0, 0)
    for ratio, nodes in rays.items():
        furthest = nodes[-1]
        dx, dy = int(furthest.diamond_coords[0]), int(furthest.diamond_coords[1])
        tx, ty = map_d(dx, dy)
        if ratio in key_rays:
            col, sw = key_rays[ratio]
            elements_lines.append(
                f'    <line x1="{_fmt(cx)}" y1="{_fmt(oy)}" '
                f'x2="{_fmt(tx)}" y2="{_fmt(ty)}" '
                f'stroke="{col}" stroke-width="{_fmt(sw)}" opacity="0.88"/>'
            )
        elif len(nodes) >= 2:
            elements_lines.append(
                f'    <line x1="{_fmt(cx)}" y1="{_fmt(oy)}" '
                f'x2="{_fmt(tx)}" y2="{_fmt(ty)}" '
                'stroke="var(--geom-muted)" stroke-width="0.85" '
                'stroke-dasharray="3 3" opacity="0.45"/>'
            )

    points_lines: list[str] = [
        f'    <circle cx="{_fmt(cx)}" cy="{_fmt(oy)}" r="5.0" '
        'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="1.8"/>',
    ]
    labels_lines: list[str] = [
        '    <text x="440" y="28" text-anchor="middle" class="title">'
        '8 × 8 Diamond Lambdoma Lattice &amp; Projective Tonwertstrahlen</text>',
        '    <text x="440" y="46" text-anchor="middle" class="subtitle">'
        'Exact embedding (p − q, p + q) anchored at (0, 0) · 64 nodes · 43 distinct rays '
        'in P¹(Q⁺)</text>',
        f'    <text x="{_fmt(cx)}" y="{_fmt(oy - 14)}" text-anchor="middle" '
        'class="gold-label">0/0 Anchor (0, 0)</text>',
        '    <text x="150" y="138" text-anchor="middle" class="cyan-label">'
        '← MOLL (Undertones · p &lt; q)</text>',
        '    <text x="730" y="138" text-anchor="middle" class="gold-label">'
        'DUR (Overtones · p &gt; q) →</text>',
    ]

    for row in grid:
        for node in row:
            dx, dy = int(node.diamond_coords[0]), int(node.diamond_coords[1])
            px, py = map_d(dx, dy)
            col = _limit_color(node.prime_limit)
            is_prim = node.ray_scale == 1
            rad = 5.4 if is_prim else 3.8
            stroke_w = "1.7" if is_prim else "1.2"
            points_lines.append(
                f'    <circle cx="{_fmt(px)}" cy="{_fmt(py)}" r="{_fmt(rad)}" '
                f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="{stroke_w}"/>'
            )
            if not is_prim:
                highlights_lines.append(
                    f'    <circle cx="{_fmt(px)}" cy="{_fmt(py)}" r="6.8" '
                    f'fill="none" stroke="{col}" stroke-width="0.9" opacity="0.55"/>'
                )
            # Label crisp primary nodes and unison spine cleanly without clutter
            if (node.p <= 5 and node.q <= 5 and is_prim) or (
                node.p == node.q and node.p in (1, 2, 4, 8)
            ) or (node.p in (1, order) and node.q in (1, order)) or (
                (node.p, node.q) in ((7, 4), (4, 7), (6, 5), (5, 6), (8, 5), (5, 8))
            ):
                lbl = f"{node.p}/{node.q}"
                oy_lbl = -9.0 if node.p == node.q else (-8.5 if dy <= order + 1 else 14.5)
                labels_lines.append(
                    f'    <text x="{_fmt(px)}" y="{_fmt(py + oy_lbl)}" text-anchor="middle" '
                    f'class="node-label">{lbl}</text>'
                )

    # Prime-limit legend at bottom
    leg_y = 532.0
    legend_items = (
        (132.0, "var(--geom-accent)", "gold-label", "1/2-Limit (Octave/Unison)"),
        (322.0, "var(--geom-assert)", "green-label", "3-Limit (Pythagorean)"),
        (500.0, "var(--geom-coincide)", "cyan-label", "5-Limit (Ptolemaic/Just)"),
        (686.0, "var(--geom-rose)", "rose-label", "7-Limit (Septimal)"),
    )
    for lx, col, cls, text in legend_items:
        points_lines.append(
            f'    <circle cx="{_fmt(lx)}" cy="{_fmt(leg_y - 4)}" r="4.6" '
            f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="1.4"/>'
        )
        labels_lines.append(
            f'    <text x="{_fmt(lx + 10)}" y="{_fmt(leg_y)}" class="{cls}">{text}</text>'
        )

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 554" '
            'width="880" height="554" class="geometor-svg euclid-graphic kayser-diagram" '
            'data-graphic-id="kayser-lambdoma-diamond">',
            _kayser_css_block(),
            "  <defs/>",
            '  <g data-layer="graphics" id="graphics">',
            *graphics_lines,
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            *highlights_lines,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels_lines,
            "  </g>",
            "</svg>\n",
        ]
    )


def render_dur_moll_duality_svg() -> str:
    r"""Render the *Dur*/*Moll* projective involution and monochord harmonic conjugate figure.

    Left panel maps the exact reciprocal involution :math:`\iota(p/q) = q/p` exchanging the
    overtone Major (*Dur*) triad :math:`4:5:6` (:math:`1, 5/4, 3/2`) and undertone Minor
    (*Moll*) triad :math:`15:12:10` (:math:`1, 6/5, 3/2`) across unison :math:`1/1`.
    Right panel displays the monochord transversal :math:`p + q = 12` cutting the four
    harmonic rays :math:`(1, 2; 4/3, 0)` with exact Staudt cross-ratio :math:`-1`.

    Returns:
        Valid 5-layer ``.euclid-graphic`` SVG string with zero inline ``<script>``.
    """
    proof = prove_dur_moll_duality()
    means = compute_harmonic_means(1, 2)
    trans = verify_transversal_invariance()
    if not (proof.proved and means.is_harmonic_range and trans.is_harmonic):
        msg = "Dur/Moll duality verification failed prior to SVG rendering."
        raise ValueError(msg)

    # Left panel: Logarithmic pitch axis centered at 1/1 -> log2(r) in [-1.15, +1.15]
    lx0, ly0, lw, lh = 42.0, 64.0, 386.0, 310.0
    lcx = lx0 + lw / 2.0
    l_scale = 152.0
    y_dur = ly0 + 96.0
    y_axis = ly0 + 166.0
    y_moll = ly0 + 236.0

    def map_log(ratio: sp.Rational) -> float:
        return lcx + math.log2(_num(ratio)) * l_scale

    # Major ratios (1, 5/4, 3/2) and mirror reciprocals (1, 4/5, 2/3)
    dur_x = [map_log(r) for r in proof.major_ratios]
    moll_x = [map_log(r) for r in proof.involution_of_major]
    oct_hi = map_log(sp.Rational(2, 1))
    oct_lo = map_log(sp.Rational(1, 2))

    # Right panel: Pencil from O(0, 0) intersecting transversal y = 12 for rays (0, 1, 4/3, 2)
    rx0, ry0, rw, rh = 456.0, 64.0, 382.0, 310.0
    rox, roy = rx0 + rw * 0.50, ry0 + 46.0
    ty_line = ry0 + 224.0
    # Transversal x-coords in [-12, 4]: map x in [-13.5, 6.5] -> [rx0 + 24, rx0 + rw - 24]
    r_xmin, r_xmax = -13.5, 6.5

    def map_tx(x_val: float) -> float:
        return rx0 + 26.0 + ((x_val - r_xmin) / (r_xmax - r_xmin)) * (rw - 52.0)

    t_pts = [
        (map_tx(_num(pt.x)), ty_line, lbl)
        for pt, lbl in zip(
            trans.intersection_points,
            ("A (r=1)", "B (r=2)", "C (r=4/3)", "D (r=0)"),
            strict=True,
        )
    ]

    graphics_lines = [
        f'    <rect x="{_fmt(lx0)}" y="{_fmt(ly0)}" width="{_fmt(lw)}" height="{_fmt(lh)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
        f'    <rect x="{_fmt(rx0)}" y="{_fmt(ry0)}" width="{_fmt(rw)}" height="{_fmt(rh)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
        # Shaded Dur and Moll triad bands
        f'    <rect x="{_fmt(dur_x[0])}" y="{_fmt(y_dur - 18)}" '
        f'width="{_fmt(dur_x[2] - dur_x[0])}" height="36" rx="4" '
        'fill="var(--geom-accent-bg)" stroke="var(--geom-accent)" stroke-width="1.2"/>',
        f'    <rect x="{_fmt(moll_x[2])}" y="{_fmt(y_moll - 18)}" '
        f'width="{_fmt(moll_x[0] - moll_x[2])}" height="36" rx="4" '
        'fill="var(--geom-coincide-bg)" stroke="var(--geom-coincide)" stroke-width="1.2"/>',
    ]

    highlights_lines = [
        # Central mirror line x = lcx (unison 1/1)
        f'    <line x1="{_fmt(lcx)}" y1="{_fmt(ly0 + 18)}" x2="{_fmt(lcx)}" '
        f'y2="{_fmt(ly0 + lh - 18)}" stroke="var(--geom-accent)" stroke-width="1.6" '
        'stroke-dasharray="5 4"/>',
        # Harmonic range highlight bar along transversal
        f'    <line x1="{_fmt(t_pts[3][0])}" y1="{_fmt(ty_line)}" '
        f'x2="{_fmt(t_pts[1][0])}" y2="{_fmt(ty_line)}" '
        'stroke="var(--geom-assert)" stroke-width="5.0" opacity="0.28"/>',
    ]

    elements_lines = [
        # Octave axis on left panel
        f'    <line x1="{_fmt(oct_lo)}" y1="{_fmt(y_axis)}" x2="{_fmt(oct_hi)}" '
        f'y2="{_fmt(y_axis)}" stroke="var(--geom-axis)" stroke-width="1.4"/>',
        # Mirror curves linking 5/4 <-> 4/5 and 3/2 <-> 2/3
        f'    <path d="M {_fmt(dur_x[1])} {_fmt(y_dur + 18)} '
        f'C {_fmt(dur_x[1])} {_fmt(y_axis)} {_fmt(moll_x[1])} {_fmt(y_axis)} '
        f'{_fmt(moll_x[1])} {_fmt(y_moll - 18)}" fill="none" '
        'stroke="var(--geom-assert)" stroke-width="1.6" stroke-dasharray="4 3"/>',
        f'    <path d="M {_fmt(dur_x[2])} {_fmt(y_dur + 18)} '
        f'C {_fmt(dur_x[2])} {_fmt(y_axis + 12)} {_fmt(moll_x[2])} {_fmt(y_axis - 12)} '
        f'{_fmt(moll_x[2])} {_fmt(y_moll - 18)}" fill="none" '
        'stroke="var(--geom-rose)" stroke-width="1.6" stroke-dasharray="4 3"/>',
        # Right panel transversal line y = 12
        f'    <line x1="{_fmt(rx0 + 18)}" y1="{_fmt(ty_line)}" '
        f'x2="{_fmt(rx0 + rw - 18)}" y2="{_fmt(ty_line)}" '
        'stroke="var(--geom-fg)" stroke-width="2.0"/>',
    ]

    # Four projective pencil rays from O to transversal points
    ray_cols = (
        "var(--geom-accent)",
        "var(--geom-coincide)",
        "var(--geom-assert)",
        "var(--geom-rose)",
    )
    for (tx, ty, _), col in zip(t_pts, ray_cols, strict=True):
        elements_lines.append(
            f'    <line x1="{_fmt(rox)}" y1="{_fmt(roy)}" x2="{_fmt(tx)}" y2="{_fmt(ty)}" '
            f'stroke="{col}" stroke-width="2.0"/>'
        )

    points_lines: list[str] = [
        f'    <circle cx="{_fmt(oct_lo)}" cy="{_fmt(y_axis)}" r="3.6" '
        'fill="var(--geom-muted)" stroke="var(--geom-point-stroke)" stroke-width="1.4"/>',
        f'    <circle cx="{_fmt(oct_hi)}" cy="{_fmt(y_axis)}" r="3.6" '
        'fill="var(--geom-muted)" stroke="var(--geom-point-stroke)" stroke-width="1.4"/>',
        f'    <circle cx="{_fmt(lcx)}" cy="{_fmt(y_axis)}" r="5.0" '
        'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>',
        f'    <circle cx="{_fmt(rox)}" cy="{_fmt(roy)}" r="5.2" '
        'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="1.7"/>',
    ]
    for dx_pt in dur_x:
        points_lines.append(
            f'    <circle cx="{_fmt(dx_pt)}" cy="{_fmt(y_dur)}" r="5.0" '
            'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>'
        )
    for mx_pt in moll_x:
        points_lines.append(
            f'    <circle cx="{_fmt(mx_pt)}" cy="{_fmt(y_moll)}" r="5.0" '
            'fill="var(--geom-coincide)" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>'
        )
    for (tx, ty, _), col in zip(t_pts, ray_cols, strict=True):
        points_lines.append(
            f'    <circle cx="{_fmt(tx)}" cy="{_fmt(ty)}" r="5.2" '
            f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>'
        )

    labels_lines = [
        '    <text x="42" y="30" class="title">'
        'Projective Involution ι(p/q) = q/p : Dur ↔ Moll</text>',
        '    <text x="42" y="48" class="subtitle">'
        'Major 4:5:6 (1, 5/4, 3/2) ↔ Minor 15:12:10 (1, 6/5, 3/2)</text>',
        '    <text x="456" y="30" class="title">'
        'Monochord Transversal &amp; Harmonic Range</text>',
        '    <text x="456" y="48" class="subtitle">'
        'p + q = 12 cuts rays (1, 2; 4/3, 0) · cross-ratio (A, B; C, D) = −1</text>',
        # Left panel labels
        f'    <text x="{_fmt(dur_x[0])}" y="{_fmt(y_dur - 26)}" text-anchor="middle" '
        'class="gold-label">1/1</text>',
        f'    <text x="{_fmt(dur_x[1])}" y="{_fmt(y_dur - 26)}" text-anchor="middle" '
        'class="gold-label">5/4</text>',
        f'    <text x="{_fmt(dur_x[2])}" y="{_fmt(y_dur - 26)}" text-anchor="middle" '
        'class="gold-label">3/2</text>',
        f'    <text x="{_fmt((dur_x[0] + dur_x[1]) / 2)}" y="{_fmt(y_dur + 4)}" '
        'text-anchor="middle" class="tick-label">×5/4</text>',
        f'    <text x="{_fmt((dur_x[1] + dur_x[2]) / 2)}" y="{_fmt(y_dur + 4)}" '
        'text-anchor="middle" class="tick-label">×6/5</text>',
        f'    <text x="{_fmt(lx0 + 18)}" y="{_fmt(y_dur + 4)}" class="gold-label">'
        'DUR (4:5:6)</text>',
        f'    <text x="{_fmt(moll_x[2])}" y="{_fmt(y_moll + 32)}" text-anchor="middle" '
        'class="cyan-label">2/3</text>',
        f'    <text x="{_fmt(moll_x[1])}" y="{_fmt(y_moll + 32)}" text-anchor="middle" '
        'class="cyan-label">4/5</text>',
        f'    <text x="{_fmt(moll_x[0])}" y="{_fmt(y_moll + 32)}" text-anchor="middle" '
        'class="cyan-label">1/1</text>',
        f'    <text x="{_fmt((moll_x[2] + moll_x[1]) / 2)}" y="{_fmt(y_moll + 4)}" '
        'text-anchor="middle" class="tick-label">×6/5</text>',
        f'    <text x="{_fmt((moll_x[1] + moll_x[0]) / 2)}" y="{_fmt(y_moll + 4)}" '
        'text-anchor="middle" class="tick-label">×5/4</text>',
        f'    <text x="{_fmt(lx0 + lw - 16)}" y="{_fmt(y_moll + 4)}" text-anchor="end" '
        'class="cyan-label">MOLL (1/4:1/5:1/6)</text>',
        f'    <text x="{_fmt(oct_lo)}" y="{_fmt(y_axis - 10)}" text-anchor="middle" '
        'class="tick-label">1/2</text>',
        f'    <text x="{_fmt(oct_hi)}" y="{_fmt(y_axis - 10)}" text-anchor="middle" '
        'class="tick-label">2/1</text>',
        f'    <text x="{_fmt(lcx + 12)}" y="{_fmt(y_axis - 8)}" class="gold-label">'
        'Mirror Axis 1/1</text>',
        f'    <text x="{_fmt(lcx)}" y="{_fmt(ly0 + lh - 14)}" text-anchor="middle" '
        'class="note-label">Log-Frequency Mirror: ι(r) = 1/r · ι² = id</text>',
        # Right panel labels
        f'    <text x="{_fmt(rox)}" y="{_fmt(roy - 14)}" text-anchor="middle" '
        'class="gold-label">Lambdoma Pole O(0, 0)</text>',
        f'    <text x="{_fmt(t_pts[3][0])}" y="{_fmt(ty_line + 20)}" text-anchor="middle" '
        'class="rose-label">D: r=0</text>',
        f'    <text x="{_fmt(t_pts[0][0])}" y="{_fmt(ty_line + 20)}" text-anchor="middle" '
        'class="gold-label">A: r=1</text>',
        f'    <text x="{_fmt(t_pts[2][0])}" y="{_fmt(ty_line + 36)}" text-anchor="middle" '
        'class="green-label">C: r=4/3 (M_H)</text>',
        f'    <text x="{_fmt(t_pts[1][0])}" y="{_fmt(ty_line + 20)}" text-anchor="middle" '
        'class="cyan-label">B: r=2</text>',
        f'    <text x="{_fmt(rx0 + rw / 2)}" y="{_fmt(ty_line + 62)}" text-anchor="middle" '
        'class="green-label">(A, B; C, D) = (1, 2; 4/3, 0) = −1</text>',
        f'    <text x="{_fmt(rx0 + rw / 2)}" y="{_fmt(ly0 + lh - 14)}" text-anchor="middle" '
        'class="note-label">Nicomachus 6 : 8 :: 9 : 12 · M_A · M_H = a b</text>',
    ]

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 400" '
            'width="880" height="400" class="geometor-svg euclid-graphic kayser-diagram" '
            'data-graphic-id="kayser-dur-moll-duality">',
            _kayser_css_block(),
            "  <defs/>",
            '  <g data-layer="graphics" id="graphics">',
            *graphics_lines,
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            *highlights_lines,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels_lines,
            "  </g>",
            "</svg>\n",
        ]
    )


def render_teilungskanon_svg(max_n: int = 6) -> str:
    """Render Villard de Honnecourt's straightedge *Teilungskanon* via ``geometor.explorer.render``.

    Builds the zero-circle :class:`geometor.model.Model` via
    :func:`~geometor.kayser.teilungskanon.build_teilungskanon_model` and delegates rendering
    directly to :func:`geometor.explorer.render.render_model_svg` in Cartesian math space
    (``data-coord-space="math"``) framed cleanly over the unit harmonic square.

    Args:
        max_n: Maximum reciprocal denominator :math:`n` (default ``6``).

    Returns:
        Canonical Explorer 5-layer ``.euclid-graphic`` SVG string with zero inline ``<script>``.
    """
    result = build_teilungskanon_model(max_n=max_n)
    if result.circle_count != 0 or not result.proved:
        msg = "Teilungskanon straightedge verification failed prior to rendering."
        raise ValueError(msg)

    # Frame the unit square [0, 1] x [0, 1] with generous margin (Y-flipped SVG math space)
    return render_model_svg(
        result.model,
        view_box=(-0.22, -1.18, 1.48, 1.36),
        graphic_id="kayser-teilungskanon",
        classes=["kayser-teilungskanon"],
        include_style=True,
        embed_model_json=False,
        clip_lines=True,
        three_vertex_segments=True,
        smart_labels=True,
        width="840",
        height="772",
    )


def render_ektypik_complication_svg(generation: int = 3) -> str:
    r"""Render Goldschmidt's Law of Complication (:math:`N_0 \to N_3`) & crystal face spreads.

    Left panel plots the Farey / Stern–Brocot mediant cascade
    :math:`N_0 = \{0, \infty\} \to N_1 = \{0, 1, \infty\} \to
    N_2 = \{0, 1/2, 1, 2, \infty\} \to N_3 = \{0, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, \infty\}`
    mapped via :math:`u(p, q) = \frac{p}{p + q} \in [0, 1]` with unimodular mediant arcs.
    Right panel plots the 2D crystal-zone normal fan on the unit quadrant showing exact
    Rational Trigonometry spreads :math:`s = p^2 / (p^2 + q^2)`.

    Args:
        generation: Complication order :math:`g` (default ``3``).

    Returns:
        Valid 5-layer ``.euclid-graphic`` SVG string with zero inline ``<script>``.
    """
    ver = verify_complication_series(generation)
    if not (ver.unimodular_neighbors and ver.reciprocal_symmetric):
        msg = "Complication series verification failed prior to rendering."
        raise ValueError(msg)

    terms = complication_series(generation)

    # Left panel: Projective Farey interval u = p / (p + q) in [0, 1]
    lx0, ly0, lw, lh = 42.0, 64.0, 420.0, 320.0
    base_y = ly0 + 246.0

    def map_u(p: int, q: int) -> float:
        u = float(p) / float(p + q)
        return lx0 + 28.0 + u * (lw - 56.0)

    gen_colors = {
        0: "var(--geom-accent)",
        1: "var(--geom-assert)",
        2: "var(--geom-coincide)",
        3: "var(--geom-rose)",
    }

    # Right panel: Crystal-zone normal fan in first quadrant
    rx0, ry0, rw, rh = 486.0, 64.0, 352.0, 320.0
    ox, oy = rx0 + 48.0, ry0 + rh - 54.0
    rad_q = 224.0

    graphics_lines = [
        f'    <rect x="{_fmt(lx0)}" y="{_fmt(ly0)}" width="{_fmt(lw)}" height="{_fmt(lh)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
        f'    <rect x="{_fmt(rx0)}" y="{_fmt(ry0)}" width="{_fmt(rw)}" height="{_fmt(rh)}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1"/>',
        # Quarter-circle sector fill in right panel
        f'    <path d="M {_fmt(ox)} {_fmt(oy)} L {_fmt(ox + rad_q)} {_fmt(oy)} '
        f'A {_fmt(rad_q)} {_fmt(rad_q)} 0 0 0 {_fmt(ox)} {_fmt(oy - rad_q)} Z" '
        'fill="var(--geom-accent-bg)" opacity="0.28"/>',
    ]

    highlights_lines: list[str] = [
        # Highlight unison face (1, 1) at 45 deg (spread = 1/2)
        f'    <circle cx="{_fmt(ox + rad_q * math.sqrt(0.5))}" '
        f'cy="{_fmt(oy - rad_q * math.sqrt(0.5))}" r="9.5" '
        'fill="var(--geom-assert-bg)" stroke="var(--geom-assert)" stroke-width="1.4"/>',
    ]

    elements_lines: list[str] = [
        # Left panel Farey baseline
        f'    <line x1="{_fmt(map_u(0, 1))}" y1="{_fmt(base_y)}" '
        f'x2="{_fmt(map_u(1, 0))}" y2="{_fmt(base_y)}" '
        'stroke="var(--geom-axis)" stroke-width="1.8"/>',
        # Right panel quarter circle arc
        f'    <path d="M {_fmt(ox + rad_q)} {_fmt(oy)} '
        f'A {_fmt(rad_q)} {_fmt(rad_q)} 0 0 0 {_fmt(ox)} {_fmt(oy - rad_q)}" '
        'fill="none" stroke="var(--geom-muted)" stroke-width="1.4"/>',
    ]

    # Mediant arcs for each generation g = 1..generation
    for g in range(1, generation + 1):
        prev_terms = complication_series(g - 1)
        col = gen_colors.get(g, "var(--geom-rose)")
        for idx in range(len(prev_terms) - 1):
            t1, t2 = prev_terms[idx], prev_terms[idx + 1]
            x1 = map_u(t1.p, t1.q)
            x2 = map_u(t2.p, t2.q)
            r_arc = (x2 - x1) / 2.0
            elements_lines.append(
                f'    <path d="M {_fmt(x1)} {_fmt(base_y)} '
                f'A {_fmt(r_arc)} {_fmt(r_arc)} 0 0 1 {_fmt(x2)} {_fmt(base_y)}" '
                f'fill="none" stroke="{col}" stroke-width="{_fmt(2.2 - 0.35 * (g - 1))}" '
                'opacity="0.88"/>'
            )

    # Right panel crystal-zone rays (q along horizontal basal axis, p along vertical prism axis)
    points_lines: list[str] = [
        f'    <circle cx="{_fmt(ox)}" cy="{_fmt(oy)}" r="4.5" '
        'fill="var(--geom-fg)" stroke="var(--geom-point-stroke)" stroke-width="1.5"/>',
    ]
    labels_lines: list[str] = [
        '    <text x="42" y="30" class="title">'
        'Goldschmidt Law of Complication (N₀ → N₃)</text>',
        '    <text x="42" y="48" class="subtitle">'
        'Stern–Brocot mediants (p₁+p₂)/(q₁+q₂) · p₂q₁ − p₁q₂ = +1</text>',
        '    <text x="486" y="30" class="title">'
        'Crystal-Zone Normals &amp; Exact Spreads</text>',
        '    <text x="486" y="48" class="subtitle">'
        'Rational Trigonometry spread s = p² / (p² + q²) ∈ Q</text>',
        f'    <text x="{_fmt(lx0 + lw / 2)}" y="{_fmt(ly0 + lh - 14)}" text-anchor="middle" '
        'class="note-label">N₃ = {0, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, ∞} · |N_g| = 2^g + 1</text>',
        f'    <text x="{_fmt(rx0 + rw / 2)}" y="{_fmt(ry0 + rh - 14)}" text-anchor="middle" '
        'class="note-label">Adjacent Spread s = 1 / [(p₁²+q₁²)(p₂²+q₂²)]</text>',
    ]

    for idx, term in enumerate(terms):
        col = gen_colors.get(term.generation, "var(--geom-rose)")
        ux = map_u(term.p, term.q)
        points_lines.append(
            f'    <circle cx="{_fmt(ux)}" cy="{_fmt(base_y)}" r="5.0" '
            f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>'
        )
        lbl = "∞" if term.q == 0 else (str(term.p) if term.q == 1 else f"{term.p}/{term.q}")
        y_off = 20.0 if idx % 2 == 0 else 36.0
        labels_lines.append(
            f'    <text x="{_fmt(ux)}" y="{_fmt(base_y + y_off)}" text-anchor="middle" '
            f'class="node-label">{lbl}</text>'
        )

        # Right panel unit ray: direction (q, p) normalized to quarter-circle
        norm = math.hypot(float(term.q), float(term.p))
        ex = ox + rad_q * (float(term.q) / norm)
        ey = oy - rad_q * (float(term.p) / norm)
        elements_lines.append(
            f'    <line x1="{_fmt(ox)}" y1="{_fmt(oy)}" x2="{_fmt(ex)}" y2="{_fmt(ey)}" '
            f'stroke="{col}" stroke-width="1.8" opacity="0.9"/>'
        )
        points_lines.append(
            f'    <circle cx="{_fmt(ex)}" cy="{_fmt(ey)}" r="4.6" '
            f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="1.5"/>'
        )
        # Spread label outside arc
        lx = ox + (rad_q + 24.0) * (float(term.q) / norm)
        ly = oy - (rad_q + 22.0) * (float(term.p) / norm)
        sp_str = f"s={term.spread_from_basal}"
        anchor = "start" if term.q > 0 else "middle"
        if term.p == 0:
            ly = oy + 16.0
            lx = ex - 6.0
            anchor = "end"
        elif term.q == 0:
            ly = ey - 10.0
            lx = ex + 4.0
            anchor = "start"
        labels_lines.append(
            f'    <text x="{_fmt(lx)}" y="{_fmt(ly + 3)}" text-anchor="{anchor}" '
            f'class="tick-label">{lbl} ({sp_str})</text>'
        )

    # Generation legend inside left panel top
    leg_items = (
        (lx0 + 24.0, "var(--geom-accent)", "gold-label", "N₀ (poles)"),
        (lx0 + 124.0, "var(--geom-assert)", "green-label", "N₁ (1)"),
        (lx0 + 206.0, "var(--geom-coincide)", "cyan-label", "N₂ (1/2, 2)"),
        (lx0 + 314.0, "var(--geom-rose)", "rose-label", "N₃ (thirds)"),
    )
    for lx, col, cls, text in leg_items:
        points_lines.append(
            f'    <circle cx="{_fmt(lx)}" cy="{_fmt(ly0 + 22)}" r="4.2" '
            f'fill="{col}" stroke="var(--geom-point-stroke)" stroke-width="1.3"/>'
        )
        labels_lines.append(
            f'    <text x="{_fmt(lx + 9)}" y="{_fmt(ly0 + 26)}" class="{cls}">{text}</text>'
        )

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 412" '
            'width="880" height="412" class="geometor-svg euclid-graphic kayser-diagram" '
            'data-graphic-id="kayser-ektypik-complication">',
            _kayser_css_block(),
            "  <defs/>",
            '  <g data-layer="graphics" id="graphics">',
            *graphics_lines,
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            *highlights_lines,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels_lines,
            "  </g>",
            "</svg>\n",
        ]
    )


def generate_all_figures(repo_root: Path | None = None) -> list[Path]:
    """Generate and write all four calibrated ``.euclid-graphic`` catalog SVGs.

    Does not touch ``docsrc/_static/medallion.svg``.

    Args:
        repo_root: Repository root directory (defaults to the parent of ``src/``).

    Returns:
        List of written SVG file paths.
    """
    root = repo_root or Path(__file__).resolve().parents[3]
    catalog_dir = root / "docsrc" / "catalog"
    outputs: list[tuple[Path, str]] = [
        (
            catalog_dir / "01_lambdoma_lattice" / "kayser_lambdoma_diamond.svg",
            render_lambdoma_diamond_svg(order=8),
        ),
        (
            catalog_dir / "02_dur_moll_duality" / "kayser_dur_moll_duality.svg",
            render_dur_moll_duality_svg(),
        ),
        (
            catalog_dir / "03_teilungskanon" / "kayser_teilungskanon.svg",
            render_teilungskanon_svg(max_n=6),
        ),
        (
            catalog_dir / "04_goldschmidt_ektypik" / "kayser_ektypik_complication.svg",
            render_ektypik_complication_svg(generation=3),
        ),
    ]
    written: list[Path] = []
    for path, svg_text in outputs:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg_text, encoding="utf-8")
        written.append(path)
    return written
