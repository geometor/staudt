:layout: book
:canonical_id: § 7 (Notes)
:breadcrumb_title: Notes
:order: 9
:type: notes
:excerpt: Complete quadrangles and quadrilaterals, spatial pentagons, Desargues's theorem on perspective triangles, and perspective tetrahedra (Articles 79–92).
:folios: 0051, 0052, 0053, 0054, 0055, 0056, 0057, 0058
:folio: 1847 p. 36–43
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_07-notes:
.. _geometrie-sec_07-notes:
.. _geometrie-sec-07-notes:

Critical Notes: § 7. On Complete n-Gons, n-Laterals & Desargues's Theorem
=========================================================================

.. rubric:: Scholarly Commentary — *Geometrie der Lage* (Nürnberg, 1847), § 7 (pp. 36–43)

.. picture:: /_static/figures/unit2_complete_quadrangle_harmonic.svg
   :alt: Complete plane quadrangle EFGH cutting carrier line l in harmonic tetrad (A, B; C, D) = -1.
   :caption: **From Complete Quadrangles (§ 7, Arts. 80–81, 88, 91) to Harmonic Uniqueness (§ 8, Art. 93):** The six sides of a :term:`complete plane quadrangle <vollstaendiges-viereck>` :math:`EFGH` group into three opposite pairs; by Arts. 88 and 91, once five sides meet a carrier line :math:`\ell` at fixed traces :math:`A, B, C`, the sixth side :math:`[FH]` meets :math:`\ell` at a unique point :math:`D` independent of the quadrangle.

* **Why Arts. 88, 90 & 91 Lift into Three Dimensions (:person:`Hilbert <hilbert>` Chapter V)**: :person:`Von Staudt <staudt>`'s breathtakingly short proofs of :person:`Desargues <desargues>`'s Two-Triangle Theorem (Art. 90) and complete-quadrangle perspective uniqueness (Art. 91) lift the coplanar configuration into an auxiliary plane in three-dimensional space and invoke Arts. 87–88 directly! In 1899 (:cite:`Grundlagen Kap. V <hilbert:1899>`, ``geometor/hilbert``), :person:`David Hilbert <hilbert>` proved that within a purely two-dimensional plane lacking 3D incidence axioms, Desargues's Theorem is *independent* of the planar incidence axioms: in a non-Desarguesian plane (such as the Moulton plane), Art. 91 fails and different complete quadrangles cutting the same collinear triad :math:`(A, B, C)` produce *different* sixth-side traces :math:`D`! In ``geometor.staudt.quadrangle``, ``prove_symbolic_quadrangle_uniqueness()`` proves over :math:`\mathbb{Q}(c, u, v, t)` that in any Desarguesian coordinate plane the sixth-side trace :math:`D_x = \frac{c}{2c - 1}` is algebraically invariant across all off-line parameters :math:`(u, v, t)`.
* **Russell's 1897 Critique vs. 1903 Vindication**: In :cite:`*An Essay on the Foundations of Geometry* (1897, §§ 114–120) <russell:1897>` (``geometor/bertrand-russell``), :person:`Bertrand Russell <russell>` initially suspected von Staudt's quadrangle apparatus of hidden metrical circularity; by :cite:`*The Principles of Mathematics* (1903, Ch. XLV, §§ 365–370) <russell:1903>`, informed by :person:`Pasch <pasch>` (:cite:`1882 <pasch:1882>`) and projective axiomatics (later synthesized in :person:`Veblen <veblen>` & Young :cite:`1910 <veblen:1910>`), Russell retracted his objection and hailed von Staudt's pure-incidence quadrangle architecture as one of the supreme achievements of nineteenth-century logic of relations.
* **Desargues's :math:`10_3` and the Spatial :math:`(15_4, 20_3)` Configurations (Arts. 86, 90 & 92)**: Notice how von Staudt never names Desargues in Art. 90, instead revealing the deep combinatorial symmetry of the :math:`10_3` configuration as the planar section of the complete spatial pentagon :math:`K_5` (Art. 86), in which *every* point plays the role of perspective center for one of ten pairs of perspective triangles. Art. 92 elevates this exact phenomenon one dimension higher to the complete spatial 6-point configuration (15 points, 20 lines, 15 planes = the Cremona–Richmond / :math:`K_6` spatial incidence geometry of 15 pairs of perspective tetrahedra).
* **Textual & Typographical Notes (Folios ``0051``–``0058``)**: Four minor 1847 compositor slips preserved in the diplomatic German folios are cleanly resolved in the English translation: ``dem zweitem`` for ``dem zweiten`` (Art. 79, folio ``0051``), ``ebeno`` for ``ebene`` (Art. 85 *Anm.*, folio ``0054``), ``Dreiechs`` for ``Dreiecks`` (Art. 87 right column, folio ``0055``), and ``vollständen`` for ``vollständigen`` (Art. 92 closing paragraph, folio ``0058``).

Archival Folio Provenance
-------------------------

Primary witness: Karl Georg Christian von Staudt, *Geometrie der Lage* (Nürnberg: Verlag der Friedr. Korn'schen Buchhandlung, 1847; Internet Archive `geometriederlage00stauuoft <https://archive.org/details/geometriederlage00stauuoft>`__, University of Toronto Library).

.. list-table::
   :header-rows: 1
   :widths: 12 12 22 54

   * - Folio
     - 1847 p.
     - Internet Archive
     - GitHub Witness Assets
   * - ``0051``
     - 36
     - `leaf n50 <https://archive.org/details/geometriederlage00stauuoft/page/n50/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0051.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0051.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0051.notes.rst>`__
   * - ``0052``
     - 37
     - `leaf n51 <https://archive.org/details/geometriederlage00stauuoft/page/n51/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0052.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0052.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0052.notes.rst>`__
   * - ``0053``
     - 38
     - `leaf n52 <https://archive.org/details/geometriederlage00stauuoft/page/n52/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0053.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0053.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0053.notes.rst>`__
   * - ``0054``
     - 39
     - `leaf n53 <https://archive.org/details/geometriederlage00stauuoft/page/n53/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0054.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0054.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0054.notes.rst>`__
   * - ``0055``
     - 40
     - `leaf n54 <https://archive.org/details/geometriederlage00stauuoft/page/n54/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0055.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0055.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0055.notes.rst>`__
   * - ``0056``
     - 41
     - `leaf n55 <https://archive.org/details/geometriederlage00stauuoft/page/n55/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0056.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0056.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0056.notes.rst>`__
   * - ``0057``
     - 42
     - `leaf n56 <https://archive.org/details/geometriederlage00stauuoft/page/n56/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0057.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0057.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0057.notes.rst>`__
   * - ``0058``
     - 43
     - `leaf n57 <https://archive.org/details/geometriederlage00stauuoft/page/n57/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0058.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0058.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0058.notes.rst>`__
