:layout: book
:canonical_id: § 8 (Notes)
:breadcrumb_title: Notes
:order: 10
:type: notes
:excerpt: Metric-free definition and Desarguesian uniqueness of the fourth harmonic element via complete quadrangles, harmonic invariance, and symmetries (Articles 93–102).
:folios: 0058, 0059, 0060, 0061, 0062, 0063, 0064
:folio: 1847 p. 43–49
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_08-notes:
.. _geometrie-sec_08-notes:
.. _geometrie-sec-08-notes:

Critical Notes: § 8. Harmonic Forms
===================================

.. rubric:: Scholarly Commentary — *Geometrie der Lage* (Nürnberg, 1847), § 8 (pp. 43–49)

.. picture:: /_static/figures/unit2_complete_quadrangle_harmonic.svg
   :alt: Complete plane quadrangles EFGH and E'F'G'H' cutting carrier line AB in the unique harmonic fourth D.
   :caption: **Pure Straightedge Harmonic Fourth (Art. 93):** Two independent complete quadrangles :math:`EFGH` and :math:`E'F'G'H'` determine the identical fourth harmonic point :math:`D` purely by straightedge intersections. *(Notation note: the symbolic library labels the opposite-side diagonal points :math:`A, B` and the given diagonal trace :math:`C` so that :math:`(A, B; C, D) = -1`, whereas von Staudt in Art. 93 labels the opposite-side points :math:`A, C` and the diagonal traces :math:`B, D` so that the cyclic sequence :math:`ABCD` displays the separation of :math:`(A, C)` by :math:`(B, D)` directly.)*

* **The Emancipation of Harmonicity from Metric Cross-Ratios (Art. 93)**: Earlier masters—:person:`Pappus <pappus>` (:cite:`Synagoge Book VII <pappus:synagoge>`), :person:`Desargues <desargues>`, :person:`Poncelet <poncelet>`, :person:`Möbius <mobius>` (:cite:`1827 <mobius:1827>`), :person:`Steiner <steiner>` (:cite:`1832 <steiner:1832>`), and :person:`Chasles <chasles>`—all defined four harmonic points through a metric ratio of signed segments :math:`\frac{AB}{BC} : \frac{AD}{DC} = -1` (generalizing the classical metric harmonic division of a triangle's base by internal and external angle bisectors rooted in :ref:`Euclid VI.3 <euclid:vi.3>`). In Art. 93, :person:`von Staudt <staudt>` reverses the logical order: harmonicity is defined *solely* by the incidence of a :term:`complete plane quadrangle <vollstaendiges-viereck>`, invoking no length, angle, or arithmetic ratio.
* **Desarguesian Uniqueness & :person:`Hilbert <hilbert>` Chapter V**: Von Staudt's one-sentence proof of uniqueness in Art. 93 cites Arts. 88 and 91 (his spatial Desargues theorems of § 7). In :cite:`Grundlagen der Geometrie Kap. V <hilbert:1899>`, :person:`David Hilbert <hilbert>` proved that in a single plane without three-dimensional incidence axioms, uniqueness of the fourth harmonic point is equivalent to Desargues's theorem; in non-Desarguesian planes, distinct quadrangles on the same collinear triad produce distinct fourth points. In ``geometor.staudt.quadrangle``, ``construct_harmonic_fourth_straightedge`` and ``verify_quadrangle_independence`` verify algebraically over :math:`\mathbb{Q}` that the fourth harmonic point is invariant across arbitrary off-line quadrangle choices without a single compass operation.
* **The Separation Proof & :person:`Pasch <pasch>`'s Order Axiomatics (Art. 93 para. 2)**: To prove that :math:`(A, C)` and :math:`(B, D)` :term:`separate one another <getrennte-paare>`, von Staudt lifts the plane :math:`ACE` into a three-sided ray-pyramid from an apex :math:`S` and argues that a plane :math:`SHF` cutting two faces :math:`SCE, SEA` cannot cut the third face :math:`SAC`. From a modern axiomatic standpoint, this step invokes planar/spatial order separation—made fully explicit thirty-five years later by :person:`Moritz Pasch <pasch>` (:cite:`1882 § 2 <pasch:1882>`, :term:`Pasch's planar separation axiom <pasch-grundsatz>`) and :person:`Hilbert <hilbert>`'s Group II order axioms.
* **:person:`Russell <russell>`'s 1897 Critique vs. 1903 Vindication**: In :cite:`*An Essay on the Foundations of Geometry* (1897, §§ 114–120) <russell:1897>`, :person:`Bertrand Russell <russell>` initially suspected von Staudt's quadrangle construction of concealed metrical circularity; by :cite:`*The Principles of Mathematics* (1903, Ch. XLV, §§ 365–370) <russell:1903>`, he withdrew the objection and celebrated the pure incidence reduction of Art. 93 as a triumph of relational logic.
* **Dihedral Symmetry :math:`D_4` (Art. 96) & Harmonic Pole–Polar Duality (Arts. 100–102)**: Art. 96 proves purely synthetically that harmonicity is invariant under the 8-element dihedral group :math:`D_4` preserving the partition :math:`\{\{A, C\}, \{B, D\}\}`, using the auxiliary quadrangle :math:`EKFL` built from the diagonal intersection :math:`K = EG \cap FH` and the Desargues center :math:`L = ED \cap FB \cap CK`. Arts. 100–102 then establish the iterative chains of harmonically perspective triangles and tetrahedra and the projective harmonic polar of a point with respect to a triangle or tetrahedron—subsuming Ceva's and Menelaus's theorems without ratios of lengths.
* **1847 Witness & Typographical Notes (Folios ``0058``–``0064``, pp. 43–49)**: The Nuremberg first printing exhibits two wrong-sort misprints on p. 44 (``Strabl`` for ``Strahl`` in Art. 93 and ``geechnitten`` for ``geschnitten`` in Art. 94) and uses raised superscript numerals (:math:`A^1 B^1 C^1`, :math:`A^1 B^1 C^1 D^1`) for the circumscribed triangles and tetrahedra on pp. 47–48 to distinguish them cleanly from the inscribed subscripted chains (:math:`A_1 B_1 C_1`, :math:`A_2 B_2 C_2`).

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
   * - ``0058``
     - 43
     - `leaf n57 <https://archive.org/details/geometriederlage00stauuoft/page/n57/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0058.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0058.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0058.notes.rst>`__
   * - ``0059``
     - 44
     - `leaf n58 <https://archive.org/details/geometriederlage00stauuoft/page/n58/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0059.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0059.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0059.notes.rst>`__
   * - ``0060``
     - 45
     - `leaf n59 <https://archive.org/details/geometriederlage00stauuoft/page/n59/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0060.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0060.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0060.notes.rst>`__
   * - ``0061``
     - 46
     - `leaf n60 <https://archive.org/details/geometriederlage00stauuoft/page/n60/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0061.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0061.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0061.notes.rst>`__
   * - ``0062``
     - 47
     - `leaf n61 <https://archive.org/details/geometriederlage00stauuoft/page/n61/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0062.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0062.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0062.notes.rst>`__
   * - ``0063``
     - 48
     - `leaf n62 <https://archive.org/details/geometriederlage00stauuoft/page/n62/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0063.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0063.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0063.notes.rst>`__
   * - ``0064``
     - 49
     - `leaf n63 <https://archive.org/details/geometriederlage00stauuoft/page/n63/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0064.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0064.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0064.notes.rst>`__
