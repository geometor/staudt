:layout: book
:canonical_id: § 9 (Notes)
:breadcrumb_title: Notes
:order: 11
:type: notes
:excerpt: Projective correspondence defined by preservation of harmonic nets, perspectivity, the Fundamental Theorem of Projective Geometry, and sense preservation (Articles 103–120).
:folios: 0064, 0065, 0066, 0067, 0068, 0069, 0070, 0071, 0072, 0073, 0074, 0075
:folio: 1847 p. 49–60
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_09-notes:
.. _geometrie-sec_09-notes:
.. _geometrie-sec-09-notes:
.. _geometrie-unit-3-notes:

Critical Notes: § 9. Projective Relationship Between One-Dimensional Forms
==========================================================================

.. rubric:: Scholarly Commentary — *Geometrie der Lage* (Nürnberg, 1847), § 9 (pp. 49–60)

* **The :person:`Klein <klein>`–:person:`Darboux <darboux>`–:person:`Pasch <pasch>` History of Art. 106 (Fundamental Theorem of Projective Geometry)**: In Art. 106, :person:`von Staudt <staudt>` argues that if two superposed projective ranges have more than two isolated fixed points without coinciding continuously, then between two *consecutive* fixed points :math:`A, B` one of the two complementary segments :math:`AB, B\cdot A` would contain no fixed point while the other contains a fixed point :math:`P`—contradicting the existence of the fourth harmonic point :math:`Q` inside :math:`AB`. :person:`Felix Klein <klein>` (:cite:`1873 <klein:1873>`) identified two deep foundational subtleties in this argument:

  1. **Continuity and Order Axioms**: Assuming two fixed points can be "consecutive" or that a harmonic net (:term:`harmonische Reihe <harmonische-reihe>`) is everywhere dense requires explicit order and Dedekind/Archimedean continuity axioms—later formalized by :person:`Moritz Pasch <pasch>` (:cite:`1882 <pasch:1882>`), :person:`David Hilbert <hilbert>` (:cite:`1899 <hilbert:1899>`), and :person:`Oswald Veblen <veblen>` (:cite:`1910 <veblen:1910>`).
  2. **Real vs. Complex Automorphisms**: Over :math:`\mathbb{C}`, complex conjugation :math:`z \mapsto \bar{z}` fixes :math:`0, 1, \infty` and preserves every harmonic cross-ratio (:math:`-1 = \overline{-1}`) without being projective! Over :math:`\mathbb{R}`, however, :person:`Jean-Gaston Darboux <darboux>` (:cite:`1880 <darboux:1880>`) proved that every harmonic-preserving bijection of :math:`\mathbb{P}^1(\mathbb{R})` automatically preserves positive squares, hence cyclic order and continuity, and is strictly projective—completely vindicating von Staudt over the real projective line. Over an arbitrary field :math:`\mathbb{F}`, a harmonic-preserving bijection is semilinear (projective iff :math:`\operatorname{Aut}(\mathbb{F}) = \{1\}`).

