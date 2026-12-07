GEOMETOR • kayser
=================

**Visit the Online Archive:** https://geometor.github.io/kayser/

**Exact symbolic Pythagorean harmonics, projective Lambdoma lattice, straightedge Teilungskanon, Goldschmidt Ektypik, Harmonia Plantarum, Paestum proportions, and Web Audio tuning studio honoring Hans Kayser (1891–1964, DNB GND 118721372).**

Mission, Disambiguation & Copyright Discipline
----------------------------------------------

``geometor/kayser`` is an eight-entry mathematical catalog and exact symbolic harmonics lab in the `GEOMETOR Digital Library <https://geometor.com>`_.

- **Subject Disambiguation**: Honors **Hans Kayser (1891–1964, DNB GND 118721372)**, founder of modern *Harmonik* (Nachlass ``SLA-Kayser``, Swiss Literary Archives, Bern)—strictly distinct from Egyptologist Hans Kayser (1911–1989), literary theorist Wolfgang Kayser (1906–1960), and physicist Heinrich Kayser (1853–1940).
- **100% Copyright-Clean**: Hans Kayser's books (1926–1974) remain under Swiss/EU copyright through **December 31, 2034**, US URAA through **2028–2054**, and Robert Lilienfeld's English *Akróasis* (1970) through **2065**. This repository contains **zero verbatim copyrighted text and zero scanned plates**, pairing 100% original ``SymPy`` / ``geometor.model`` mathematics with verified public-domain 19th-century witnesses (**Albert von Thimus**, 1868 ``bsb10527783`` / 1876 ``bsb11761512``; **Victor Goldschmidt**, 1901) and archival links.

Eight-Entry Mathematical Catalog
--------------------------------

1. **The Pythagorean Lambdoma Lattice & Projective Tonwertstrahlen** (``KAYSER-01``) — Exact rational lattice :math:`L(p, q) = p/q`, 43 projective rays in the :math:`8 \times 8` table (:math:`1 + 2\sum_{k=2}^{N}\varphi(k)`), diamond embedding :math:`(p - q, p + q)`, prime-limit factorization, and octave reduction into :math:`[1, 2)`.
2. **Projective Dur/Moll Reciprocal Duality & Harmonic Conjugates** (``KAYSER-02``) — Projective involution :math:`\iota(p/q) = q/p` exchanging Major (*Dur*) :math:`4:5:6` and Minor (*Moll*) :math:`15:12:10`, plus monochord transversal invariance with exact cross-ratio :math:`(A, B; C, D) = -1`.
3. **Villard de Honnecourt's Straightedge Teilungskanon** (``KAYSER-03``) — 100% straightedge-only ``geometor.model.Model`` (zero circles) generating exact reciprocals :math:`1/2, 1/3, \dots, 1/n` purely by line-line incidence, rendered via ``geometor.explorer.render``.
4. **Goldschmidt's Law of Complication (Ektypik) & Crystal Spreads** (``KAYSER-04``) — Exact Farey / Stern–Brocot mediants :math:`N_0 \to N_3` and Rational Trigonometry interfacial spreads :math:`s = (h_1 k_2 - h_2 k_1)^2 / [(h_1^2 + k_1^2)(h_2^2 + k_2^2)]`.
5. **Harmonia Plantarum: Fibonacci Lambdoma Convergents & Floral Spreads** (``KAYSER-05``) — Diamond Fibonacci-Lucas identity :math:`(F_n - F_{n+2}, F_n + F_{n+2}) = (-F_{n+1}, L_{n+1})`, Cassini identity, and the pentagonal spread sum :math:`\operatorname{spread}(\pi/5) + \operatorname{spread}(2\pi/5) = 5/4`.
6. **The Doric Temples at Paestum** (``KAYSER-06``) — Exact rational peristyle ratios (:math:`9:18 = 1:2`, :math:`6:13`, :math:`6:14 = 3:7`), intercolumniation bays (:math:`8:17, 5:12, 5:13`), and musical entablature intervals.
7. **Exact Just-Intonation Tuning Engine & Web Audio Lambdoma Studio** (``KAYSER-07``) — Exact Scala ``.scl``, multi-channel 14-bit pitch-bend MIDI (SMF Type 0), 16-bit PCM WAV exporters, and browser-native interactive Lambdoma studio.
8. **Albert von Thimus (1868/1876), Homonym Disambiguation & Archival Lineage** (``KAYSER-08``) — BSB MDZ public-domain witnesses, DNB ``GND 118721372``, ``SLA-Kayser`` (Bern), mdw Vienna, Harmonik Zentrum Deutschland, and GEOMETOR cross-corpus concordance.

Local Build & Verification
--------------------------

.. code-block:: bash

   uv run --no-sync pytest
   ruff check --no-cache src tests demos
   publish build --clean
   publish audit-book

Part of the GEOMETOR Digital Library
------------------------------------

Explore all **Digital Editions** and **Catalogs** at https://geometor.com/books/.
