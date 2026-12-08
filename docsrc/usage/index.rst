:navigation: footer
:order: 10
:nav_title: Usage

=====
Usage
=====

Run the ``kayser`` CLI, regenerate calibrated ``.euclid-graphic`` SVGs, export exact Scala
``.scl`` tuning tables, or verify all exact symbolic theorems locally on Python 3.13:

.. code-block:: bash

   # Verify all exact symbolic invariants across all modules
   kayser --verify

   # Regenerate all four calibrated catalog SVG figures
   kayser --figures

   # Print the exact 8x8 Lambdoma Scala (.scl) scale
   kayser --scala 8

   # Run offline verification gates
   uv run --no-sync pytest
   ruff check --no-cache src tests demos
   publish build --clean
   publish audit-book

Python Quickstart
-----------------

.. code-block:: python

   from geometor.kayser import (
       JUST_MAJOR_TRIAD,
       build_teilungskanon_model,
       export_scala_scl,
       prove_dur_moll_duality,
       tonwertstrahlen,
       verify_complication_series,
       verify_paestum_ratios,
       verify_pentagonal_third_identity,
   )

   assert len(tonwertstrahlen(8)) == 43
   assert prove_dur_moll_duality().proved
   canon = build_teilungskanon_model(max_n=6)
   assert canon.circle_count == 0 and canon.proved
   assert verify_complication_series(3).unimodular_neighbors
   assert verify_pentagonal_third_identity()[1]
   assert verify_paestum_ratios()
   print(export_scala_scl(JUST_MAJOR_TRIAD, name="dur_triad"))