* **Decomposition into Perspectivities & Pappus's Legacy (Arts. 110–112)**: Art. 110 constructs the unique projectivity :math:`(A, B, C) \mapsto (A_3, B_3, C_3)` on a single line via at most three perspectivities, and Art. 112 uses this chain to explain the very name *projektivisch* and deduce continuity preservation. Notice how the affine corollary of Art. 114 (quadrangles with fixed side directions) connects projective concurrency directly to classical Euclidean parallelism (:ref:`Euclid I.27 <euclid:i.27>`–:ref:`I.31 <euclid:i.31>` and :ref:`VI.2 <euclid:vi.2>`).
* **The Hyperbolic Regulus Without Equations (Art. 115)**: Von Staudt constructs the doubly ruled quadric (one-sheeted hyperboloid / hyperbolic paraboloid) and its two mutually transversal reguli :math:`U, V` in half a page purely from Art. 106 applied to two pencils of planes—anticipating the spatial quadric classification of § 25 without a single quadratic equation.
* **Pure Synthetic Cross-Ratio Calculus & Bridge to *Beiträge* (Arts. 116–120)**: Arts. 116–120 lay the exact combinatorial foundation for von Staudt's :term:`throws <wurf>` (*Würfe*) in :cite:`*Beiträge* (1857) §§ 19–20 <staudt:1857>`. In cross-ratio terms, Art. 118 states :math:`(A, C; B, D) = (C, A; B, D) \iff \lambda = 1/\lambda` with :math:`\lambda \neq 1 \iff \lambda = -1`; Art. 119 states the invariance of :math:`(A, B; C, D)` under the Klein four-group :math:`V_4`; and Art. 120 states the multiplicative symmetry :math:`(M, N; A, B) = (M, N; A_1, B_1) \implies (M, N; A, A_1) = (M, N; B, B_1)` (which directly powers straightedge multiplication in ``geometor.staudt.throws``).
* **1847 Witness & Typographical Notes (Folios ``0064``–``0075``, pp. 49–60)**:

  - The 1847 Nuremberg witness prints ``Punht`` (for ``Punkt``) and ``hann`` (for ``kann``) on p. 53 (Art. 110 II & IV), ``die drei geraden Gebilden`` and ``nicht anderes`` on p. 57 (Arts. 115–116), and a notable formula erratum on p. 58 line 1: ``BCDA ⌅ BCDA`` instead of ``BCDA ⌅ bcda`` (emended cleanly to :math:`BCDA \barwedge bcda` in the English translation).
  - On p. 59 (Art. 120 line 2), a dropped subscript sort in ``MNA_1B ,`` is confirmed as :math:`MNA_1B_1` by paragraph 2 of the same article.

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
   * - ``0064``
     - 49
     - `leaf n63 <https://archive.org/details/geometriederlage00stauuoft/page/n63/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0064.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0064.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0064.notes.rst>`__
   * - ``0065``
     - 50
     - `leaf n64 <https://archive.org/details/geometriederlage00stauuoft/page/n64/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0065.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0065.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0065.notes.rst>`__
   * - ``0066``
     - 51
     - `leaf n65 <https://archive.org/details/geometriederlage00stauuoft/page/n65/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0066.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0066.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0066.notes.rst>`__
   * - ``0067``
     - 52
     - `leaf n66 <https://archive.org/details/geometriederlage00stauuoft/page/n66/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0067.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0067.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0067.notes.rst>`__
   * - ``0068``
     - 53
     - `leaf n67 <https://archive.org/details/geometriederlage00stauuoft/page/n67/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0068.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0068.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0068.notes.rst>`__
   * - ``0069``
     - 54
     - `leaf n68 <https://archive.org/details/geometriederlage00stauuoft/page/n68/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0069.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0069.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0069.notes.rst>`__
   * - ``0070``
     - 55
     - `leaf n69 <https://archive.org/details/geometriederlage00stauuoft/page/n69/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0070.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0070.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0070.notes.rst>`__
   * - ``0071``
     - 56
     - `leaf n70 <https://archive.org/details/geometriederlage00stauuoft/page/n70/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0071.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0071.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0071.notes.rst>`__
   * - ``0072``
     - 57
     - `leaf n71 <https://archive.org/details/geometriederlage00stauuoft/page/n71/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0072.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0072.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0072.notes.rst>`__
   * - ``0073``
     - 58
     - `leaf n72 <https://archive.org/details/geometriederlage00stauuoft/page/n72/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0073.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0073.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0073.notes.rst>`__
   * - ``0074``
     - 59
     - `leaf n73 <https://archive.org/details/geometriederlage00stauuoft/page/n73/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0074.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0074.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0074.notes.rst>`__
   * - ``0075``
     - 60
     - `leaf n74 <https://archive.org/details/geometriederlage00stauuoft/page/n74/mode/1up>`__
     - `Scan (.png) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0075.png>`__ · `Transcription (.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0075.rst>`__ · `Notes (.notes.rst) <https://github.com/geometor/staudt/blob/main/resources/geometrie_der_lage/folios/0075.notes.rst>`__
