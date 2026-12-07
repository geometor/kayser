:layout: book
:type: catalog_entry
:order: 4
:title: Goldschmidt's Law of Complication (Ektypik) and Crystal Spreads
:breadcrumb_title: IV. Goldschmidt Ektypik
:excerpt: Exact Farey / Stern-Brocot mediant generation of Victor Goldschmidt's 1901 crystallographic Law of Complication (N_0 -> N_3) and Rational Trigonometry interfacial crystal-face spreads over Q.

.. _kayser-04:

====================================================================
Goldschmidt's Law of Complication (*Ektypik*) and Crystal Spreads
====================================================================

.. enunciation::

   Repeated Farey / Stern–Brocot mediant insertion :math:`(p_1/q_1,\; p_2/q_2) \mapsto
   (p_1 + p_2)/(q_1 + q_2)` generates Victor Goldschmidt's normal crystallographic series
   :math:`N_0 = \{0, \infty\} \to N_1 = \{0, 1, \infty\} \to
   N_2 = \{0, 1/2, 1, 2, \infty\} \to N_3 = \{0, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, \infty\}`
   with cardinality :math:`|N_g| = 2^g + 1`, unimodular determinant :math:`p_2 q_1 - p_1 q_2 = +1`,
   and exact Rational Trigonometry interfacial spreads
   :math:`s = \bigl[(p_1^2 + q_1^2)(p_2^2 + q_2^2)\bigr]^{-1} \in \mathbb{Q}`.

.. picture:: kayser_ektypik_complication.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-04``
   * - **Primary Public-Domain Witness**
     - :ref:`cite-goldschmidt-1901` (*Über Harmonie und Complication*, Berlin 1901, 100% PD)
   * - **Harmonik Context**
     - :ref:`person-kayser` (*Abhandlungen zur Ektypik harmonikaler Wertformen*, 1938; *Lehrbuch*, 1950)
   * - **Algebraic Field**
     - :math:`\mathbb{Q}` (exact Stern–Brocot mediants & Rational Trigonometry spreads)
   * - **Exact SymPy Validators**
     - :func:`geometor.kayser.ektypik.complication_series`,
       :func:`geometor.kayser.ektypik.verify_complication_series`,
       :func:`geometor.kayser.ektypik.crystal_face_spread`
   * - **GEOMETOR Concordance**
     - `geometor/trees <https://geometor.github.io/trees/>`_,
       `geometor/kepler <https://geometor.github.io/kepler/>`_,
       `geometor/wildberger <https://geometor.github.io/wildberger/>`_

Stern–Brocot Mediant Generation of :math:`N_g`
----------------------------------------------

In *Über Harmonie und Complication* (1901), mineralogist :ref:`person-goldschmidt` observed
that the dominant faces within a crystal zone obey a discrete hierarchical rule—the
:term:`Law of Complication`—which :ref:`person-kayser` later took as the paradigm of
:term:`Ektypik` (spatial projection of harmonic ratios into physical form).

Represent each crystal zone pole as a reduced non-negative integer pair :math:`(p, q)` with
basal pinacoid :math:`0 = (0, 1)` and vertical prism :math:`\infty = (1, 0)`. Starting from
:math:`N_0 = [(0, 1), (1, 0)]`, generation :math:`N_{g+1}` inserts the exact Farey /
Stern–Brocot mediant :math:`(p_1 + p_2, q_1 + q_2)` between every adjacent pair
:math:`(p_1, q_1)` and :math:`(p_2, q_2)`:

.. math::

   \begin{aligned}
   N_0 &= \{0,\; \infty\}, && |N_0| = 2, \\
   N_1 &= \{0,\; 1,\; \infty\}, && |N_1| = 3, \\
   N_2 &= \{0,\; \tfrac{1}{2},\; 1,\; 2,\; \infty\}, && |N_2| = 5, \\
   N_3 &= \{0,\; \tfrac{1}{3},\; \tfrac{1}{2},\; \tfrac{2}{3},\; 1,\; \tfrac{3}{2},\; 2,\; 3,\; \infty\}, && |N_3| = 9.
   \end{aligned}

