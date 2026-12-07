:layout: book
:type: catalog_entry
:order: 5
:title: Harmonia Plantarum: Fibonacci Lambdoma Convergents and Floral Spreads
:breadcrumb_title: V. Harmonia Plantarum
:excerpt: Exact Fibonacci Lambdoma coordinates (F_n, F_{n+2}) converging to phi^{-2} with diamond Lucas depth (-F_{n+1}, L_{n+1}), Cassini identity F_{n+1}^2 - F_n F_{n+2} = (-1)^n, and exact 3-, 5-, and 6-fold floral harmonic spreads.

.. _kayser-05:

=========================================================================
*Harmonia Plantarum*: Fibonacci Lambdoma Convergents and Floral Spreads
=========================================================================

.. enunciation::

   Embedding botanical phyllotaxis fractions :math:`F_n / F_{n+2} \to \phi^{-2}` directly
   into the Diamond Lambdoma maps every Fibonacci node :math:`(F_n, F_{n+2})` identically
   to :math:`(-F_{n+1},\; L_{n+1})`, pairing horizontal Fibonacci displacement with exact
   Lucas depth while satisfying Cassini's identity :math:`F_{n+1}^2 - F_n F_{n+2} = (-1)^n`.
   Across floral symmetries, trimerous (3-fold) and hexamerous (6-fold) spreads live in
   :math:`\mathbb{Q}` (:math:`3/4, 1/4`), whereas pentamerous (5-fold) spreads live in
   :math:`\mathbb{Q}(\phi)` and satisfy the exact harmonic sum law
   :math:`\operatorname{spread}(\pi/5) + \operatorname{spread}(2\pi/5) = 5/4`
   (the Ptolemaic major third).

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-05``
   * - **Harmonik Context**
     - :ref:`person-kayser` (*Harmonia Plantarum*, 1943, :ref:`cite-kayser-corpus`) & classical botanical phyllotaxis
   * - **Algebraic Field**
     - :math:`\mathbb{Q}(\phi)` where :math:`\phi = \frac{1 + \sqrt{5}}{2}` (zero floating-point atoms)
   * - **Exact SymPy Validators**
     - :func:`geometor.kayser.plantarum.fibonacci_lambdoma_chain`,
       :func:`geometor.kayser.plantarum.verify_cassini_identity`,
       :func:`geometor.kayser.plantarum.floral_symmetry_catalog`,
       :func:`geometor.kayser.plantarum.verify_pentagonal_third_identity`
   * - **GEOMETOR Concordance**
     - `geometor/phyllotaxis <https://geometor.github.io/phyllotaxis/>`_,
       `geometor/divine <https://geometor.github.io/divine/>`_,
       `geometor/thompson <https://geometor.github.io/thompson/>`_,
       `geometor/turing <https://geometor.github.io/turing/>`_

Fibonacci-Lucas Coordinates Inside the Diamond Lambdoma
-------------------------------------------------------

In spiral botanical phyllotaxis (:term:`Harmonia Plantarum`), successive leaf primordia
around a shoot apex exhibit divergence fractions :math:`\frac{F_n}{F_{n+2}}`:

.. math::

   \frac{1}{2},\; \frac{1}{3},\; \frac{2}{5},\; \frac{3}{8},\; \frac{5}{13},\;
   \frac{8}{21},\; \frac{13}{34},\; \frac{21}{55},\; \dots \;\longrightarrow\;
   \phi^{-2} = \frac{3 - \sqrt{5}}{2},

whose overtone reciprocals :math:`\frac{F_{n+2}}{F_n}` converge to
:math:`\phi^2 = \frac{3 + \sqrt{5}}{2}`.

Placing the node :math:`(p, q) = (F_n, F_{n+2})` into the exact Diamond Lambdoma embedding
:math:`(p - q,\; p + q)` of :ref:`kayser-01` yields a striking exact identity linking the
Fibonacci sequence :math:`F_k` and the Lucas sequence :math:`L_k = F_{k-1} + F_{k+1}`:

.. math::

   (F_n - F_{n+2},\; F_n + F_{n+2}) = (-F_{n+1},\; L_{n+1}).

Simultaneously, consecutive Fibonacci triples obey **Cassini's identity**:

.. math::

   F_{n+1}^2 - F_n F_{n+2} = (-1)^n,

which guarantees that successive phyllotaxis convergents oscillate strictly above and below
the irrational golden ray :math:`\phi^{-2}` (matching the unimodular :math:`SL(2, \mathbb{Z})`
parastichy matrices of `geometor/turing <https://geometor.github.io/turing/>`_).

