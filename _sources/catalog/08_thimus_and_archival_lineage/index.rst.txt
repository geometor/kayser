:layout: book
:type: catalog_entry
:order: 8
:title: Albert von Thimus (1868/1876), Homonym Disambiguation & Archival Lineage
:breadcrumb_title: VIII. Thimus & Archival Lineage
:excerpt: Verified scholarly provenance for Hans Kayser (1891–1964, DNB GND 118721372), mandatory homonym disambiguation, public-domain 19th-century witnesses (Thimus 1868/1876 BSB MDZ, Goldschmidt 1901), SLA-Kayser Bern holdings, and GEOMETOR cross-corpus concordance.

.. _kayser-08:

===============================================================================
Albert von Thimus (1868/1876), Homonym Disambiguation & Archival Lineage
===============================================================================

.. enunciation::

   Modern *Harmonik* rests on a verifiable philological and mathematical chain: from
   Nicomachus of Gerasa and Iamblichus, through **Albert Freiherr von Thimus**'s
   100% globally public-domain *Die harmonikale Symbolik des Alterthums* (1868/1876,
   BSB MDZ ``bsb10527783`` / ``bsb11761512``) and **Victor Goldschmidt**'s *Über Harmonie
   und Complication* (1901), to **Hans Kayser (1891–1964, DNB GND 118721372)**, whose
   copyrighted twentieth-century corpus is preserved at the Swiss Literary Archives
   (``SLA-Kayser``, Bern) and honored here strictly through original exact symbolic
   mathematics.

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-08``
   * - **Authority Record**
     - `DNB GND 118721372 <https://d-nb.info/gnd/118721372>`_ (:ref:`person-kayser`, 1891–1964)
   * - **Public-Domain Precursors**
     - :ref:`source-thimus-1868-bsb` (`bsb10527783 <https://www.digitale-sammlungen.de/en/view/bsb10527783>`_, `bsb11761512 <https://www.digitale-sammlungen.de/en/view/bsb11761512>`_) & :ref:`cite-goldschmidt-1901`
   * - **Archival Repositories**
     - :ref:`source-sla-kayser-bern` (``SLA-Kayser``, Bern), `mdw Vienna <https://www.mdw.ac.at/>`_, `Harmonik Zentrum Deutschland <https://harmonik-zentrum-deutschland.de/>`_
   * - **Exact SymPy Validator**
     - :func:`geometor.kayser.lambdoma.lambdoma_ratio_count` & :func:`geometor.kayser.catalog.load_catalog_manifest`

Mandatory Homonym Disambiguation
--------------------------------

Library catalogs and search engines frequently conflate four distinct German-speaking
scholars bearing the surname **Kayser**. Every entry in ``geometor/kayser`` refers
exclusively to **Hans Kayser (1891–1964, DNB GND 118721372)**:

.. list-table::
   :header-rows: 1
   :widths: 24 14 22 40

   * - Scholar
     - Lifespan
     - Field
     - Disambiguation Status
   * - **Hans Kayser** (``GND 118721372``)
     - 1891–1964
     - *Harmonik*, Pythagorean Lambdoma, Music Theory (Bern/Basel)
     - **SUBJECT OF THIS REPOSITORY** (Estate: ``SLA-Kayser``, Bern)
   * - Hans Kayser
     - 1911–1989
     - Egyptology (Director, Roemer- und Pelizaeus-Museum Hildesheim)
     - *Distinct homonym — excluded*
   * - Wolfgang Kayser
     - 1906–1960
     - Literary Theory (*Das sprachliche Kunstwerk*, Göttingen)
     - *Distinct homonym — excluded*
   * - Heinrich Kayser
     - 1853–1940
     - Experimental Physics & Spectroscopy (*Handbuch der Spectroscopie*, Bonn)
     - *Distinct homonym — excluded*

Copyright Status & Clean-Room Methodology
-----------------------------------------