By induction on :math:`g \ge 0`:

1. **Cardinality**: :math:`|N_{g+1}| = 2|N_g| - 1 \implies |N_g| = 2^g + 1`.
2. **Unimodular Determinant**: If :math:`p_2 q_1 - p_1 q_2 = 1`, then both child pairs
   satisfy :math:`(p_1 + p_2)q_1 - p_1(q_1 + q_2) = p_2 q_1 - p_1 q_2 = 1` and
   :math:`p_2(q_1 + q_2) - (p_1 + p_2)q_2 = p_2 q_1 - p_1 q_2 = 1`.
3. **Reciprocal Symmetry**: Every :math:`N_g` is strictly invariant under the *Dur*/*Moll*
   involution :math:`(p, q) \mapsto (q, p)` of :ref:`kayser-02`.

Rational Trigonometry Crystal-Face Spreads
------------------------------------------

Classical goniometry measures angles between crystal faces via inverse tangents, introducing
transcendental approximations. Using N. J. Wildberger's Rational Trigonometry
(`geometor/wildberger <https://geometor.github.io/wildberger/>`_), the exact interfacial
**spread** between any two crystal zone normals :math:`(h_1, k_1)` and :math:`(h_2, k_2)` is
the purely rational invariant

.. math::

   s\bigl((h_1, k_1),\; (h_2, k_2)\bigr)
   = \frac{(h_1 k_2 - h_2 k_1)^2}{(h_1^2 + k_1^2)(h_2^2 + k_2^2)} \in \mathbb{Q} \cap [0, 1].

For a face :math:`(p, q) \in N_g`, its exact spread relative to the basal pinacoid
:math:`(0, 1)` is :math:`s_{\text{basal}} = \frac{p^2}{p^2 + q^2}`, while the spread
between any two **adjacent** faces in :math:`N_g` simplifies via unimodularity
(:math:`p_2 q_1 - p_1 q_2 = 1`) to the unit-numerator fraction

.. math::

   s\bigl((p_1, q_1),\; (p_2, q_2)\bigr) = \frac{1}{(p_1^2 + q_1^2)(p_2^2 + q_2^2)}.

Complete Exact Table for Generation :math:`N_3`
-----------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 14 14 18 22 32

   * - Face :math:`p/q`
     - Gen.
     - Spread :math:`s_{\text{basal}}`
     - Octave Ratio
     - Harmonic / Crystal Role
   * - :math:`0` (:math:`0/1`)
     - :math:`N_0`
     - :math:`0`
     - —
     - Basal pinacoid pole
   * - :math:`1/3`
     - :math:`N_3`
     - :math:`1/10`
     - :math:`4/3`
     - Undertone twelfth / fourth
   * - :math:`1/2`
     - :math:`N_2`
     - :math:`1/5`
     - :math:`1/1`
     - Lower octave
   * - :math:`2/3`
     - :math:`N_3`
     - :math:`4/13`
     - :math:`4/3`
     - Undertone fifth / fourth
   * - :math:`1` (:math:`1/1`)
     - :math:`N_1`
     - :math:`1/2`
     - :math:`1/1`
     - Unit pyramid (:math:`45^\circ`) / Unison
   * - :math:`3/2`
     - :math:`N_3`
     - :math:`9/13`
     - :math:`3/2`
     - Overtone perfect fifth
   * - :math:`2` (:math:`2/1`)
     - :math:`N_2`
     - :math:`4/5`
     - :math:`1/1`
     - Upper octave
   * - :math:`3` (:math:`3/1`)
     - :math:`N_3`
     - :math:`9/10`
     - :math:`3/2`
     - Overtone twelfth
   * - :math:`\infty` (:math:`1/0`)
     - :math:`N_0`
     - :math:`1`
     - —
     - Vertical prism pole (:math:`90^\circ`)
