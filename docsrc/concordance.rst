:navigation: header
:order: 14
:nav_title: Concordance

.. _concordance:

Cross-Corpus Concordance
========================

.. rubric:: Mapping ``geometor/staudt`` Across the GEOMETOR Digital Scriptorium & Constructive Canon

This concordance synchronizes the 15 canonical loci of ``resources/staudt/concordance.json`` across :person:`von Staudt <staudt>`'s *Geometrie der Lage* (:cite:`1847 <staudt:1847>`), *Beiträge zur Geometrie der Lage* (:cite:`1857 <staudt:1857>`), and :person:`Pasch <pasch>`'s *Vorlesungen über neuere Geometrie* (:cite:`1882 <pasch:1882>`) with ``euclid``, ``elements``, ``pappus``, ``hilbert``, ``bertrand-russell``, ``hoenen``, ``altshiller-court``, ``lemoine``, ``divine``, and ``codes``.

.. list-table:: Master Concordance Table (15 Canonical Loci)
   :header-rows: 1
   :widths: 12 22 22 20 24

   * - ID
     - Source Locus
     - Codex Section & API
     - Sister Repositories
     - Deductive & Algebraic Role
   * - ``staudt-01``
     - Staudt 1847 *Vorwort* & § 1 (arts. 1–15)
     - :ref:`Geometrie (1847) § 1 <geometrie-sec-01-en>` · ``assert_straightedge_only``
     - ``euclid`` Book I Post. 1–2; ``hilbert`` § 2 Group I; ``lemoine`` ``S = R``
     - Pure incidence foundation; complete exclusion of compass circles and metric ratios.
   * - ``staudt-02``
     - Staudt 1847 §§ 2–5 (arts. 16–53)
     - :ref:`Geometrie (1847) § 2 <geometrie-sec-02-en>` · ``construct_parallel_straightedge``
     - ``euclid`` I.27–I.31; ``pappus`` ``ideal_elements``; ``hilbert`` § 4 Group III
     - Ideal points/lines via parallel sheaves and three-dimensional :term:`reciprocity <reciprocitaet>`.
   * - ``staudt-03``
     - Staudt 1847 § 6 (arts. 66–74)
     - :ref:`Geometrie (1847) § 6 <geometrie-sec-06-en>` · ``construct_harmonic_fourth_straightedge``
     - ``pappus`` VII.129–131; ``altshiller-court`` Ch. VI; ``bertrand-russell`` 1897 § 114
     - Pure straightedge :term:`complete quadrangle <vollstaendiges-viereck>` definition of :math:`(A, B; C, D) = -1` and 3D uniqueness proof.
   * - ``staudt-04``
     - Staudt 1847 §§ 7–8 (arts. 75–98)
     - :ref:`Geometrie (1847) § 8 <geometrie-sec-08-en>` · ``verify_quadrangle_independence``
     - ``pappus`` VII.139; ``hilbert`` Kap. V (Desargues); ``bertrand-russell`` 1903 Ch. XLV
     - Harmonic preservation defines :term:`projectivity <projektivisch>`; Fundamental Theorem of Projective Geometry.
   * - ``staudt-05``
     - Staudt 1847 § 9 (arts. 103–115)
     - :ref:`Geometrie (1847) § 9 <geometrie-sec-09-en>` · ``pair_separates``
     - ``pappus`` involution lemmas; ``altshiller-court`` Ch. IX (Involution)
     - Hyperbolic vs. elliptic involutions; double points as harmonic conjugates of every pair.
   * - ``staudt-06``
     - Staudt 1847 §§ 18–19 (arts. 235–257)
     - :ref:`Geometrie (1847) § 19 <geometrie-sec-19-en>` · ``unit3_polar_conic_self_conjugate.svg``
     - ``pappus`` Pascal/Brianchon; ``hilbert`` Kap. VI; ``altshiller-court`` Poles & Polars
     - :term:`Order curve <ordnungscurve>` defined as self-conjugate locus :math:`P \in \pi(P)` of a :term:`polar system <polarsystem>`.
   * - ``staudt-07``
     - Staudt 1857 Heft 2, § 19 (arts. 256–267)
     - :ref:`Beiträge (1857) § 19 <beitraege-sec-19-en>` · ``construct_von_staudt_addition``
     - ``hilbert`` § 15 segment addition; ``codes`` projective arithmetic
     - Straightedge addition :math:`S = X + Y` fixing :math:`P_\infty` via parabolic double perspectivity.
   * - ``staudt-08``
     - Staudt 1857 Heft 2, § 20 (arts. 268–269)
     - :ref:`Beiträge (1857) § 20 <beitraege-sec-20-en>` · ``construct_von_staudt_multiplication``
     - ``pappus`` VII.139 (commutativity); ``hilbert`` §§ 15–16; ``euclid`` VI.12
     - Straightedge multiplication :math:`P = X \cdot Y` fixing :math:`P_0, P_\infty`; commutative iff Pappus holds.
   * - ``staudt-09``
     - Staudt 1857 Heft 2, § 29 (arts. 403–404)
     - :ref:`Beiträge (1857) § 29 <beitraege-sec-29-en>` · ``construct_harmonic_scale``, ``projective_abscissa``
     - ``bertrand-russell`` 1897 §§ 118–124; ``hilbert`` § 17 coordinates
     - :term:`Harmonic scale <harmonische-reihe>` (Möbius net) and intrinsic :term:`projective abscissae <abscisse>` without distance.
   * - ``staudt-10``
     - Staudt 1857 §§ 19–20 over :math:`\mathbb{Q}(\phi)`
     - :ref:`Beiträge (1857) § 19 <beitraege-sec-19-en>` · ``verify_golden_throw_identity``
     - ``divine`` golden section; ``euclid`` II.11 & VI.30; ``pappus`` :math:`\mathbb{Q}(\phi)` ranges
     - Exact straightedge verification that :math:`P_\phi \cdot P_\phi = P_\phi + P_1` on any projective carrier.
   * - ``pasch-01``
     - Pasch 1882 *Vorwort*, *Einleitung*, § 1 (pp. 1–17)
     - :ref:`Codex II Unit 1 <pasch-unit-1-en>` · ``is_between``
     - ``hilbert`` § 3 Axioms II 1–3; ``bertrand-russell`` 1903 Ch. XLVI; ``hoenen`` Cap. IV
     - Eight nuclear axioms (*Grundsätze I–VIII*) of open linear :term:`betweenness <zwischen>`.
   * - ``pasch-02``
     - Pasch 1882 § 2 *IV. Grundsatz* (p. 21) & *10. Lehrsatz* (p. 25)
     - :ref:`Codex II Unit 2 <pasch-unit-2-en>` · ``demonstrate_pasch_axiom``
     - ``hilbert`` § 3 Axiom II 4; ``hoenen`` Cap. IV; ``bertrand-russell`` 1903 § 378
     - :term:`Pasch's Planar Separation Axiom <pasch-grundsatz>`: triangle entry implies unique opposite-side exit.
   * - ``pasch-03``
     - Pasch 1882 § 2 applied to Euclid ``I.16``
     - :ref:`Codex II Unit 2 <pasch-unit-2-en>` · ``demonstrate_euclid_i16_pasch_gap``
     - ``euclid`` Book I Prop. 16; ``elements`` ``G.16``; ``hilbert`` Theorem 7
     - Closes Euclid's exterior-angle crossbar gap where spherical lines fail open betweenness.
   * - ``pasch-04``
     - Pasch 1882 § 2 applied to Euclid ``I.21``
     - :ref:`Codex II Unit 2 <pasch-unit-2-en>` · ``demonstrate_euclid_i21_pasch_gap``
     - ``euclid`` Book I Prop. 21; ``elements`` ``G.21``; ``hilbert`` § 3 Theorem 5
     - Deductive proof via :math:`\triangle AMC` that interior ray :math:`BD` must exit open side :math:`AC` at :math:`E`.
   * - ``pasch-05``
     - Pasch 1882 §§ 8–11 & § 12 (pp. 58–100)
     - :ref:`Codex II Unit 2 <pasch-unit-2-en>` · ``verify_source_witnesses``
     - ``hilbert`` §§ 1, 9–12; ``hoenen`` Cap. IV–V; ``bertrand-russell`` 1903 Ch. I
     - Intrinsic sheaf construction of ideal elements and the **Hypothetico-Deductive Manifesto** (p. 98).