To maintain an unimpeachable scholarly archive across European, Swiss, and United States
jurisdictions, this repository separates **globally public-domain 19th-century sources**
from **still-copyrighted 20th-century editions**:

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Work / Collection
     - Legal Status
     - Policy in ``geometor/kayser``
   * - :ref:`person-thimus`, *Die harmonikale Symbolik des Alterthums* (Vol. I 1868 ``bsb10527783``; Vol. II 1876 ``bsb11761512``)
     - **100% Public Domain** worldwide (d. 1878)
     - Primary historical Lambdoma witness (:ref:`source-thimus-1868-bsb`)
   * - :ref:`person-goldschmidt`, *Über Harmonie und Complication* (1901)
     - **100% Public Domain** worldwide (d. 1933)
     - Primary crystallographic complication witness (:ref:`kayser-04`)
   * - :ref:`person-kayser`, Monographs (1926–1974: *Orpheus*, *Harmonia Plantarum*, *Akróasis*, *Teilungs-Kanon*, *Lehrbuch*, *Paestum*, *Orphikon*)
     - Copyrighted: Swiss/EU through **31 Dec 2034**; US URAA through **2028–2054**
     - **Zero verbatim text, zero scanned plates**; bibliographic pointers & independent exact symbolic math only
   * - Robert Lilienfeld, *Akróasis: The Theory of World Harmonics* (1970)
     - Copyrighted through **2065**
     - **Zero verbatim text**; bibliographic entry only (:ref:`cite-lilienfeld-1970`)

Cross-Corpus GEOMETOR Concordance
---------------------------------

Every mathematical theme formalized in ``geometor/kayser`` bridges directly into companion
repositories of the GEOMETOR Digital Library:

.. list-table::
   :header-rows: 1
   :widths: 16 26 58

   * - Entry
     - Core Mathematical Theme
     - Sister GEOMETOR Repositories
   * - :ref:`kayser-01`
     - Rational Lambdoma & *Tonwertstrahlen*
     - `nicomachus <https://geometor.github.io/nicomachus/>`_, `kepler <https://geometor.github.io/kepler/>`_
   * - :ref:`kayser-02`
     - *Dur*/*Moll* Involution & Cross-Ratio :math:`-1`
     - `nicomachus <https://geometor.github.io/nicomachus/>`_, `staudt <https://geometor.github.io/staudt/>`_, `klein <https://geometor.github.io/klein/>`_
   * - :ref:`kayser-03`
     - Straightedge *Teilungskanon* (Zero Circles)
     - `staudt <https://geometor.github.io/staudt/>`_, `elements <https://geometor.github.io/elements/>`_, `hambidge <https://geometor.github.io/hambidge/>`_
   * - :ref:`kayser-04`
     - Goldschmidt Complication & Crystal Spreads
     - `trees <https://geometor.github.io/trees/>`_, `kepler <https://geometor.github.io/kepler/>`_, `wildberger <https://geometor.github.io/wildberger/>`_
   * - :ref:`kayser-05`
     - *Harmonia Plantarum* & Floral Spreads
     - `phyllotaxis <https://geometor.github.io/phyllotaxis/>`_, `divine <https://geometor.github.io/divine/>`_, `thompson <https://geometor.github.io/thompson/>`_, `turing <https://geometor.github.io/turing/>`_
   * - :ref:`kayser-06`
     - Paestum Doric Proportions
     - `hambidge <https://geometor.github.io/hambidge/>`_, `euclid <https://geometor.github.io/euclid/>`_
   * - :ref:`kayser-07`
     - Scala / MIDI / WAV & Web Audio Studio
     - `kepler <https://geometor.github.io/kepler/>`_, `wildberger <https://geometor.github.io/wildberger/>`_
   * - :ref:`kayser-08`
     - Thimus (1868/1876), GND ``118721372`` & ``SLA-Kayser``
     - `nicomachus <https://geometor.github.io/nicomachus/>`_, `trees <https://geometor.github.io/trees/>`_
