"""Executable exact symbolic demonstration for ``geometor.kayser``."""

from __future__ import annotations

from geometor.kayser import (
    JUST_MAJOR_TRIAD,
    __version__,
    build_teilungskanon_model,
    export_midi_bytes,
    export_scala_scl,
    export_wav_bytes,
    fibonacci_lambdoma_chain,
    get_paestum_temples,
    lambdoma_ratio_count,
    prove_dur_moll_duality,
    tonwertstrahlen,
    verify_complication_series,
    verify_paestum_ratios,
    verify_pentagonal_third_identity,
)


def main() -> int:
    """Run exact symbolic verification highlights across ``geometor.kayser``.

    Returns:
        Exit status code (``0`` on success).
    """
    print(f"geometor.kayser v{__version__} — Harmonik and The Lambdoma (GND 118721372)")

    rays = tonwertstrahlen(8)
    print(
        f"  [Lambdoma 8x8] 64 nodes -> {len(rays)} Tonwertstrahlen rays "
        f"(Euler formula={lambdoma_ratio_count(8)})"
    )

    duality = prove_dur_moll_duality()
    print(
        f"  [Dur/Moll] Major {duality.major_ratios} <-> Minor {duality.minor_ratios} "
        f"(proved={duality.proved})"
    )

    canon = build_teilungskanon_model(max_n=6)
    divs = [str(canon.base_points[k].x) for k in range(2, 7)]
    print(
        f"  [Teilungskanon] circles={canon.circle_count}, divisions={divs}, "
        f"proved={canon.proved}"
    )

    ektypik = verify_complication_series(3)
    vals = [str(t.value) for t in ektypik.terms]
    print(f"  [Goldschmidt N3] {vals} (unimodular={ektypik.unimodular_neighbors})")

    chain = fibonacci_lambdoma_chain(6)
    ratios = [str(pt.ratio) for pt in chain]
    pent_sum, pent_ok = verify_pentagonal_third_identity()
    print(
        f"  [Plantarum] Fibonacci chain={ratios}, "
        f"spread(pi/5)+spread(2pi/5)={pent_sum} (ok={pent_ok})"
    )

    temples = get_paestum_temples()
    summary = ", ".join(f"{t.name}={t.column_ratio}" for t in temples)
    print(f"  [Paestum] {summary} (verified={verify_paestum_ratios()})")

    scl = export_scala_scl(JUST_MAJOR_TRIAD, name="dur_triad")
    midi = export_midi_bytes(JUST_MAJOR_TRIAD, chord=True)
    wav = export_wav_bytes(JUST_MAJOR_TRIAD, duration_ms=100, sample_rate=8000, chord=True)
    print(
        f"  [Audio] Scala={len(scl.splitlines())} lines, "
        f"MIDI={len(midi)} bytes, WAV={len(wav)} bytes"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
