:layout: book
:canonical_id: § 29 (Notes)
:breadcrumb_title: Notes
:order: 3
:type: notes
:excerpt: Construction of the rational harmonic scale P_{p/q} by iterated quadrangle additions and intrinsic real projective abscissae without metric distance (Articles 403–404).
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _beitraege-sec_29-notes:

Critical Notes: § 29. On Abscissae
==================================

.. rubric:: Scholarly Commentary — The Harmonic Scale & Projective Abscissae — *Beiträge zur Geometrie der Lage, Zweites Heft* (Nürnberg, 1857), § 29 (arts. 403–404)

* **Exact Projective Abscissa Formula in ``geometor.staudt``**: Relative to finite gauge points :math:`P_0, P_1, P_\infty` on :math:`\ell`, ``projective_abscissa(P0, P1, Pinf, X)`` evaluates the exact invariant :math:`(X, P_1; P_0, P_\infty)`. For instance, on :math:`P_0 = (0, 0)`, :math:`P_1 = (1, 0)`, :math:`P_\infty = (8, 0)`, a point :math:`P_k` of projective abscissa :math:`k` has exact rational Cartesian coordinate:

  .. math::

     x(P_k) = \frac{8k}{k + 7},

  so :math:`P_1 = (1, 0)`, :math:`P_2 = \left(\frac{16}{9}, 0\right)`, :math:`P_3 = \left(\frac{12}{5}, 0\right)`, :math:`P_5 = \left(\frac{10}{3}, 0\right)`, and :math:`P_6 = \left(\frac{48}{13}, 0\right)`—matching ``construct_von_staudt_addition`` (:math:`P_2 + P_3 = P_5`) and ``construct_von_staudt_multiplication`` (:math:`P_2 \cdot P_3 = P_6`) identically!
* **The Golden Throw Identity over** :math:`\mathbb{Q}(\phi)` (**``geometor/divine`` Bridge**): In ``verify_golden_throw_identity``, placing the golden abscissa :math:`\phi = \frac{1 + \sqrt{5}}{2}` at :math:`P_\phi = \left(\frac{4 + 28\sqrt{5}}{55}, 0\right)` on the horizon-8 carrier and executing **both** von Staudt's straightedge product :math:`P_\phi \cdot P_\phi` and straightedge sum :math:`P_\phi + P_1` produces the exact same symbolic point :math:`\left(\frac{92 + 28\sqrt{5}}{71}, 0\right)` of abscissa :math:`\phi^2 = \phi + 1 = \frac{3 + \sqrt{5}}{2}`, while its Galois conjugate :math:`\hat{\phi} = 1 - \phi` satisfies :math:`P_\phi + P_{\hat{\phi}} = P_1` (trace :math:`1`) and :math:`P_\phi \cdot P_{\hat{\phi}} = P_{-1}` (norm :math:`-1`).

Primary witness: Karl Georg Christian von Staudt, *Beiträge zur Geometrie der Lage, Zweites Heft* (Nürnberg: Verlag der Friedr. Korn'schen Buchhandlung, 1857; ``resources/staudt/sources/staudt_1857_beitraege_wuerfe_de.txt``).

.. container:: provenance-colophon

   **Archival Provenance:** Folio ``§ 29`` (p. 255) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/staudt/tree/main/resources/staudt/sources>`_ · `Edit this unit <https://github.com/geometor/staudt/tree/main/docsrc/beitraege_1857/sec_29>`_.
