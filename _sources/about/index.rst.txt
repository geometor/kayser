:navigation: header
:order: 20
:nav_title: About

=====
About
=====

.. rubric:: Exact Symbolic Harmonics, Copyright Discipline & Cross-Corpus Concordance

About This Edition
------------------

``geometor/kayser`` is an eight-entry mathematical catalog and exact symbolic harmonics lab
honoring **Hans Kayser (1891–1964, DNB GND 118721372)**—distinct from the Egyptologist
Hans Kayser (1911–1989), literary theorist Wolfgang Kayser (1906–1960), and physicist
Heinrich Kayser (1853–1940).

Because Hans Kayser's books (1926–1974) remain under Swiss/EU copyright through
**December 31, 2034**, under US URAA restoration through **2028–2054**, and Robert
Lilienfeld's English *Akróasis* (1970) through **2065**, this repository enforces strict
intellectual-property hygiene:

- **Zero verbatim copyrighted prose** and **zero scanned plates** from any Kayser or
  Lilienfeld publication.
- **100% original mathematical exposition and exact symbolic proofs** in ``SymPy`` and
  ``geometor.model`` (zero ``float`` / ``sp.Float`` approximations in any mathematical model).
- **Verified public-domain 19th-century witnesses**: :ref:`person-thimus`'s
  *Die harmonikale Symbolik des Alterthums* (Vol. I 1868 ``bsb10527783``; Vol. II 1876
  ``bsb11761512``) and :ref:`person-goldschmidt`'s *Über Harmonie und Complication* (1901).
- **Authoritative archival pointers**: `DNB GND 118721372 <https://d-nb.info/gnd/118721372>`_,
  Swiss Literary Archives (``SLA-Kayser``, Bern), the mdw Vienna Harmonik archive, and
  Harmonik Zentrum Deutschland.

The GEOMETOR Mission
--------------------

The GEOMETOR project, directed by **phi ARCHITECT**, recovers foundational geometric,
harmonic, and philosophical knowledge in machine-verified symbolic algebra:

- **Exact Symbolic Grounding**: Every ratio, projective cross-ratio, straightedge
  intersection, crystal spread, and Fibonacci-Lucas invariant is verified identically in
  :math:`\mathbb{Q}` or :math:`\mathbb{Q}(\phi)`.
- **Straightedge Purity**: Villard de Honnecourt's *Teilungskanon* is constructed strictly
  via line-line incidence in ``geometor.model.Model(..., auto_intersect=False)`` with zero
  circles and rendered canonically through ``geometor.explorer.render``.
- **Acoustic & Interactive Expression**: Exact rational tuning tables export seamlessly to
  Scala ``.scl``, multi-channel MIDI SMF0, 16-bit PCM WAV, and the browser-native Web Audio
  Lambdoma Studio.

Repository Architecture
-----------------------

- **Python Package**: ``src/geometor/kayser/`` (Python 3.13, ``lambdoma``, ``duality``,
  ``teilungskanon``, ``ektypik``, ``plantarum``, ``paestum``, ``audio``, ``figures``,
  ``catalog``, ``app``)
- **Mathematical Catalog**: ``docsrc/catalog/`` (8 standalone ``:layout: book`` entries)
- **Structured Registries**: ``resources/catalog_manifest.json``, ``concordance.json``,
  ``persons.json``, ``citations.json``, and ``glossary.json``
- **Verification Gates**: ``pytest``, ``ruff``, ``publish build --clean``, and
  ``publish audit-book``
