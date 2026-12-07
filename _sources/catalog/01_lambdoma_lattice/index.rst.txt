:layout: book
:type: catalog_entry
:order: 1
:title: The Pythagorean Lambdoma Lattice and Projective Tonwertstrahlen
:breadcrumb_title: I. The Lambdoma Lattice
:excerpt: Exact rational Lambdoma lattice L(p, q) = p/q anchored at (0, 0), projective Tonwertstrahlen rays in P¹(Q⁺), diamond embedding (p - q, p + q), prime-limit factorization, and octave reduction into [1, 2).

.. _kayser-01:

=================================================================
The Pythagorean Lambdoma Lattice and Projective *Tonwertstrahlen*
=================================================================

.. enunciation::

   Every positive rational harmonic interval :math:`p / q \in \mathbb{Q}^+` occupies the
   lattice site :math:`(p, q)` in the Pythagorean Lambdoma anchored at :math:`(0, 0)`.
   All scaled integer multiples :math:`(k a, k b)` share a single projective ray
   (*Tonwertstrahl*) through the origin in :math:`\mathbb{P}^1(\mathbb{Q}^+)`, and the
   exact diamond embedding :math:`(p - q,\; p + q)` partitions the entire rational tone
   field into a central unison spine :math:`x = 0`, an overtone (*Dur*) wing
   :math:`x > 0`, and a mirror undertone (*Moll*) wing :math:`x < 0`.

.. picture:: kayser_lambdoma_diamond.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-01``
   * - **Primary Public-Domain Witness**
     - :ref:`cite-thimus-1868` (`BSB bsb10527783 <https://www.digitale-sammlungen.de/en/view/bsb10527783>`_) · :ref:`source-thimus-1868-bsb`
   * - **Harmonik Context**
     - :ref:`person-kayser` (`GND 118721372 <https://d-nb.info/gnd/118721372>`_) · :ref:`source-sla-kayser-bern`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}^+` (exact rational arithmetic; zero floating-point atoms)
   * - **Exact SymPy Validators**
     - :func:`geometor.kayser.lambdoma.lambdoma_lattice`,
       :func:`geometor.kayser.lambdoma.tonwertstrahlen`,
       :func:`geometor.kayser.lambdoma.lambdoma_ratio_count`
   * - **GEOMETOR Concordance**
     - `geometor/nicomachus <https://geometor.github.io/nicomachus/>`_,
       `geometor/kepler <https://geometor.github.io/kepler/>`_

Exact Lattice & Projective *Tonwertstrahlen*
--------------------------------------------

Let :math:`\mathbb{N}_+ = \{1, 2, 3, \dots\}`. The :term:`Lambdoma` assigns to each integer
pair :math:`(p, q) \in \mathbb{N}_+^2` the exact positive rational pitch ratio

.. math::

   L(p, q) = \frac{p}{q} \in \mathbb{Q}^+,

where :math:`p` counts the **overtone** (frequency multiplier along the *Dur* axis) and
:math:`q` counts the **undertone** (string-length multiplier along the *Moll* axis),
radiating from the singular boundary anchor :math:`O = (0, 0)` (symbolically :math:`0/0`).

Write :math:`k = \gcd(p, q)` and :math:`(a, b) = (p / k,\; q / k)` with :math:`\gcd(a, b) = 1`.
Because every multiple :math:`(k a, k b)` satisfies the exact determinant identity

.. math::

   \det \begin{pmatrix} a & k a \\ b & k b \end{pmatrix} = a(k b) - b(k a) = 0,

all lattice points representing the same musical pitch class :math:`a / b` lie strictly on
one Euclidean ray through :math:`(0, 0)`. In :term:`Harmonik`, this ray is called a
:term:`Tonwertstrahl <Tonwertstrahlen>`. Geometrically, the set of all distinct rays is
precisely the positive rational projective line :math:`\mathbb{P}^1(\mathbb{Q}^+)`.

