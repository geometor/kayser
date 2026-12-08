:navigation: footer
:order: 60
:nav_title: Modules

=======
Modules
=======

Exact symbolic Python API for ``geometor.kayser`` (Python 3.13, zero floating-point
approximations in all mathematical invariants):

- :mod:`geometor.kayser` — Public package interface re-exporting ``__version__``, all
  harmonic validators, exact model builders, audio exporters, and SVG renderers.
- :mod:`geometor.kayser.lambdoma` — Exact rational lattice
  (:func:`~geometor.kayser.lambdoma.lambdoma_lattice`,
  :func:`~geometor.kayser.lambdoma.lambdoma_node`), projective *Tonwertstrahlen* rays
  (:func:`~geometor.kayser.lambdoma.tonwertstrahlen`,
  :func:`~geometor.kayser.lambdoma.lambdoma_ratio_count`), diamond embedding
  (:func:`~geometor.kayser.lambdoma.lambdoma_diamond_coords`), prime-limit classification,
  and octave reduction (:func:`~geometor.kayser.lambdoma.octave_reduce`).
- :mod:`geometor.kayser.duality` — Projective *Dur*/*Moll* involution
  (:func:`~geometor.kayser.duality.reciprocal_involution`,
  :func:`~geometor.kayser.duality.prove_dur_moll_duality`), Pythagorean means
  (:func:`~geometor.kayser.duality.compute_harmonic_means`), harmonic conjugates
  (:func:`~geometor.kayser.duality.monochord_harmonic_conjugate`), and monochord
  transversal invariance (:func:`~geometor.kayser.duality.verify_transversal_invariance`).
- :mod:`geometor.kayser.teilungskanon` — Pure straightedge-only ``geometor.model.Model``
  construction of Villard de Honnecourt's harmonic square
  (:func:`~geometor.kayser.teilungskanon.build_teilungskanon_model`,
  :func:`~geometor.kayser.teilungskanon.verify_teilungskanon_invariants`).
- :mod:`geometor.kayser.ektypik` — Victor Goldschmidt's Law of Complication
  (:func:`~geometor.kayser.ektypik.complication_series`,
  :func:`~geometor.kayser.ektypik.verify_complication_series`) and exact Rational
  Trigonometry crystal-zone spreads (:func:`~geometor.kayser.ektypik.crystal_face_spread`).
- :mod:`geometor.kayser.plantarum` — Fibonacci Lambdoma coordinates
  (:func:`~geometor.kayser.plantarum.fibonacci_lambdoma_chain`), Cassini's identity
  (:func:`~geometor.kayser.plantarum.verify_cassini_identity`), and 3/5/6-fold floral
  spreads (:func:`~geometor.kayser.plantarum.floral_symmetry_catalog`,
  :func:`~geometor.kayser.plantarum.verify_pentagonal_third_identity`).
- :mod:`geometor.kayser.paestum` — Exact rational Doric column, bay, and elevation
  proportions for the three temples at Paestum
  (:func:`~geometor.kayser.paestum.get_paestum_temples`,
  :func:`~geometor.kayser.paestum.verify_paestum_ratios`).
- :mod:`geometor.kayser.audio` — Exact rational Scala ``.scl`` exporter
  (:func:`~geometor.kayser.audio.export_scala_scl`), multi-channel MIDI SMF0 serializer
  (:func:`~geometor.kayser.audio.export_midi_bytes`), and 16-bit PCM WAV synthesizer
  (:func:`~geometor.kayser.audio.export_wav_bytes`).
- :mod:`geometor.kayser.figures` — Calibrated 5-layer ``.euclid-graphic`` SVG generators
  (:func:`~geometor.kayser.figures.generate_all_figures`,
  :func:`~geometor.kayser.figures.render_teilungskanon_svg`).
- :mod:`geometor.kayser.catalog` — Typed manifest loader
  (:class:`~geometor.kayser.catalog.CatalogEntrySpec`,
  :func:`~geometor.kayser.catalog.load_catalog_manifest`) and float guard
  (:func:`~geometor.kayser.catalog.assert_no_floats`).
- :mod:`geometor.kayser.app` — Command-line parser
  (:func:`~geometor.kayser.app.build_parser`) and entry point
  (:func:`~geometor.kayser.app.main`).