.. list-table::
   :header-rows: 1
   :widths: 8 16 18 18 16 24

   * - :math:`n`
     - Node :math:`(F_n, F_{n+2})`
     - Ratio :math:`F_n / F_{n+2}`
     - Diamond :math:`(-F_{n+1}, L_{n+1})`
     - Cassini :math:`(-1)^n`
     - Octave Ratio :math:`[1, 2)`
   * - ``1``
     - :math:`(1, 2)`
     - :math:`1/2`
     - :math:`(-1, 3)`
     - :math:`-1`
     - :math:`1/1`
   * - ``2``
     - :math:`(1, 3)`
     - :math:`1/3`
     - :math:`(-2, 4)`
     - :math:`+1`
     - :math:`4/3`
   * - ``3``
     - :math:`(2, 5)`
     - :math:`2/5`
     - :math:`(-3, 7)`
     - :math:`-1`
     - :math:`8/5`
   * - ``4``
     - :math:`(3, 8)`
     - :math:`3/8`
     - :math:`(-5, 11)`
     - :math:`+1`
     - :math:`3/2`
   * - ``5``
     - :math:`(5, 13)`
     - :math:`5/13`
     - :math:`(-8, 18)`
     - :math:`-1`
     - :math:`20/13`
   * - ``6``
     - :math:`(8, 21)`
     - :math:`8/21`
     - :math:`(-13, 29)`
     - :math:`+1`
     - :math:`32/21`

3-, 5-, and 6-Fold Floral Harmonics & The Pentagonal Major Third Law
--------------------------------------------------------------------

Classifying angiosperm perianth symmetries by exact Rational Trigonometry spreads
:math:`\operatorname{spread}(\theta) = \sin^2\theta` reveals an exact algebraic bridge
between botanical symmetry and 3-/5-limit just intonation:

1. **Trimerous (3-Fold — Monocotyledons: Liliaceae, Iridaceae, Trillium)**:
   Associated with 3-limit intervals :math:`(3/2, 4/3, 3/1)` and exact rational spread
   :math:`\operatorname{spread}(2\pi/3) = \operatorname{spread}(\pi/3) = \frac{3}{4} \in \mathbb{Q}`.
2. **Hexamerous (6-Fold — Dual Trimerous Perianths)**:
   Associated with intervals :math:`(2/1, 3/2, 6/5, 5/3)` and rational spreads
   :math:`\operatorname{spread}(\pi/3) = \frac{3}{4}`, :math:`\operatorname{spread}(\pi/6) = \frac{1}{4} \in \mathbb{Q}`.
3. **Pentamerous (5-Fold — Dicotyledons: Rosaceae, Malvaceae, Campanulaceae)**:
   Associated with 5-limit Ptolemaic intervals :math:`(5/4, 6/5, 5/3, 8/5)` and golden-field
   spreads

   .. math::

      \operatorname{spread}\!\left(\frac{\pi}{5}\right) = \frac{5 - \sqrt{5}}{8} = \frac{3 - \phi}{4},
      \qquad
      \operatorname{spread}\!\left(\frac{2\pi}{5}\right) = \frac{5 + \sqrt{5}}{8} = \frac{2 + \phi}{4}.

   Summing the two fundamental pentagonal spreads cancels :math:`\sqrt{5}` identically to
   produce the exact **5-limit Ptolemaic major third**:

   .. math::

      \operatorname{spread}\!\left(\frac{\pi}{5}\right)
      + \operatorname{spread}\!\left(\frac{2\pi}{5}\right)
      = \frac{(5 - \sqrt{5}) + (5 + \sqrt{5})}{8}
      = \frac{10}{8}
      = \frac{5}{4}.

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Invariant
     - Exact Symbolic Value (``geometor.kayser.plantarum``)
   * - Diamond embedding of :math:`(F_n, F_{n+2})`
     - :math:`(-F_{n+1},\; L_{n+1})` (verified for all :math:`n \ge 1`)
   * - Cassini alternating identity
     - :math:`F_{n+1}^2 - F_n F_{n+2} = (-1)^n`
   * - Limit of :math:`F_n / F_{n+2}` & :math:`F_{n+2} / F_n`
     - :math:`\phi^{-2} = (3 - \sqrt{5})/2` and :math:`\phi^2 = (3 + \sqrt{5})/2`
   * - Pentagonal spread sum law
     - :math:`\operatorname{spread}(\pi/5) + \operatorname{spread}(2\pi/5) = 5/4` (exact in :math:`\mathbb{Q}`)
