:layout: book
:type: catalog_entry
:order: 2
:title: Projective Dur/Moll Reciprocal Duality and Harmonic Conjugates
:breadcrumb_title: II. Dur/Moll Duality
:excerpt: Exact projective involution iota(p/q) = q/p exchanging the overtone Major (Dur) triad 4:5:6 with the undertone Minor (Moll) triad 15:12:10, and monochord transversal invariance with harmonic cross-ratio (A, B; C, D) = -1.

.. _kayser-02:

================================================================
Projective *Dur*/*Moll* Reciprocal Duality & Harmonic Conjugates
================================================================

.. enunciation::

   The projective involution :math:`\iota(p / q) = q / p` acts on the Diamond Lambdoma
   as mirror reflection :math:`(x, y) \mapsto (-x, y)`, exchanging the overtone Major
   (*Dur*) triad :math:`4 : 5 : 6` (:math:`1, 5/4, 3/2`) with the reciprocal undertone
   Minor (*Moll*) triad :math:`1/4 : 1/5 : 1/6 = 15 : 12 : 10` (:math:`1, 6/5, 3/2`).
   On any monochord transversal cutting the Lambdoma ray pencil from :math:`(0, 0)`,
   the octave endpoints and harmonic mean satisfy Staudt's exact projective harmonic
   cross-ratio :math:`(A, B; C, D) = -1`.

.. picture:: kayser_dur_moll_duality.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-02``
   * - **Classical & Projective Lineage**
     - :ref:`cite-nicomachus-intro` (Book II.28–29), :ref:`person-staudt` (1847), :ref:`person-klein`, & :ref:`person-kayser`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}` (exact rational projective invariants; zero floating-point atoms)
   * - **Exact SymPy Validators**
     - :func:`geometor.kayser.duality.prove_dur_moll_duality`,
       :func:`geometor.kayser.duality.compute_harmonic_means`,
       :func:`geometor.kayser.duality.verify_transversal_invariance`
   * - **GEOMETOR Concordance**
     - `geometor/nicomachus <https://geometor.github.io/nicomachus/>`_,
       `geometor/staudt <https://geometor.github.io/staudt/>`_,
       `geometor/klein <https://geometor.github.io/klein/>`_

The Projective Involution :math:`\iota(p/q) = q/p`
--------------------------------------------------

On the positive projective line :math:`\mathbb{P}^1(\mathbb{Q}^+)`, define the order-two
involution

.. math::

   \iota : \frac{p}{q} \longmapsto \frac{q}{p},
   \qquad
   \iota \circ \iota = \mathrm{id},
   \qquad
   r \cdot \iota(r) = 1.

In homogeneous coordinates :math:`[p : q]`, :math:`\iota` is represented by the involutory
matrix :math:`\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \in PGL(2, \mathbb{Q})`. Under
the diamond embedding :math:`(x, y) = (p - q,\; p + q)` of :ref:`kayser-01`, swapping
:math:`p \leftrightarrow q` sends :math:`(x, y) \mapsto (-x, y)`, an exact mirror reflection
across the unison spine :math:`x = 0`.

Applying :math:`\iota` to the acoustic **overtone Major (*Dur*) triad** :math:`4 : 5 : 6`
yields exact :term:`Dur / Moll Polarity`:

1. **Overtone Major (*Dur*)**: Dividing :math:`(4, 5, 6)` by its root :math:`4` gives
   :math:`\bigl(1,\; \tfrac{5}{4},\; \tfrac{3}{2}\bigr)`, ascending by a just major third
   (:math:`\times \tfrac{5}{4}`) followed by a just minor third (:math:`\times \tfrac{6}{5}`).
2. **Undertone Minor (*Moll*)**: Taking exact reciprocals produces
   :math:`\tfrac{1}{4} : \tfrac{1}{5} : \tfrac{1}{6}`. Clearing denominators by
   :math:`\operatorname{lcm}(4, 5, 6) = 60` yields the primitive descending integers
   :math:`15 : 12 : 10`. Ordering ascending (:math:`10 : 12 : 15`) and normalizing by the
   root :math:`10` gives

   .. math::

      \left(\frac{10}{10},\; \frac{12}{10},\; \frac{15}{10}\right)
      = \left(1,\; \frac{6}{5},\; \frac{3}{2}\right),

   ascending by a just minor third (:math:`\times \tfrac{6}{5}`) followed by a just major
   third (:math:`\times \tfrac{5}{4}`)—the exact mirror order of intervals.
3. **Octave Mirror Equivalence**: Directly applying :math:`\iota` to
   :math:`\bigl(1, \tfrac{5}{4}, \tfrac{3}{2}\bigr)` produces :math:`\bigl(1, \tfrac{4}{5}, \tfrac{2}{3}\bigr)`,
   whose octave-normalized pitches :math:`\bigl\{\tfrac{4}{3}, \tfrac{8}{5}, 2\bigr\}`
   transpose down by the fourth factor :math:`\tfrac{3}{4}` identically onto
   :math:`\bigl\{1, \tfrac{6}{5}, \tfrac{3}{2}\bigr\}`.

Monochord Transversals & Staudt Harmonic Conjugates
---------------------------------------------------

Given positive endpoints :math:`a < b`, the Pythagorean arithmetic and harmonic means are

.. math::

   M_A = \frac{a + b}{2},
   \qquad
   M_H = \frac{2 a b}{a + b},
   \qquad
   M_A \cdot M_H = a b = M_G^2.

For the octave :math:`a = 1, b = 2` (or :ref:`person-nicomachus`'s *Perfect Musical
Proportion* :math:`6 : 8 :: 9 : 12`), :math:`M_A = \tfrac{3}{2}` (fifth) and
:math:`M_H = \tfrac{4}{3}` (fourth). Computing the projective cross-ratio of
:math:`(a, b; M_H, 0)` on the monochord line yields

.. math::

   (a, b;\; M_H, 0)
   = \frac{(M_H - a)(0 - b)}{(M_H - b)(0 - a)}
   = \frac{\dfrac{a(b - a)}{a + b}(-b)}{\dfrac{b(a - b)}{a + b}(-a)}
   = -1,

proving that :math:`(1, 2; \tfrac{4}{3}, 0)` is an exact :term:`Harmonic Conjugate` range.
Moreover, intersecting any four Lambdoma rays :math:`r_1, r_2, r_3, r_4` from :math:`(0, 0)`
with a horizontal diamond transversal :math:`p + q = S` gives points
:math:`P(r_i) = \bigl(S \frac{r_i - 1}{r_i + 1},\; S\bigr)`. Because
:math:`r \mapsto \frac{r - 1}{r + 1}` is a Möbius transformation, the cross-ratio along
every monochord transversal remains identically :math:`-1` for all :math:`S > 0`.

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Invariant
     - Exact Symbolic Value (``geometor.kayser.duality``)
   * - Major (*Dur*) triad & steps
     - :math:`4:5:6 \iff (1, 5/4, 3/2)` · steps :math:`(5/4,\; 6/5)`
   * - Minor (*Moll*) reciprocal & steps
     - :math:`1/4:1/5:1/6 = 15:12:10 \iff (1, 6/5, 3/2)` · steps :math:`(6/5,\; 5/4)`
   * - Octave means (:math:`a = 1, b = 2`)
     - :math:`M_A = 3/2`, :math:`M_H = 4/3`, :math:`M_A \cdot M_H = 2 = a b`
   * - Nicomachus proportion (:math:`a = 6, b = 12`)
     - :math:`M_A = 9`, :math:`M_H = 8`, :math:`M_A \cdot M_H = 72`
   * - Monochord cross-ratio :math:`(1, 2; 4/3, 0)`
     - :math:`-1` (verified via ``geometor.model.invariants.is_harmonic``)
   * - Diamond transversal :math:`p + q = 12`
     - :math:`P(1)=(0,12),\, P(2)=(4,12),\, P(4/3)=(\tfrac{12}{7},12),\, P(0)=(-12,12)` · cross-ratio :math:`-1`
