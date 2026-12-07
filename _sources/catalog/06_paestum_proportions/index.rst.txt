:layout: book
:type: catalog_entry
:order: 6
:title: The Doric Temples at Paestum: Exact Architectural Harmonic Ratios
:breadcrumb_title: VI. Paestum Proportions
:excerpt: Exact rational column ratios (9:18 = 1:2, 6:13, 6:14 = 3:7), intercolumniation bays (8:17, 5:12, 5:13), and Doric entablature musical intervals of the three Greek temples at Paestum (Hera I, Athena, Hera II).

.. _kayser-06:

====================================================================
The Doric Temples at Paestum: Exact Architectural Harmonic Ratios
====================================================================

.. enunciation::

   The three standing Doric peripteral temples at ancient Poseidonia (Paestum, Magna
   Graecia)—the Temple of Hera I (ca. 550 BCE), Temple of Athena (ca. 500 BCE), and Temple
   of Hera II (ca. 460 BCE)—encode distinct exact rational peristyle column ratios
   :math:`9 : 18 = 1 : 2` (octave), :math:`6 : 13` (octave-reduced flank ratio :math:`13/12`,
   with intercolumniation bays :math:`5 : 12 \to 6/5` minor third), and
   :math:`6 : 14 = 3 : 7` (octave-reduced flank ratio :math:`7/6`, septimal minor third),
   paired with classical 3- and 5-limit stylobate and entablature proportions.

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-06``
   * - **Archaeological & Harmonik Context**
     - Magna Graecia Doric Sanctuary at Paestum & :ref:`person-kayser` (*Paestum*, 1958, :ref:`cite-kayser-corpus`)
   * - **Algebraic Field**
     - :math:`\mathbb{Q}^+` (exact integer and rational ratios; zero floating-point atoms)
   * - **Exact SymPy Validators**
     - :func:`geometor.kayser.paestum.get_paestum_temples`,
       :func:`geometor.kayser.paestum.temple_harmonic_intervals`,
       :func:`geometor.kayser.paestum.verify_paestum_ratios`
   * - **GEOMETOR Concordance**
     - `geometor/hambidge <https://geometor.github.io/hambidge/>`_,
       `geometor/euclid <https://geometor.github.io/euclid/>`_,
       `geometor/kepler <https://geometor.github.io/kepler/>`_

Exact Peristyle & Intercolumniation Ratios
------------------------------------------

In Doric temple planning, a peripteral colonnade with :math:`m` front columns and :math:`n`
flank columns defines two exact commensurable integer ratios:

.. math::

   r_{\text{col}} = \frac{m}{n} \quad \left(r_{\text{col}}^{-1} = \frac{n}{m}\right),
   \qquad
   r_{\text{bay}} = \frac{m - 1}{n - 1} \quad \left(r_{\text{bay}}^{-1} = \frac{n - 1}{m - 1}\right),

measuring the column-count rhythm and the intercolumniation-bay rhythm respectively. Across
the three Paestum temples, spanning roughly ninety years of archaic-to-classical Doric
evolution, these exact ratios partition cleanly inside the Lambdoma:

.. list-table::
   :header-rows: 1
   :widths: 24 14 14 16 14 18

   * - Temple (Traditional Name)
     - Date
     - Columns :math:`m \times n`
     - Ratio :math:`m : n`
     - Bays :math:`(m-1):(n-1)`
     - Octave Flank Ratio
   * - **Temple of Hera I** (*Basilica*)
     - ca. 550 BCE
     - :math:`9 \times 18`
     - :math:`1 : 2`
     - :math:`8 : 17`
     - :math:`1/1` (Octave :math:`2/1`)
   * - **Temple of Athena** (*Ceres*)
     - ca. 500 BCE
     - :math:`6 \times 13`
     - :math:`6 : 13`
     - :math:`5 : 12`
     - :math:`13/12` (Bays :math:`12/5 \to 6/5`)
   * - **Temple of Hera II** (*Poseidon*)
     - ca. 460 BCE
     - :math:`6 \times 14`
     - :math:`3 : 7`
     - :math:`5 : 13`
     - :math:`7/6` (Septimal m3)

Musical-Proportional Architecture of the Three Temples
------------------------------------------------------

1. **Temple of Hera I ("Basilica", ca. 550 BCE)**:
   Uniquely enneastyle (:math:`9` front columns with a central axial colonnade dividing the
   cella), Hera I realizes the exact **octave** :math:`9 : 18 = 1 : 2` in its peristyle count.
   Its canonical harmonic elevation models pair a Pythagorean double-fourth stylobate
   proportion (:math:`9 : 4 \to 9/8`), column slenderness :math:`9 : 2`, entablature ratio
   :math:`5 : 2 \to 5/4` (Ptolemaic major third), triglyph-to-metope :math:`3 : 2` (fifth),
   and intercolumniation-to-diameter :math:`4 : 3` (fourth).

2. **Temple of Athena ("Temple of Ceres", ca. 500 BCE)**:
   Adopting the hexastyle front (:math:`6 \times 13`), its intercolumniation bay ratio
   :math:`(6 - 1) : (13 - 1) = 5 : 12` gives the exact reciprocal :math:`12/5`, which reduces
   across one octave directly to the **just minor third** :math:`6/5`! Its stylobate
   (:math:`9/4 \to 9/8`), cella-to-peristyle width (:math:`5/3`, just major sixth), and
   entablature-to-column (:math:`3/1 \to 3/2`, twelfth) remain entirely within the 5-limit
   Ptolemaic lattice.

3. **Temple of Hera II ("Temple of Poseidon", ca. 460 BCE)**:
   Combining hexastyle front with fourteen flank columns gives :math:`6 : 14 = 3 : 7`, whose
   flank-to-front ratio :math:`7/3` reduces by one octave to the exact **7-limit septimal
   minor third** :math:`7/6`. Its canonical stylobate plan model (:math:`5 : 2 \to 5/4`,
   major third), architrave-to-frieze unison (:math:`1 : 1`), and triglyph-to-metope fifth
   (:math:`3 : 2`) anchor the classical High Doric canon.

Contrast with Dynamic Symmetry
------------------------------

Whereas Jay Hambidge (`geometor/hambidge <https://geometor.github.io/hambidge/>`_) analyzed
Greek temple plans through irrational quadratic root rectangles (:math:`\sqrt{2}, \sqrt{3},
\sqrt{5}, \phi`), harmonic proportion theory (:ref:`person-kayser`, :ref:`person-nicomachus`)
models the discrete stone-course modules, triglyph rhythms, and peristyle counts strictly
within exact commensurable rational ratios :math:`\mathbb{Q}^+`, directly audifiable in
:ref:`kayser-07`.

Machine-Verified Exact Symbolic Invariants
------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Invariant
     - Exact Symbolic Value (``geometor.kayser.paestum``)
   * - Hera I column & bay ratios
     - :math:`9/18 = 1/2` (octave :math:`2/1`) · bays :math:`8/17`
   * - Athena column & bay ratios
     - :math:`6/13` · bays :math:`5/12` (reciprocal :math:`12/5 \xrightarrow{\div 2} 6/5`, minor third)
   * - Hera II column & bay ratios
     - :math:`6/14 = 3/7` (reciprocal :math:`7/3 \xrightarrow{\div 2} 7/6`, septimal minor third) · bays :math:`5/13`
   * - Reciprocal closure check
     - :math:`r \cdot r^{-1} = 1` verified identically for all 18 harmonic proportions across all 3 temples