For a truncated :math:`N \times N` Lambdoma (:math:`1 \le p, q \le N`), each coprime ray
:math:`[a : b]` is counted once at :math:`\max(a, b) = m`: unison :math:`(1, 1)` occurs at
:math:`m = 1`, and for every :math:`m \ge 2` there are exactly :math:`\varphi(m)` coprime
overtone pairs :math:`(m, b)` and :math:`\varphi(m)` mirror undertone pairs :math:`(a, m)`,
proving the exact cardinality theorem

.. math::

   \bigl|\mathbb{P}^1_N\bigr| = 1 + 2 \sum_{k=2}^{N} \varphi(k).

For the canonical :math:`8 \times 8` Lambdoma (:math:`64` nodes), this yields
:math:`1 + 2(1 + 2 + 2 + 4 + 2 + 6 + 4) = 43` distinct projective rays, verified by
:func:`geometor.kayser.lambdoma.verify_ray_collinearity`.

Diamond Embedding & Prime-Limit Factorization
---------------------------------------------

Applying the linear transformation

.. math::

   (p, q) \;\longmapsto\; (x, y) = (p - q,\; p + q)

maps the Cartesian quadrant into the symmetric **Diamond Lambdoma** (matching GEOMETOR
Portrait Study 44):

1. **Unison Spine**: :math:`p = q \iff x = 0`, placing :math:`1/1, 2/2, \dots, N/N` vertically
   down the central symmetry axis.
2. **Projective Collinearity Preserved**: Because :math:`(p, q) \mapsto (p - q, p + q)` is
   invertible and linear over :math:`\mathbb{Z}` (:math:`\det = 2`), every *Tonwertstrahl*
   :math:`k(a, b)` maps to :math:`k(a - b, a + b)`—remaining an exact straight ray from
   :math:`(0, 0)`.
3. **Octave Reduction into :math:`[1, 2)`**: Every positive rational :math:`r = p / q` admits
   a unique exact factorization :math:`r = 2^m \cdot \tilde{r}` with :math:`m \in \mathbb{Z}`
   and :math:`\tilde{r} \in [1, 2) \cap \mathbb{Q}^+`
   (:func:`geometor.kayser.lambdoma.octave_reduce`).
4. **Prime-Limit Hierarchy**: Factorizing :math:`a / b = \prod_i \ell_i^{e_i}` classifies
   every interval by its largest prime factor (:term:`Prime Limit`):

   - **2-Limit** (unison/octaves): :math:`1/1, 2/1, 1/2, 4/1, \dots`
   - **3-Limit** (Pythagorean fifths & fourths): :math:`3/2, 4/3, 9/8, 16/9, \dots`
   - **5-Limit** (Ptolemaic/just thirds & sixths): :math:`5/4, 6/5, 5/3, 8/5, 15/8, \dots`
   - **7-Limit** (septimal harmonics): :math:`7/4, 7/5, 7/6, 8/7, \dots`

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Invariant
     - Exact Symbolic Value (``geometor.kayser.lambdoma``)
   * - :math:`8 \times 8` lattice nodes & distinct rays
     - :math:`64` lattice points partitioned into :math:`43` *Tonwertstrahlen*
   * - General ray cardinality law
     - :math:`|\mathbb{P}^1_N| = 1 + 2\sum_{k=2}^{N}\varphi(k)` (exact for all :math:`N \ge 1`)
   * - Diamond embedding of :math:`(5, 4)`
     - :math:`(1, 9)`, ratio :math:`5/4`, 5-limit Ptolemaic/just major third
   * - Diamond embedding of :math:`(4, 5)`
     - :math:`(-1, 9)`, ratio :math:`4/5`, octave-reduced :math:`8/5` (shift :math:`-1`)
   * - Ray collinearity check on :math:`1/1`
     - :math:`\{(k, k)\}_{k=1}^{8} \mapsto \{(0, 2k)\}_{k=1}^{8}` (zero determinant from :math:`(0, 0)`)
