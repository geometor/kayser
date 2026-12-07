:layout: book
:type: catalog_entry
:order: 3
:title: Villard de Honnecourt's Straightedge Teilungskanon
:breadcrumb_title: III. Straightedge Teilungskanon
:excerpt: Pure straightedge-only geometor.model construction (zero circles, auto_intersect=False) realizing Villard de Honnecourt's crossed-diagonal harmonic square generating exact reciprocals 1/2, 1/3, 1/4, 1/5, 1/6, ..., 1/n purely by line-line incidence.

.. _kayser-03:

====================================================
Villard de Honnecourt's Straightedge *Teilungskanon*
====================================================

.. enunciation::

   From the vertices of the octave double-square :math:`A(0,0), B(1,0), C(1,1), D(0,1)`
   with extension :math:`E(2,0), F(2,1)`, pure straightedge line-line incidence—employing
   **zero circles** and zero metric measurements—constructs every exact harmonic reciprocal
   subdivision :math:`L_k = (1/k, 0)` for :math:`k = 2, 3, 4, \dots, n`, and every
   consecutive triple with the origin forms an exact Staudt harmonic range
   :math:`(L_{k-1}, L_{k+1};\; L_k, A) = -1`.

.. picture:: kayser_teilungskanon.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-03``
   * - **Historical Lineage**
     - :ref:`cite-villard-1230` (BnF MS fr. 19093) & :ref:`person-kayser` (*Ein harmonikaler Teilungs-Kanon*, 1946)
   * - **Algebraic Field**
     - :math:`\mathbb{Q}` (pure straightedge incidence in ``geometor.model``; zero circles, zero floats)
   * - **Exact SymPy Validator**
     - :func:`geometor.kayser.teilungskanon.build_teilungskanon_model`,
       :func:`geometor.kayser.teilungskanon.verify_teilungskanon_invariants`
   * - **Canonical SVG Renderer**
     - :func:`geometor.explorer.render.render_model_svg` via :func:`geometor.kayser.figures.render_teilungskanon_svg`
   * - **GEOMETOR Concordance**
     - `geometor/staudt <https://geometor.github.io/staudt/>`_,
       `geometor/elements <https://geometor.github.io/elements/>`_,
       `geometor/hambidge <https://geometor.github.io/hambidge/>`_

Pure Straightedge-Only Incidence Algorithm
------------------------------------------

Constructing the :term:`Teilungskanon` inside ``geometor.model.Model(auto_intersect=False)``
without invoking any compass operation (``len(model.circles) == 0``) proceeds in two pure
projective stages:

1. **Stage 1 — Pure Straightedge Octave Bisection (:math:`x = 1/2`)**:
   Inside the octave double-square :math:`A(0,0), B(1,0), C(1,1), D(0,1), E(2,0), F(2,1)`,
   intersect diagonals :math:`[AC]` (:math:`y = x`) and :math:`[BD]` (:math:`y = 1 - x`)
   against the double-square diagonals :math:`[DE]` (:math:`y = 1 - x/2`) and
   :math:`[AF]` (:math:`y = x/2`):

   .. math::

      P_{23} = [AC] \cap [DE] = \left(\frac{2}{3}, \frac{2}{3}\right),
      \qquad
      Q_{23} = [BD] \cap [AF] = \left(\frac{2}{3}, \frac{1}{3}\right).

   Line :math:`[P_{23} Q_{23}]` is the exact vertical :math:`x = 2/3`, meeting base
   :math:`[AB]` at :math:`L_{23} = (2/3, 0)` and top :math:`[DC]` at
   :math:`U_{23} = (2/3, 1)`. Joining :math:`[A U_{23}]` (:math:`y = \tfrac{3}{2} x`) with
   :math:`[DE]` and :math:`[D L_{23}]` (:math:`y = 1 - \tfrac{3}{2} x`) with :math:`[AF]`
   produces

   .. math::

      S_2 = \left(\frac{1}{2}, \frac{3}{4}\right),
      \qquad
      T_2 = \left(\frac{1}{2}, \frac{1}{4}\right),

   so :math:`v_2 = [S_2 T_2]` is identically the vertical midline :math:`x = 1/2`, meeting
   :math:`[AB]` at :math:`L_2 = (1/2, 0)`, :math:`[DC]` at :math:`U_2 = (1/2, 1)`, and
   passing through the square center :math:`P_2 = [AC] \cap [BD] = (1/2, 1/2)`.

2. **Stage 2 — Inductive Harmonic Cascade (:math:`1/k \to 1/(k+1)`)**:
   Given :math:`L_k = (1/k, 0)` and :math:`U_k = (1/k, 1)` for any :math:`k \ge 2`, construct
   the descending ray :math:`[D L_k]` (:math:`y = 1 - k x`) and ascending ray
   :math:`[A U_k]` (:math:`y = k x`):

   .. math::

      P_{k+1} = [AC] \cap [D L_k] = \left(\frac{1}{k+1},\; \frac{1}{k+1}\right),
      \qquad
      Q_{k+1} = [BD] \cap [A U_k] = \left(\frac{1}{k+1},\; \frac{k}{k+1}\right).

   Because :math:`k \ge 2 \implies \frac{1}{k+1} \ne \frac{k}{k+1}`, the two distinct points
   :math:`P_{k+1}` and :math:`Q_{k+1}` uniquely determine the exact vertical line
   :math:`v_{k+1} = [P_{k+1} Q_{k+1}]` (:math:`x = \frac{1}{k+1}`), whose meets with
   :math:`[AB]` and :math:`[DC]` yield :math:`L_{k+1} = \bigl(\tfrac{1}{k+1}, 0\bigr)` and
   :math:`U_{k+1} = \bigl(\tfrac{1}{k+1}, 1\bigr)`.

Harmonic Range Proof Along the Monochord Base
---------------------------------------------

For every :math:`k \ge 2` (with :math:`L_1 = B = (1, 0)`), the reciprocal :math:`1/k` is
the exact harmonic mean of :math:`1/(k - 1)` and :math:`1/(k + 1)`:

.. math::

   \frac{2 \cdot \dfrac{1}{k - 1} \cdot \dfrac{1}{k + 1}}{\dfrac{1}{k - 1} + \dfrac{1}{k + 1}}
   = \frac{2}{(k + 1) + (k - 1)}
   = \frac{1}{k}.

By the theorem of :ref:`kayser-02`, every consecutive base quadruple satisfies the exact
Staudt projective invariant

.. math::

   (L_{k-1},\; L_{k+1};\; L_k,\; A) = -1, \qquad k = 2, 3, \dots, n - 1.

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Invariant
     - Exact Symbolic Value (``geometor.kayser.teilungskanon``)
   * - Circle count in ``Model``
     - ``0`` (100% pure straightedge line-line incidence)
   * - Base harmonic ladder (:math:`n = 6`)
     - :math:`L_2 = (\tfrac{1}{2}, 0),\; L_3 = (\tfrac{1}{3}, 0),\; L_4 = (\tfrac{1}{4}, 0),\; L_5 = (\tfrac{1}{5}, 0),\; L_6 = (\tfrac{1}{6}, 0)`
   * - Main diagonal crossings
     - :math:`P_k = \bigl(\tfrac{1}{k}, \tfrac{1}{k}\bigr) \in [AC]` verified by ``model.assert_collinear``
   * - Vertical parallelism
     - :math:`v_k \parallel [AD]` verified for all :math:`k = 2, \dots, n` via ``model.assert_parallel``
   * - Consecutive cross-ratios
     - :math:`(L_{k-1}, L_{k+1}; L_k, A) = -1` for every :math:`k = 2, 3, 4, 5`
