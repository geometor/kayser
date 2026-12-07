r"""Exact rational Doric architectural proportions for the three temples at Paestum.

Formalizes the classical architectural harmonic ratios analyzed in Hans Kayser's
*Paestum: Die Nomoi der drei altgriechischen Tempel zu Paestum* (1958) strictly as
original exact rational invariants over :math:`\mathbb{Q}^+`:

1. **Temple of Hera I ("Basilica", ca. 550 BCE)** — Enneastyle peristyle
   :math:`9 \times 18` columns (:math:`9 : 18 = 1 : 2`, exact octave *Diapason*),
   intercolumniation bays :math:`8 : 17`, archaic Doric elevation ratios.
2. **Temple of Athena ("Temple of Ceres", ca. 500 BCE)** — Hexastyle peristyle
   :math:`6 \times 13` columns (:math:`6 : 13`, octave-reduced flank ratio
   :math:`13 / 12`), intercolumniation bays :math:`5 : 12`, classical stylobate
   harmonic model :math:`4 : 9` (:math:`9 / 4 \to 9 / 8`, Pythagorean whole tone).
3. **Temple of Hera II ("Temple of Poseidon", ca. 460 BCE)** — Hexastyle peristyle
   :math:`6 \times 14` columns (:math:`6 : 14 = 3 : 7`, octave-reduced flank ratio
   :math:`7 / 6`, exact septimal minor third), intercolumniation bays :math:`5 : 13`,
   stylobate harmonic model :math:`2 : 5` (:math:`5 / 2 \to 5 / 4`, Ptolemaic major third).
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from .catalog import assert_no_floats
from .lambdoma import classify_prime_limit, octave_reduce, prime_limit

__all__ = [
    "HarmonicProportion",
    "PaestumTempleSpec",
    "get_paestum_temples",
    "temple_harmonic_intervals",
    "verify_paestum_ratios",
]


@dataclass(frozen=True, slots=True)
class HarmonicProportion:
    """Single exact rational architectural proportion mapped to a Lambdoma interval."""

    element: str
    raw_ratio: sp.Rational
    reciprocal_ratio: sp.Rational
    octave_reduced: sp.Rational
    prime_limit: int
    limit_class: str
    interval_name: str


@dataclass(frozen=True, slots=True)
class PaestumTempleSpec:
    """Exact symbolic proportional specification for one Doric temple at Paestum."""

    id: str
    name: str
    traditional_name: str
    date_label: str
    front_columns: int
    flank_columns: int
    column_ratio: sp.Rational
    flank_to_front_ratio: sp.Rational
    bay_ratio: sp.Rational
    proportions: tuple[HarmonicProportion, ...]


def _make_proportion(element: str, num: int, den: int, interval_name: str) -> HarmonicProportion:
    """Build a verified :class:`HarmonicProportion` from positive integer counts."""
    assert_no_floats(num)
    assert_no_floats(den)
    raw = sp.Rational(num, den)
    rec = sp.Rational(den, num)
    oct_red, _ = octave_reduce(raw)
    p_lim = prime_limit(raw)
    return HarmonicProportion(
        element=element,
        raw_ratio=raw,
        reciprocal_ratio=rec,
        octave_reduced=oct_red,
        prime_limit=p_lim,
        limit_class=classify_prime_limit(p_lim),
        interval_name=interval_name,
    )


def get_paestum_temples() -> list[PaestumTempleSpec]:
    """Return the exact rational specifications of the three Doric temples at Paestum.

    Returns:
        Ordered list ``[Hera I (Basilica), Athena (Ceres), Hera II (Poseidon)]``.
    """
    hera_i = PaestumTempleSpec(
        id="hera-i",
        name="Temple of Hera I",
        traditional_name="Basilica",
        date_label="ca. 550 BCE",
        front_columns=9,
        flank_columns=18,
        column_ratio=sp.Rational(9, 18),
        flank_to_front_ratio=sp.Rational(18, 9),
        bay_ratio=sp.Rational(8, 17),
        proportions=(
            _make_proportion("peristyle_columns", 18, 9, "Octave (Diapason, 2/1)"),
            _make_proportion("stylobate_harmonic_model", 9, 4, "Major Ninth (9/4 -> 9/8)"),
            _make_proportion("column_slenderness", 9, 2, "Octave + Major Ninth (9/2 -> 9/8)"),
            _make_proportion("entablature_to_column", 5, 2, "Major Tenth (5/2 -> 5/4)"),
            _make_proportion("triglyph_to_metope", 3, 2, "Perfect Fifth (Diapente, 3/2)"),
            _make_proportion(
                "intercolumniation_to_diameter",
                4,
                3,
                "Perfect Fourth (Diatessaron, 4/3)",
            ),
        ),
    )

    athena = PaestumTempleSpec(
        id="athena",
        name="Temple of Athena",
        traditional_name="Temple of Ceres",
        date_label="ca. 500 BCE",
        front_columns=6,
        flank_columns=13,
        column_ratio=sp.Rational(6, 13),
        flank_to_front_ratio=sp.Rational(13, 6),
        bay_ratio=sp.Rational(5, 12),
        proportions=(
            _make_proportion("peristyle_columns", 13, 6, "Tridecimal Compound (13/6 -> 13/12)"),
            _make_proportion("intercolumniation_bays", 12, 5, "Octave + Minor Third (12/5 -> 6/5)"),
            _make_proportion(
                "stylobate_harmonic_model",
                9,
                4,
                "Pythagorean Double Fourth (9/4 -> 9/8)",
            ),
            _make_proportion("column_slenderness", 9, 2, "Double Octave + Whole Tone (9/2 -> 9/8)"),
            _make_proportion("cella_to_peristyle_width", 5, 3, "Just Major Sixth (5/3)"),
            _make_proportion("entablature_to_column", 3, 1, "Twelfth (Octave + Fifth, 3/1 -> 3/2)"),
        ),
    )

    hera_ii = PaestumTempleSpec(
        id="hera-ii",
        name="Temple of Hera II",
        traditional_name="Temple of Poseidon",
        date_label="ca. 460 BCE",
        front_columns=6,
        flank_columns=14,
        column_ratio=sp.Rational(6, 14),
        flank_to_front_ratio=sp.Rational(14, 6),
        bay_ratio=sp.Rational(5, 13),
        proportions=(
            _make_proportion(
                "peristyle_columns",
                14,
                6,
                "Octave + Septimal Minor Third (7/3 -> 7/6)",
            ),
            _make_proportion("stylobate_harmonic_model", 5, 2, "Major Tenth (5/2 -> 5/4)"),
            _make_proportion(
                "column_slenderness",
                9,
                2,
                "Compound Pythagorean Whole Tone (9/2 -> 9/8)",
            ),
            _make_proportion("entablature_to_column", 5, 2, "Major Tenth (5/2 -> 5/4)"),
            _make_proportion("triglyph_to_metope", 3, 2, "Perfect Fifth (3/2)"),
            _make_proportion("architrave_to_frieze", 1, 1, "Unison (1/1)"),
        ),
    )

    return [hera_i, athena, hera_ii]


def temple_harmonic_intervals(temple: PaestumTempleSpec) -> list[sp.Rational]:
    """Extract the sorted unique octave-reduced harmonic intervals of a Paestum temple.

    Args:
        temple: A :class:`PaestumTempleSpec` record.

    Returns:
        Sorted list of unique exact :class:`sympy.Rational` ratios in :math:`[1, 2)`.
    """
    return sorted({prop.octave_reduced for prop in temple.proportions})


def verify_paestum_ratios() -> bool:
    """Verify exact reduced column, bay, and harmonic proportion invariants for all three temples.

    Checks:
    - Hera I: ``9:18 == 1/2``, bays ``8/17``
    - Athena: ``6:13 == 6/13``, bays ``5/12`` (octave-reduced ``6/5`` minor third!)
    - Hera II: ``6:14 == 3/7``, bays ``5/13`` (flank/front ``7/3 -> 7/6`` septimal third!)

    Returns:
        ``True`` iff every symbolic identity verifies without floating-point atoms.
    """
    temples = {t.id: t for t in get_paestum_temples()}
    if set(temples.keys()) != {"hera-i", "athena", "hera-ii"}:
        return False

    h1, ath, h2 = temples["hera-i"], temples["athena"], temples["hera-ii"]
    checks = [
        h1.column_ratio == sp.Rational(1, 2),
        h1.flank_to_front_ratio == sp.Rational(2, 1),
        h1.bay_ratio == sp.Rational(8, 17),
        ath.column_ratio == sp.Rational(6, 13),
        ath.flank_to_front_ratio == sp.Rational(13, 6),
        ath.bay_ratio == sp.Rational(5, 12),
        octave_reduce(sp.Rational(12, 5))[0] == sp.Rational(6, 5),
        h2.column_ratio == sp.Rational(3, 7),
        h2.flank_to_front_ratio == sp.Rational(7, 3),
        h2.bay_ratio == sp.Rational(5, 13),
        octave_reduce(h2.flank_to_front_ratio)[0] == sp.Rational(7, 6),
    ]
    for temple in temples.values():
        assert_no_floats(temple.column_ratio)
        assert_no_floats(temple.bay_ratio)
        for prop in temple.proportions:
            assert_no_floats(prop.raw_ratio)
            assert_no_floats(prop.octave_reduced)
            if prop.raw_ratio * prop.reciprocal_ratio != sp.Rational(1, 1):
                return False
    return all(checks)
