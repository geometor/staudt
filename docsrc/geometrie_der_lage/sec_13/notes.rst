:layout: book
:canonical_id: § 13 (Notes)
:breadcrumb_title: Notes
:order: 15
:type: notes
:excerpt: Projective boundaries of plane figures, convex polygons, interior and exterior regions, and dual partitions by points and lines (Articles 169–183).
:folios: 0105, 0106, 0107, 0108, 0109, 0110, 0111, 0112, 0113, 0114, 0115
:folio: 1847 p. 90–100
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_13-notes:
.. _geometrie-sec_13-notes:
.. _geometrie-sec-13-notes:

Critical Notes: § 13. On Plane Figures & Related Forms
======================================================

.. rubric:: Scholarly Commentary — *Geometrie der Lage* (Nürnberg, 1847), § 13 (pp. 90–100)

* **Projective Jordan Curve Theorem & Excluded Line Systems (Arts. 170–171)**: In the Euclidean plane, every simple closed curve divides the plane into a bounded interior and an unbounded exterior; in :math:`\mathbb{RP}^2`, by contrast, an *odd-order* closed line (such as a projective straight line) does *not* disconnect the plane at all! :person:`Von Staudt <staudt>` characterizes the exact topological criterion: a simple closed curve separates :math:`\mathbb{RP}^2` into two regions iff it has **even order**, with one region (the *figure*, homeomorphic to a disk) containing no odd-order line and its supplement (homeomorphic to a Möbius band) containing infinitely many. Under projective duality, the interior of an oval corresponds to the *excluded system* :math:`G` of lines avoiding the oval!
* **Projective Convexity & Anticipation of Conics (Arts. 178–181)**: By defining convex plane figures solely through the projective condition that no straight line cuts the perimeter :math:`f` in more than two points, von Staudt constructs a metric-free theory of **convex ovals and supporting lines** (Art. 179) and proves **polar duality of convex bodies in :math:`\mathbb{RP}^2`** (Art. 180)—long before Minkowski's metric support-function duality. Look especially at Art. 181: rotating a secant through an interior point moves its two intersection points in the *same* sense (elliptic involution, no real tangents), whereas rotating through an exterior point moves them in *opposite* senses (hyperbolic involution, two real tangents)—the exact topological prototype for von Staudt's conic theory in §§ 19–20! Compare the interior/exterior angle properties here with :ref:`Euclid I.16 <euclid:i.16>` and :ref:`I.21 <euclid:i.21>` (audited via :person:`Pasch <pasch>`'s :term:`planar separation axiom <pasch-grundsatz>` in ``geometor.staudt.pasch``).
* **Combinatorial Hyperplane Arrangements in :math:`\mathbb{RP}^2` (Arts. 172–177, 183)**: Art. 183's inductive proof of :math:`f_2 = \binom{n}{2} + 1` regions for :math:`n` projective lines in general position (yielding :math:`\frac{r(r-3)}{2} + 1` bounded Euclidean cells when one of the :math:`n = r + 1` lines is the :term:`line at infinity <unendlich-fernes-element>`) is a classic of discrete projective geometry alongside :person:`Steiner <steiner>`'s 1826 plane-division formula. Notice also Remark IV (:math:`n = 5`): five lines in general position in :math:`\mathbb{RP}^2` *always* form 5 triangles, 5 quadrangles, and 1 pentagon—giving the unique topological type of a projective 5-line arrangement!
* **Terminology Note (*hohler Winkel*, Art. 172)**: In 19th-century German geometry, *hohler Winkel* (literally "hollow angle") denotes a **convex / salient angle** less than two right angles (contrasted with *erhabener Winkel*, a reflex angle greater than two right angles), **not** an English "concave" (> 180°) angle; it is translated accordingly as *convex plane angle* and *convex dihedral angle*.
* **1847 Witness & Typographical Notes (Folios ``0105``–``0115``, pp. 90–100)**:

  - Minor grammatical and compositor slips in the 1847 witness normalized in the English translation: Art. 172 p. 92 ``welchen`` (for ``welche``) and trailing commas on list items 3, 5, 6; Art. 180 p. 96 ``von welcher der eine`` (for ``welchen``); Art. 181 p. 97 ``den ... Strahlenbüschel`` (for dative ``dem``); Art. 183 p. 99 ``aufeinaderfolgende`` (dropped ``n``).
  - Von Staudt's complementary dot notation (:math:`AB \cdot C`, :math:`AC \cdot B`, :math:`BC \cdot A`) and superscript complement notation (:math:`F^1, G^1` vs. reciprocal subscripts :math:`F_1, G_1`) are preserved throughout.

Primary witness: Karl Georg Christian von Staudt, *Geometrie der Lage* (Nürnberg: Verlag der Friedr. Korn'schen Buchhandlung, 1847; Internet Archive `geometriederlage00stauuoft <https://archive.org/details/geometriederlage00stauuoft>`__, University of Toronto Library).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0105``–``0115`` (pp. 90–100) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/staudt/tree/main/resources/geometrie_der_lage/folios>`_ · `Edit this unit <https://github.com/geometor/staudt/tree/main/docsrc/geometrie_der_lage/sec_13>`_.
