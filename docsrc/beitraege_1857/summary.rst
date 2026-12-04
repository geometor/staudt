:layout: book
:type: summary
:title: Contributions to the Geometry of Position — Summary
:canonical_id: Contributions to the Geometry of Position (Summary)
:breadcrumb_title: Summary
:tracks: English: index | German: title-de | Summary: summary
:excerpt: Book-level analytical overview of Karl Georg Christian von Staudt's Beiträge zur Geometrie der Lage, Zweites Heft (1857), establishing the pure straightedge Algebra of Throws (Rechnung mit Würfen) and intrinsic projective coordinates across §§ 19, 20, and 29.

.. _beitraege-1857-summary:
.. _beitraege-summary:

Contributions to the Geometry of Position (1857) — Analytical Summary
=====================================================================

.. rubric:: Karl Georg Christian von Staudt — *Beiträge zur Geometrie der Lage, Zweites Heft* (Nürnberg, 1857)

In the *Zweites Heft* (Second Fascicle, 1857) of his *Beiträge zur Geometrie der Lage*, :person:`Karl Georg Christian von Staudt <staudt>` completes the emancipation of projective geometry begun in his 1847 :doc:`Geometry of Position </geometrie_der_lage/index>`. Having already defined harmonic separation, projectivities, involutions, and conic sections without metric measurement, von Staudt demonstrates in 1857 that **full field arithmetic and intrinsic coordinates** arise directly from straightedge incidence on a projective line—prior to any notion of Euclidean distance, angle, or arithmetic cross-ratio.

Core Mathematical Architecture
------------------------------

* **:doc:`§ 19. The Concept and Addition of Throws (arts. 256–267) <sec_19/index>`**: Introduces the :term:`throw <wurf>` :math:`(ABCD)` as a projective equivalence class of four ordered collinear elements. Fixing a gauge triad :math:`(P_0, P_1, P_\infty)` on a carrier line :math:`\ell`, von Staudt defines straightedge addition :math:`S = X + Y` via a parabolic double perspectivity fixing :math:`P_\infty` (centers :math:`U, V` collinear with :math:`P_\infty` and perspective axis :math:`a = [P_\infty R]`), proving uniqueness, commutativity, associativity, and harmonic negation :math:`-X` directly from Desargues's theorem.
* **:doc:`§ 20. Pure Straightedge Multiplication of Throws (arts. 268–269) <sec_20/index>`**: Defines straightedge multiplication :math:`P = X \cdot Y` via a hyperbolic double perspectivity fixing both :math:`P_0` and :math:`P_\infty` (centers :math:`U, V` collinear with :math:`P_0` and axis :math:`a = [P_\infty W]`). Together with addition, the :term:`Algebra of Throws <rechnung-mit-wuerfen>` satisfies the complete field axioms—later analyzed by :person:`David Hilbert <hilbert>` (:cite:`1899 <hilbert:1899>`), :person:`Gerhard Hessenberg <hilbert>` (:cite:`1905 <hessenberg:1905>`), and :person:`Oswald Veblen <veblen>` (:cite:`1910 <veblen:1910>`) to isolate Desargues (division ring) from Pappus (commutativity).
* **:doc:`§ 29. The Harmonic Scale & Projective Abscissae (arts. 403–404) <sec_29/index>`**: Iterates harmonic addition and straightedge division to construct the rational :term:`harmonic scale <harmonische-reihe>` :math:`P_{p/q}` converging toward :math:`P_\infty`, and extends it by Dedekind–Cantor order continuity to assign every real point :math:`X \in \ell \setminus \{P_\infty\}` an intrinsic projective :term:`abscissa <abscisse>` :math:`x` without compass or ruler graduations.

Executable Verification in ``geometor.staudt``
----------------------------------------------

Every construction in this codex is symbolically verified with zero floating-point arithmetic and zero compass circles in ``geometor.staudt.throws`` (``construct_von_staudt_addition``, ``construct_von_staudt_multiplication``, ``construct_harmonic_scale``, and ``verify_golden_throw_identity`` proving :math:`\phi^2 = \phi + 1` over :math:`\mathbb{Q}(\phi)` by pure straightedge). See :doc:`Demos </demos/index>` and :doc:`Concordance </concordance/index>` for interactive explorations and cross-corpus links.
