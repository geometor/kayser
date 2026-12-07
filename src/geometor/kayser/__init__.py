"""Public package interface for ``geometor.kayser``.

Exports exact symbolic engines for the Pythagorean Lambdoma (:mod:`~geometor.kayser.lambdoma`),
projective *Dur*/*Moll* reciprocal duality (:mod:`~geometor.kayser.duality`), straightedge-only
*Teilungskanon* (:mod:`~geometor.kayser.teilungskanon`), Goldschmidt's Law of Complication
(:mod:`~geometor.kayser.ektypik`), *Harmonia Plantarum* (:mod:`~geometor.kayser.plantarum`),
Paestum Doric temple proportions (:mod:`~geometor.kayser.paestum`), just-intonation audio
exporters (:mod:`~geometor.kayser.audio`), and ``.euclid-graphic`` SVG figure renderers
(:mod:`~geometor.kayser.figures`).
"""

from __future__ import annotations

from .app import main, run
from .audio import (
    JUST_MAJOR_TRIAD,
    JUST_MINOR_TRIAD,
    PTOLEMAIC_DIATONIC_SCALE,
    export_midi_bytes,
    export_scala_scl,
    export_wav_bytes,
    lambdoma_scale_ratios,
    midi_note_and_pitch_bend,
)
from .catalog import CatalogEntrySpec, assert_no_floats, load_catalog_manifest
from .duality import (
    DurMollDualityProof,
    HarmonicMeansResult,
    MonochordTransversalResult,
    clear_reciprocal_ratios,
    compute_harmonic_means,
    diamond_mirror_involution,
    monochord_harmonic_conjugate,
    prove_dur_moll_duality,
    reciprocal_involution,
    verify_transversal_invariance,
)
from .ektypik import (
    ComplicationTerm,
    EktypikVerification,
    complication_series,
    crystal_face_spread,
    mediant_pair,
    verify_complication_series,
)
from .figures import (
    generate_all_figures,
    render_dur_moll_duality_svg,
    render_ektypik_complication_svg,
    render_lambdoma_diamond_svg,
    render_teilungskanon_svg,
)
from .lambdoma import (
    LambdomaNode,
    classify_prime_limit,
    lambdoma_diamond_coords,
    lambdoma_lattice,
    lambdoma_node,
    lambdoma_ratio_count,
    octave_reduce,
    prime_factorization_exponents,
    prime_limit,
    tonwertstrahlen,
    verify_ray_collinearity,
)
from .paestum import (
    HarmonicProportion,
    PaestumTempleSpec,
    get_paestum_temples,
    temple_harmonic_intervals,
    verify_paestum_ratios,
)
from .plantarum import (
    PHI,
    PHI_INV_SQ,
    PHI_SQ,
    FibonacciLambdomaPoint,
    FloralSymmetryRecord,
    fibonacci_lambdoma_chain,
    fibonacci_lambdoma_point,
    floral_symmetry_catalog,
    verify_cassini_identity,
    verify_pentagonal_third_identity,
)
from .teilungskanon import (
    TeilungskanonResult,
    build_teilungskanon_model,
    verify_teilungskanon_invariants,
)

__version__ = "0.1.0"

__all__ = [
    "JUST_MAJOR_TRIAD",
    "JUST_MINOR_TRIAD",
    "PHI",
    "PHI_INV_SQ",
    "PHI_SQ",
    "PTOLEMAIC_DIATONIC_SCALE",
    "CatalogEntrySpec",
    "ComplicationTerm",
    "DurMollDualityProof",
    "EktypikVerification",
    "FibonacciLambdomaPoint",
    "FloralSymmetryRecord",
    "HarmonicMeansResult",
    "HarmonicProportion",
    "LambdomaNode",
    "MonochordTransversalResult",
    "PaestumTempleSpec",
    "TeilungskanonResult",
    "__version__",
    "assert_no_floats",
    "build_teilungskanon_model",
    "classify_prime_limit",
    "clear_reciprocal_ratios",
    "complication_series",
    "compute_harmonic_means",
    "crystal_face_spread",
    "diamond_mirror_involution",
    "export_midi_bytes",
    "export_scala_scl",
    "export_wav_bytes",
    "fibonacci_lambdoma_chain",
    "fibonacci_lambdoma_point",
    "floral_symmetry_catalog",
    "generate_all_figures",
    "get_paestum_temples",
    "lambdoma_diamond_coords",
    "lambdoma_lattice",
    "lambdoma_node",
    "lambdoma_ratio_count",
    "lambdoma_scale_ratios",
    "load_catalog_manifest",
    "main",
    "mediant_pair",
    "midi_note_and_pitch_bend",
    "monochord_harmonic_conjugate",
    "octave_reduce",
    "prime_factorization_exponents",
    "prime_limit",
    "prove_dur_moll_duality",
    "reciprocal_involution",
    "render_dur_moll_duality_svg",
    "render_ektypik_complication_svg",
    "render_lambdoma_diamond_svg",
    "render_teilungskanon_svg",
    "run",
    "temple_harmonic_intervals",
    "tonwertstrahlen",
    "verify_cassini_identity",
    "verify_complication_series",
    "verify_paestum_ratios",
    "verify_pentagonal_third_identity",
    "verify_ray_collinearity",
    "verify_teilungskanon_invariants",
    "verify_transversal_invariance",
]
