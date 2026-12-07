:layout: book
:type: catalog_entry
:order: 7
:title: Exact Just-Intonation Tuning Engine and Interactive Web Audio Lambdoma Studio
:breadcrumb_title: VII. Just-Intonation Audio Studio
:excerpt: Exact rational Scala (.scl), multi-channel 14-bit pitch-bend MIDI (SMF Type 0), and 16-bit PCM WAV exporters in geometor.kayser.audio paired with an interactive browser-native Web Audio Lambdoma Studio.

.. _kayser-07:

===============================================================================
Exact Just-Intonation Tuning Engine & Interactive Web Audio Lambdoma Studio
===============================================================================

.. enunciation::

   Every pitch ratio in :mod:`geometor.kayser.audio` remains an exact positive
   :class:`sympy.Rational` through scale construction and Scala ``.scl`` export, deferring
   floating-point evaluation strictly to final hardware serialization boundaries: 14-bit
   per-channel MIDI pitch-bend words (centered at ``8192``) and 16-bit signed PCM WAV
   phase synthesis. Click any :math:`(p, q)` node in the interactive studio below to hear
   beat-free :term:`Just Intonation` directly in your browser.

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KAYSER-07``
   * - **Acoustic & Software Scope**
     - Scala ``.scl``, Standard MIDI File (SMF Type 0), 16-bit Mono PCM WAV & Web Audio API
   * - **Algebraic Field**
     - :math:`\mathbb{Q}^+` (exact rational ratios; hardware quantization only at export boundary)
   * - **Exact SymPy Validators**
     - :func:`geometor.kayser.audio.export_scala_scl`,
       :func:`geometor.kayser.audio.export_midi_bytes`,
       :func:`geometor.kayser.audio.export_wav_bytes`,
       :func:`geometor.kayser.audio.midi_note_and_pitch_bend`
   * - **Standalone Studio Asset**
     - ``docsrc/_static/js/lambdoma_audio.js`` (zero inline ``<script>`` inside any SVG)
   * - **GEOMETOR Concordance**
     - `geometor/kepler <https://geometor.github.io/kepler/>`_,
       `geometor/wildberger <https://geometor.github.io/wildberger/>`_

Interactive Web Audio Lambdoma Studio
-------------------------------------

Toggle **View: Matrix / Diamond**, switch between **Monochord**, **Pure Sine**, and
**Harmonic Organ** timbres, enable **Chord Hold** to build beat-free polyphonic harmonies,
or audition the *Dur* Major (:math:`4:5:6`), *Moll* Minor (:math:`10:12:15`), Pythagorean
Tetractys, Septimal Seventh, and Paestum Hera II presets. Download exact ``.scl`` or
``.wav`` files directly from your active chord selection.

.. raw:: html

   <div id="kayser-lambdoma-studio" class="kayser-lambdoma-studio" data-order="8">
     <p>Enable JavaScript to launch the interactive Web Audio Lambdoma Studio.</p>
   </div>

Exact Serialization Mathematics
-------------------------------

1. **Scala ``.scl`` Exact Rational Output** (:term:`Scala Format`):
   Given any positive rational collection :math:`\{p_i / q_i\}`, :func:`~geometor.kayser.audio.export_scala_scl`
   validates zero-float purity via :func:`~geometor.kayser.catalog.assert_no_floats`, strips
   implicit unison :math:`1/1`, sorts ascending, and writes exact integer fractions ``p/q``
   (e.g., ``5/4``, ``3/2``, ``2/1``)—never decimal cents approximations.

2. **Multi-Channel 14-Bit Pitch-Bend MIDI (SMF Type 0)**:
   For a target exact ratio :math:`p / q` relative to MIDI root :math:`m_0` (default ``60`` =
   middle C) with pitch-bend half-range :math:`B = 2` semitones, the hardware MIDI note
   :math:`m` and exact 14-bit pitch-bend integer :math:`w \in [0, 16383]` are

   .. math::

      \Delta s = 12 \log_2\!\left(\frac{p}{q}\right),
      \qquad
      m = m_0 + \operatorname{round}(\Delta s),
      \qquad
      w = 8192 + \operatorname{round}\!\left(\frac{\Delta s - (m - m_0)}{B}\cdot 8192\right).

   In ``chord=True`` mode, :func:`~geometor.kayser.audio.export_midi_bytes` routes each voice
   to its own MIDI channel (skipping percussion channel 9) so simultaneous chord pitches
   preserve independent exact just-intonation offsets.

3. **16-Bit Signed PCM WAV Synthesis**:
   Starting from exact rational frequencies :math:`f_j = f_0 \cdot (p_j / q_j)` (defaulting
   to scientific Pythagorean pitch :math:`f_0 = 256\,\mathrm{Hz} = 2^8\,\mathrm{Hz}`) and
   exact rational partial weights :math:`\{(k, a_k)\}`, sample phases
   :math:`\varphi_{j,k}[n] = \frac{2\pi k f_j n}{f_s}` are evaluated exclusively inside the
   final PCM rendering loop with a smooth raised-cosine attack/release envelope.

Canonical Just-Intonation Reference Table
-----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 14 18 22 22

   * - Interval
     - Exact Ratio
     - Prime Limit
     - 12-TET Offset (cents)
     - 14-Bit MIDI Bend (C4)
   * - Unison
     - :math:`1/1`
     - 1-limit
     - ``0.00 ¢``
     - Note ``60``, Bend ``8192``
   * - Pythagorean Whole Tone
     - :math:`9/8`
     - 3-limit
     - ``+3.91 ¢``
     - Note ``62``, Bend ``8352``
   * - Just Minor Third (*Moll*)
     - :math:`6/5`
     - 5-limit
     - ``+15.64 ¢``
     - Note ``63``, Bend ``8833``
   * - Just Major Third (*Dur*)
     - :math:`5/4`
     - 5-limit
     - ``−13.69 ¢``
     - Note ``64``, Bend ``7631``
   * - Perfect Fourth
     - :math:`4/3`
     - 3-limit
     - ``−1.96 ¢``
     - Note ``65``, Bend ``8112``
   * - Perfect Fifth
     - :math:`3/2`
     - 3-limit
     - ``+1.96 ¢``
     - Note ``67``, Bend ``8272``
   * - Septimal Seventh
     - :math:`7/4`
     - 7-limit
     - ``−31.17 ¢``
     - Note ``70``, Bend ``6915``
   * - Octave
     - :math:`2/1`
     - 2-limit
     - ``0.00 ¢``
     - Note ``72``, Bend ``8192``