Subsequent Scholarship & Mathematical Lineage
---------------------------------------------

Later studies, commentaries, and mathematical developments written after the original author's lifetime—housed here in the Concordance rather than the primary :doc:`Bibliography <bibliography/index>`:

.. _cite-pasch-1882:

* **Pasch, Moritz (1882).** (1882) — *Vorlesungen über neuere Geometrie*
  * Pasch, Moritz (1882). Vorlesungen über neuere Geometrie. Leipzig: Verlag von B. G. Teubner, 1882 (iv + 202 pp.). First axiomatization of linear betweenness (§ 1), planar triangle separation (IV. Grundsatz, §…

.. _cite-klein-1873:

* **Klein, Felix (1873).** (1873) — *Mathematische Annalen*
  * Klein, Felix (1873). „Über die sogenannte Nicht-Euklidische Geometrie (Zweiter Aufsatz).“ Mathematische Annalen 6 (1873): 112–145. Refines the order structure of harmonic nets, directly stimulating Pasch's…

.. _cite-darboux-1880:

* **Darboux, Jean-Gaston (1880).** (1880) — *Mathematische Annalen*
  * Darboux, Jean-Gaston (1880). « Sur le théorème fondamental de la géométrie projective. » Mathematische Annalen 17 (1880): 55–61. Proves over \mathbb{R} that every bijection preserving harmonic tetrads is…

.. _cite-vailati-1895:

* **Vailati, Giovanni (1895).** (1895) — *Rivista di Matematica*
  * Vailati, Giovanni (1895). « Sulle relazioni di posizione tra punti d'una linea chiusa. » Rivista di Matematica 5 (1895): 75–78, 183–185. Axiomatizes cyclical point-pair separation on closed projective lines.

.. _cite-russell-1897:

* **Russell, Bertrand (1897).** (1897) — *An Essay on the Foundations of Geometry*
  * Russell, Bertrand (1897). An Essay on the Foundations of Geometry. Cambridge: Cambridge University Press, 1897 (Chapter III, §§ 111–128). Cross-referenced with geometor/bertrand-russell.

.. _cite-hilbert-1899:

* **Hilbert, David (1899).** (1899) — *Grundlagen der Geometrie*
  * Hilbert, David (1899). Grundlagen der Geometrie. Festschrift zur Feier der Enthüllung des Gauss-Weber-Denkmals in Göttingen, Erster Theil. Leipzig: B. G. Teubner, 1899 (Axiom II 4 & Kap. III Streckenrechnung).…

.. _cite-russell-1903:

* **Russell, Bertrand (1903).** (1903) — *The Principles of Mathematics*
  * Russell, Bertrand (1903). The Principles of Mathematics, Vol. I, Part VI (Space, Chapters XLV–XLVI). Cambridge: Cambridge University Press, 1903. Cross-referenced with geometor/bertrand-russell.

.. _cite-hessenberg-1905:

* **Hessenberg, Gerhard (1905).** (1905) — *Mathematische Annalen*
  * Hessenberg, Gerhard (1905). „Beweis des Desarguesschen Satzes aus dem Pascalschen.“ Mathematische Annalen 61 (1905): 161–172. Links Pappus's Hexagon Theorem (commutativity of projective multiplication) to…

.. _cite-veblen-1910:

* **Veblen, Oswald, and John Wesley Young (1910).** (1910) — *Projective Geometry*
  * Veblen, Oswald, and John Wesley Young (1910). Projective Geometry, Vol. I (Chapter VI: Algebra of Points). Boston: Ginn and Company, 1910.

.. _cite-hoenen-1954:

* **Hoenen, Peter Hubert Jacob, S.J. (1954).** (1954) — *De Noetica Geometriae: Origine Theoriae Cognitionis*
  * Hoenen, Peter Hubert Jacob, S.J. (1954). De Noetica Geometriae: Origine Theoriae Cognitionis. Analecta Gregoriana, Vol. 63. Roma: Apud Aedes Universitatis Gregorianae, 1954. Cross-referenced with geometor/hoenen.

.. _cite-tarski-1959:

* **Tarski, Alfred (1959).** (1959) — *The Axiomatic Method*
  * Tarski, Alfred (1959). "What is Elementary Geometry?" In The Axiomatic Method, ed. L. Henkin, P. Suppes, and A. Tarski, pp. 16–29. Amsterdam: North-Holland, 1959.
