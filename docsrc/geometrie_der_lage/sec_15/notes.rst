:layout: book
:canonical_id: § 15 (Notes)
:breadcrumb_title: Notes
:order: 17
:type: notes
:excerpt: Singular points, cusps, stationary tangents, inflection points, and von Staudt's combinatorial sign-triple calculus for space curves (Articles 197–212).
:folios: 0125, 0126, 0127, 0128, 0129, 0130, 0131, 0132, 0133
:folio: 1847 p. 110–118
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_15-notes:
.. _geometrie-sec_15-notes:
.. _geometrie-sec-15-notes:

Critical Notes: § 15. Elements of Return
========================================

.. rubric:: Scholarly Commentary — Cusps & Inflections — *Geometrie der Lage* (Nürnberg, 1847), § 15 (pp. 110–118)

* **Purely Synthetic Real Singularity Theory**: In § 15 (Arts. 197–212, pp. 110–118), :person:`von Staudt <staudt>` achieves one of the earliest purely topological classifications of real singularities of plane and twisted space curves—without coordinates, Taylor series, or curvature formulas. His parity operator :math:`\overline{xy}` (Art. 198) is mathematically multiplication in the two-element group :math:`(\{+,-\}, \cdot)` twisted by a sign flip (or equivalently addition in :math:`\mathbb{F}_2` with :math:`- \mapsto 1` and :math:`+ \mapsto 0`, so :math:`\overline{xy} = x + y \pmod 2` and :math:`\overline{xyz} = x + y + z \pmod 2`). Under this encoding, the local intersection-vs.-contact table :math:`(x, y_1, z_1) = (x, x+y, x+y+z) \pmod 2` (Arts. 204, 207) is simply the prefix-sum transformation of the three kinematic reversal parities, which immediately yields the exact inverse formulas :math:`y = \overline{xy_1}` and :math:`z = \overline{y_1z_1}`!
* **Modulo-2 Plücker–Klein Parity Laws**: Arts. 203 and 211–212 establish purely real-projective parity congruences (living in :math:`H_1(\mathbb{RP}^2; \mathbb{Z}/2\mathbb{Z})` and :math:`\mathbb{RP}^3`) that foreshadow :person:`Felix Klein <klein>`'s celebrated 1876 real relation between inflections, cusps, isolated double tangents, and order/class of real plane curves. Whereas classical Euclidean tangency (:ref:`Euclid Book III <euclid:book-iii>`) treated contact solely for convex circles, von Staudt rigorously separates *touching* (locally remaining on one side of a line or plane) from *cutting* (passing from one side to the other) even at higher-order inflections and cusps.
* **Polymorphic Notation & Print Witness Notes (Folios 0125–0133)**:

  * Throughout § 15, :person:`von Staudt <staudt>` deliberately overloads the single symbols :math:`P`, :math:`B`, and :math:`s` to denote simultaneously a moving point, its osculating straight line, and its osculating plane (or curve, tangent developable, and osculating plane-pencil), emphasizing the unified flag geometry of a space curve.
  * Folio ``0129`` (p. 114, Art. 206) prints superscript :math:`z^1` (``\overline{yz} = z^1`` and ``yz^1``), contrasting with the subscript notation :math:`y_1, z_1` in Arts. 204 and 207; preserved faithfully in both German and English tracks.
  * Minor 1847 printer anomalies documented in the archival folio notes—``des Büschel s`` (Art. 198, p. 110), turned sort ``vou`` for ``von`` (p. 111) and ``Ebenenbüschəls`` (p. 114), neuter slip ``welche`` for ``welches`` (Art. 202, p. 112), ``Ebenbüschels`` and ``mit einer festen Gerade`` (Art. 208, p. 115)—affect neither sense nor mathematical precision.

Primary witness: Karl Georg Christian von Staudt, *Geometrie der Lage* (Nürnberg: Verlag der Friedr. Korn'schen Buchhandlung, 1847; Internet Archive `geometriederlage00stauuoft <https://archive.org/details/geometriederlage00stauuoft>`__, University of Toronto Library).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0125``–``0133`` (pp. 110–118) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/staudt/tree/main/resources/geometrie_der_lage/folios>`_ · `Edit this unit <https://github.com/geometor/staudt/tree/main/docsrc/geometrie_der_lage/sec_15>`_.
