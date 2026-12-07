"""Comprehensive exact symbolic, straightedge, audio, and SVG test suite for ``geometor.kayser``."""

from __future__ import annotations

import io
import json
import struct
import wave
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import sympy as sp

from geometor.kayser import (
    JUST_MAJOR_TRIAD,
    JUST_MINOR_TRIAD,
    PHI_INV_SQ,
    PTOLEMAIC_DIATONIC_SCALE,
    __version__,
    assert_no_floats,
    build_teilungskanon_model,
    classify_prime_limit,
    clear_reciprocal_ratios,
    complication_series,
    compute_harmonic_means,
    crystal_face_spread,
    diamond_mirror_involution,
    export_midi_bytes,
    export_scala_scl,
    export_wav_bytes,
    fibonacci_lambdoma_chain,
    fibonacci_lambdoma_point,
    floral_symmetry_catalog,
    generate_all_figures,
    get_paestum_temples,
    lambdoma_diamond_coords,
    lambdoma_lattice,
    lambdoma_node,
    lambdoma_ratio_count,
    lambdoma_scale_ratios,
    load_catalog_manifest,
    mediant_pair,
    midi_note_and_pitch_bend,
    monochord_harmonic_conjugate,
    octave_reduce,
    prime_factorization_exponents,
    prime_limit,
    prove_dur_moll_duality,
    reciprocal_involution,
    render_dur_moll_duality_svg,
    render_ektypik_complication_svg,
    render_lambdoma_diamond_svg,
    render_teilungskanon_svg,
    run,
    temple_harmonic_intervals,
    tonwertstrahlen,
    verify_cassini_identity,
    verify_complication_series,
    verify_paestum_ratios,
    verify_pentagonal_third_identity,
    verify_ray_collinearity,
    verify_teilungskanon_invariants,
    verify_transversal_invariance,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_package_version_and_cli() -> None:
    """Verify package metadata and offline CLI execution."""
    assert __version__ == "0.1.0"
    assert run(["--verify"]) == 0
    assert run(["--scala", "4"]) == 0


def test_zero_float_guard_rejects_floats_everywhere() -> None:
    """Verify ``assert_no_floats`` rejects Python floats and SymPy Float atoms."""
    assert_no_floats(sp.Rational(5, 4))
    assert_no_floats(sp.Integer(7))
    with pytest.raises(TypeError):
        assert_no_floats(1.25)
    with pytest.raises(TypeError):
        assert_no_floats(sp.Float("1.25"))
    with pytest.raises(TypeError):
        octave_reduce(1.5)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        reciprocal_involution(0.8)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        crystal_face_spread((1.0, 2), (1, 1))  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        export_scala_scl([1.25])  # type: ignore[list-item]
    with pytest.raises(TypeError):
        export_wav_bytes(JUST_MAJOR_TRIAD, base_hz=256.0)  # type: ignore[arg-type]


def test_lambdoma_lattice_rays_and_prime_limits() -> None:
    """Verify 8x8 Lambdoma nodes, 43 Tonwertstrahlen rays, diamond coords, and prime limits."""
    grid = lambdoma_lattice(8)
    assert len(grid) == 8
    assert all(len(row) == 8 for row in grid)

    # Check exact diamond embedding (p - q, p + q) and octave reduction
    n54 = lambdoma_node(5, 4)
    assert n54.ratio == sp.Rational(5, 4)
    assert n54.diamond_coords == (sp.Integer(1), sp.Integer(9))
    assert n54.octave_reduced == sp.Rational(5, 4)
    assert n54.octave_shift == 0
    assert n54.prime_limit == 5
    assert n54.limit_class == "5-limit Ptolemaic/just"
    assert prime_factorization_exponents(sp.Rational(5, 4)) == {2: -2, 5: 1}

    n45 = lambdoma_node(4, 5)
    assert n45.diamond_coords == (sp.Integer(-1), sp.Integer(9))
    assert n45.octave_reduced == sp.Rational(8, 5)
    assert n45.octave_shift == -1

    n74 = lambdoma_node(7, 4)
    assert n74.prime_limit == 7
    assert classify_prime_limit(prime_limit(sp.Rational(7, 4))) == "7-limit septimal"
    assert classify_prime_limit(prime_limit(sp.Rational(3, 2))) == "3-limit Pythagorean"
    assert classify_prime_limit(prime_limit(sp.Rational(1, 1))) == "unison/octave"
    assert lambdoma_diamond_coords(1, 1) == (sp.Integer(0), sp.Integer(2))

    # Projective Tonwertstrahlen partition and Euler-totient cardinality law
    rays = tonwertstrahlen(8)
    assert len(rays) == 43
    assert lambdoma_ratio_count(8) == 43
    for order in range(1, 9):
        assert len(tonwertstrahlen(order)) == lambdoma_ratio_count(order)
    assert len(rays[sp.Rational(1, 1)]) == 8
    assert all(verify_ray_collinearity(nodes) for nodes in rays.values())


def test_dur_moll_duality_and_harmonic_conjugates() -> None:
    """Verify Dur/Moll projective involution, Nicomachus means, and Staudt cross-ratio -1."""
    proof = prove_dur_moll_duality()
    assert proof.proved
    assert proof.major_integers == (sp.Integer(4), sp.Integer(5), sp.Integer(6))
    assert proof.major_ratios == (sp.Rational(1, 1), sp.Rational(5, 4), sp.Rational(3, 2))
    assert proof.minor_integers_descending == (sp.Integer(15), sp.Integer(12), sp.Integer(10))
    assert proof.minor_ratios == (sp.Rational(1, 1), sp.Rational(6, 5), sp.Rational(3, 2))
    assert proof.involution_is_self_inverse
    assert clear_reciprocal_ratios((4, 5, 6)) == (sp.Integer(15), sp.Integer(12), sp.Integer(10))
    assert diamond_mirror_involution(3, 11) == (sp.Integer(-3), sp.Integer(11))

    # Octave (1, 2) and Nicomachus proportion (6, 12)
    oct_means = compute_harmonic_means(1, 2)
    assert oct_means.arithmetic_mean == sp.Rational(3, 2)
    assert oct_means.harmonic_mean == sp.Rational(4, 3)
    assert oct_means.product_identity_holds
    assert oct_means.cross_ratio_value == sp.Integer(-1)
    assert oct_means.is_harmonic_range

    nic_means = compute_harmonic_means(6, 12)
    assert nic_means.arithmetic_mean == sp.Integer(9)
    assert nic_means.harmonic_mean == sp.Integer(8)
    assert nic_means.product_identity_holds
    assert nic_means.is_harmonic_range

    # Harmonic conjugate solver & transversal invariance
    assert monochord_harmonic_conjugate(1, 2, sp.Rational(4, 3)) == sp.Integer(0)
    trans = verify_transversal_invariance(transversal_sum=12)
    assert trans.is_harmonic
    assert trans.cross_ratio_value == sp.Integer(-1)
    for pt in trans.intersection_points:
        assert_no_floats(pt.x)
        assert_no_floats(pt.y)


def test_teilungskanon_strict_straightedge_zero_circles() -> None:
    """Verify Villard de Honnecourt Teilungskanon uses ZERO circles and exact 1/k reciprocals."""
    result = build_teilungskanon_model(max_n=7)
    assert result.proved
    assert result.circle_count == 0
    assert len(result.model.circles) == 0
    assert verify_teilungskanon_invariants(max_n=6)

    for k in range(1, 8):
        pt = result.base_points[k]
        assert_no_floats(pt.x)
        assert_no_floats(pt.y)
        assert pt.x == sp.Rational(1, k)
        assert pt.y == sp.Integer(0)

    for k in range(2, 7):
        assert result.harmonic_cross_ratios[k] == sp.Integer(-1)

    for pt in result.model.points:
        assert_no_floats(pt.x)
        assert_no_floats(pt.y)


def test_ektypik_goldschmidt_complication_and_spreads() -> None:
    """Verify Goldschmidt Law of Complication N_0..N_3, unimodularity, and exact crystal spreads."""
    assert mediant_pair((1, 2), (1, 1)) == (2, 3)

    n0 = [t.value for t in complication_series(0)]
    n1 = [t.value for t in complication_series(1)]
    n2 = [t.value for t in complication_series(2)]
    n3 = [t.value for t in complication_series(3)]

    assert n0 == [sp.Integer(0), sp.oo]
    assert n1 == [sp.Integer(0), sp.Integer(1), sp.oo]
    assert n2 == [sp.Integer(0), sp.Rational(1, 2), sp.Integer(1), sp.Integer(2), sp.oo]
    assert n3 == [
        sp.Integer(0),
        sp.Rational(1, 3),
        sp.Rational(1, 2),
        sp.Rational(2, 3),
        sp.Integer(1),
        sp.Rational(3, 2),
        sp.Integer(2),
        sp.Integer(3),
        sp.oo,
    ]

    for gen in range(0, 5):
        ver = verify_complication_series(gen)
        assert ver.cardinality == 2**gen + 1
        assert ver.unimodular_neighbors
        assert ver.reciprocal_symmetric
        for sp_val in ver.adjacent_spreads:
            assert_no_floats(sp_val)
            assert sp.Integer(0) < sp_val <= sp.Integer(1)

    assert crystal_face_spread((0, 1), (1, 1)) == sp.Rational(1, 2)
    assert crystal_face_spread((0, 1), (1, 0)) == sp.Integer(1)
    assert crystal_face_spread((2, 3), (3, 2)) == sp.Rational(25, 169)


def test_plantarum_fibonacci_lambdoma_and_floral_spreads() -> None:
    """Verify Fibonacci-Lucas diamond identity, Cassini identity, and pentagonal 5/4 sum law."""
    chain = fibonacci_lambdoma_chain(8)
    assert [pt.ratio for pt in chain[:6]] == [
        sp.Rational(1, 2),
        sp.Rational(1, 3),
        sp.Rational(2, 5),
        sp.Rational(3, 8),
        sp.Rational(5, 13),
        sp.Rational(8, 21),
    ]

    for pt in chain:
        assert_no_floats(pt.ratio)
        assert_no_floats(pt.divergence_error)
        expected_diamond = (
            -sp.Integer(sp.fibonacci(pt.n + 1)),
            sp.Integer(sp.lucas(pt.n + 1)),
        )
        assert pt.diamond_coords == expected_diamond
        lhs, ok = verify_cassini_identity(pt.n)
        assert ok
        assert lhs == sp.Integer((-1) ** pt.n)
        assert sp.simplify(pt.ratio - PHI_INV_SQ - pt.divergence_error) == 0

    pt5 = fibonacci_lambdoma_point(5)
    assert pt5.p == sp.Integer(5)
    assert pt5.q == sp.Integer(13)
    assert pt5.lucas_depth == sp.Integer(18)

    floral = floral_symmetry_catalog()
    assert [f.fold for f in floral] == [3, 5, 6]
    assert floral[0].central_spread == sp.Rational(3, 4)
    assert floral[2].half_angle_spread == sp.Rational(1, 4)

    pent_sum, pent_ok = verify_pentagonal_third_identity()
    assert pent_ok
    assert pent_sum == sp.Rational(5, 4)


def test_paestum_doric_temple_ratios() -> None:
    """Verify exact Paestum temple column ratios (1:2, 6:13, 3:7) and harmonic intervals."""
    assert verify_paestum_ratios()
    temples = get_paestum_temples()
    assert len(temples) == 3
    assert [t.column_ratio for t in temples] == [
        sp.Rational(1, 2),
        sp.Rational(6, 13),
        sp.Rational(3, 7),
    ]
    assert [t.bay_ratio for t in temples] == [
        sp.Rational(8, 17),
        sp.Rational(5, 12),
        sp.Rational(5, 13),
    ]
    for temple in temples:
        intervals = temple_harmonic_intervals(temple)
        assert len(intervals) >= 3
        for ratio in intervals:
            assert_no_floats(ratio)
            assert sp.Rational(1, 1) <= ratio < sp.Rational(2, 1)


def test_audio_scala_midi_and_wav_exports() -> None:
    """Verify Scala .scl, multi-channel MIDI SMF0, and 16-bit PCM WAV serialization."""
    # Scala .scl export
    scl = export_scala_scl(PTOLEMAIC_DIATONIC_SCALE, name="ptolemaic")
    lines = [ln.strip() for ln in scl.splitlines() if ln.strip() and not ln.startswith("!")]
    assert lines[1] == "7"
    assert lines[2:] == ["9/8", "5/4", "4/3", "3/2", "5/3", "15/8", "2/1"]

    scale_8 = lambdoma_scale_ratios(8)
    assert scale_8[-1] == sp.Rational(2, 1)
    assert all(sp.Rational(1, 1) < r <= sp.Rational(2, 1) for r in scale_8)

    # MIDI 14-bit pitch-bend accuracy & SMF0 header/track validity
    assert midi_note_and_pitch_bend(sp.Rational(1, 1), root_midi=60) == (60, 8192)
    assert midi_note_and_pitch_bend(sp.Rational(2, 1), root_midi=60) == (72, 8192)
    fifth_note, fifth_bend = midi_note_and_pitch_bend(sp.Rational(3, 2), root_midi=60)
    assert fifth_note == 67
    assert fifth_bend > 8192

    midi_chord = export_midi_bytes(JUST_MAJOR_TRIAD, chord=True)
    midi_seq = export_midi_bytes(JUST_MINOR_TRIAD, chord=False)
    for blob in (midi_chord, midi_seq):
        assert blob[:4] == b"MThd"
        header_len, fmt, n_tracks, _ppqn = struct.unpack(">IHHH", blob[4:14])
        assert (header_len, fmt, n_tracks) == (6, 0, 1)
        assert blob[14:18] == b"MTrk"
        assert blob.endswith(b"\x00\xff\x2f\x00")

    # 16-bit mono PCM WAV export (chord and sequential)
    for is_chord in (True, False):
        wav_bytes = export_wav_bytes(
            JUST_MAJOR_TRIAD,
            base_hz=256,
            duration_ms=100,
            sample_rate=8000,
            chord=is_chord,
        )
        assert wav_bytes[:4] == b"RIFF"
        with wave.open(io.BytesIO(wav_bytes), "rb") as wf:
            assert wf.getnchannels() == 1
            assert wf.getsampwidth() == 2
            assert wf.getframerate() == 8000
            expected_frames = 800 if is_chord else 2400
            assert wf.getnframes() == expected_frames
            raw = wf.readframes(wf.getnframes())
            samples = struct.unpack(f"<{wf.getnframes()}h", raw)
            assert max(abs(s) for s in samples) > 1000


def test_svg_figures_and_registries_integrity(tmp_path: Path) -> None:
    """Verify all 4 SVGs are valid 5-layer zero-script XML and registries match 8 entries."""
    # Direct renderers
    svgs = [
        render_lambdoma_diamond_svg(order=8),
        render_dur_moll_duality_svg(),
        render_teilungskanon_svg(max_n=6),
        render_ektypik_complication_svg(generation=3),
    ]
    required_layers = {"graphics", "highlights", "elements", "points", "labels"}
    for svg_text in svgs:
        assert "<script" not in svg_text.lower()
        root = ET.fromstring(svg_text)
        assert root.tag.endswith("svg")
        layers = {
            el.attrib.get("data-layer")
            for el in root.iter()
            if el.attrib.get("data-layer")
        }
        assert required_layers.issubset(layers)

    # Batch writer into isolated temp workspace
    written = generate_all_figures(repo_root=tmp_path)
    assert len(written) == 4
    assert all(p.is_file() and p.stat().st_size > 1000 for p in written)

    # Preserved Portrait Study 44 medallion exists and is valid XML
    medallion = REPO_ROOT / "docsrc" / "_static" / "medallion.svg"
    assert medallion.is_file()
    assert ET.fromstring(medallion.read_text(encoding="utf-8")).tag.endswith("svg")

    # Manifest & registries completeness
    entries = load_catalog_manifest()
    assert len(entries) == 8
    assert all(e.status == "verified" for e in entries)

    persons_data = json.loads(
        (REPO_ROOT / "resources" / "persons.json").read_text(encoding="utf-8")
    )
    assert any(p.get("gnd") == "118721372" for p in persons_data["persons"])
    assert len(persons_data["persons"]) == 12

    concordance = json.loads(
        (REPO_ROOT / "resources" / "concordance.json").read_text(encoding="utf-8")
    )
    assert len(concordance["mappings"]) == 8

    citations = json.loads((REPO_ROOT / "resources" / "citations.json").read_text(encoding="utf-8"))
    assert any(c.get("bsb_id") == "bsb10527783" for c in citations["citations"])
    assert any(c.get("bsb_id") == "bsb11761512" for c in citations["citations"])
