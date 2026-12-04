:layout: book
:canonical_id: § 7
:breadcrumb_title: § 7
:order: 9
:type: section
:excerpt: Complete quadrangles and quadrilaterals, spatial pentagons, Desargues's theorem on perspective triangles, and perspective tetrahedra (Articles 79–92).
:folios: 0051, 0052, 0053, 0054, 0055, 0056, 0057, 0058
:folio: 1847 p. 36–43
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_07-en:
.. _geometrie-sec_07-en:
.. _geometrie-sec_07:
.. _geometrie-sec-07-en:
.. _geometrie-sec-07:

§ 7. On Complete n-Gons, n-Laterals & Desargues's Theorem
=========================================================

.. rubric:: Karl Georg Christian von Staudt — *Geometrie der Lage* (Nürnberg, 1847), § 7 (pp. 36–43)

**79.** By a plane :math:`n`-gon (*ebenes nEck*) is frequently understood merely the aggregate of :math:`n` points (vertices) lying in the same plane and the :math:`n` straight lines (sides), each of which joins two consecutive vertices. One here conceives the :math:`n` points in a determinate cyclic succession, so that the first follows again upon the last, and presupposes that no three consecutive points lie in one and the same straight line.

The :math:`2n` elements of the plane :math:`n`-gon :math:`A_1 A_2 A_3 \ldots A_n` are in order: the point :math:`A_1`, the straight line :math:`A_1 A_2`, the point :math:`A_2`, the straight line :math:`A_2 A_3`, and so on. To the first element the :math:`(n + 1)^{\text{th}}`, to the second the :math:`(n + 2)^{\text{th}}`, and so on, is said to lie opposite—so that when :math:`n` is an even number a vertex lies opposite to every vertex and a side to every side, whereas in the opposite case one of two mutually opposite elements is a vertex and the other is a side.

Every straight line that joins two non-consecutive vertices of a plane :math:`n`-gon is called a diagonal of it. The two diagonals of the plane quadrangle :math:`ABCD` are common sides of the quadrangles :math:`ACBD, ACDB`.

.. list-table::
   :class: duality-columns

   * - **80.** A :term:`complete plane n-gon <vollstaendiges-viereck>` (*vollständiges ebenes nEck*) consists of :math:`n` points (vertices) lying in the same plane, no three of which lie in one and the same straight line, and the :math:`\frac{n(n - 1)}{2}` straight lines (sides), each of which joins two of the :math:`n` points with one another. At each vertex :math:`n - 1` sides intersect, whence the number of all sides is :math:`\frac{n(n - 1)}{2}`.
     - A complete plane :math:`n`-lateral (*vollständiges ebenes nSeit*) consists of :math:`n` straight lines (sides) lying in the same plane, no three of which pass through one and the same point, and the :math:`\frac{n(n - 1)}{2}` points (vertices), at each of which two of the :math:`n` straight lines intersect each other. On each side lie :math:`n - 1` vertices, whence the number of all vertices is :math:`\frac{n(n - 1)}{2}`.

**81.** When in two reciprocal theorems of plane geometry the expression :math:`n`-gon stands opposite to the same expression, it is self-evident that an :math:`n`-gon is meant which is at the same time an :math:`n`-lateral. The same is the case when the diagonals of an :math:`n`-gon are spoken of.

.. list-table::
   :class: duality-columns

   * - The four sides and the two diagonals of a quadrangle are the six sides of a :term:`complete quadrangle <vollstaendiges-viereck>`. Any two sides that do not pass through one and the same vertex are called opposite to one another.
     - The four vertices of a quadrangle and the two points in each of which a pair of opposite sides intersect are the six vertices of a complete quadrilateral. Any two vertices that do not lie on one and the same side are called opposite to one another.

**82.** If a plane system is a section of a bundle of rays, then to every :math:`n`-gon that is at the same time an :math:`n`-lateral corresponds an :math:`n`-edge that is at the same time an :math:`n`-lateral; to every complete :math:`n`-gon, a complete :math:`n`-edge; and to every complete :math:`n`-lateral, a complete :math:`n`-lateral. Whenever the vertices or the edges of an :math:`n`-lateral are spoken of, it is self-evident that in the former case a plane :math:`n`-lateral, and in the latter case an :math:`n`-lateral in a bundle of rays, is meant.

.. list-table::
   :class: duality-columns

   * - The four sides and the two diagonals (diagonal planes) of a four-edge are the six sides of a complete four-edge.
     - The four edges of a four-edge and the two straight lines in each of which a pair of opposite sides intersect are the six edges of a complete four-lateral.

**83.** By an :math:`n`-gon that is at the same time an :math:`n`-hedron is understood the aggregate of :math:`n` points (vertices), the :math:`n` straight lines (sides, edges), each of which joins two consecutive vertices, and the :math:`n` planes (faces), each of which passes through three consecutive vertices. One here conceives the :math:`n` points in a determinate cyclic succession, so that the first follows again upon the last, and presupposes that no four consecutive points lie in the same plane.

If in a hexagon that is at the same time a hexahedron each pair of opposite sides (edges) intersect each other, then the three straight lines each joining a pair of opposite vertices pass (as lines of intersection of three planes) through one and the same point, while the three straight lines in each of which a pair of opposite faces intersect lie (as joining lines of three points) in one and the same plane.

.. list-table::
   :class: duality-columns

   * - **84.** A complete :math:`n`-gon in space consists of :math:`n` points (vertices), no four of which lie in the same plane, the straight lines (edges), each of which joins two, and the planes (faces), each of which joins three of the :math:`n` points. At each vertex :math:`n - 1` edges intersect, and in each edge :math:`n - 2` faces, whence the number of all edges is :math:`\frac{n(n - 1)}{2}` and the number of all faces is :math:`\frac{n(n - 1)(n - 2)}{2 \cdot 3}`.
     - A complete :math:`n`-hedron consists of :math:`n` planes (faces), no four of which pass through one and the same point, the straight lines (edges), in each of which two, and the points (vertices), at each of which three of the :math:`n` planes intersect each other. In each face lie :math:`n - 1` edges, and on each edge :math:`n - 2` vertices, whence the number of all edges is :math:`\frac{n(n - 1)}{2}` and the number of all vertices is :math:`\frac{n(n - 1)(n - 2)}{2 \cdot 3}`.

If :math:`n = 4`, the configuration is ordinarily called a tetrahedron after the number of its faces. — In the sense of § 4, the expressions :math:`n`-gon, :math:`n`-edge, and :math:`n`-hedron are to be taken in what follows only when this is expressly noted, or when a perimeter or mantle and the like is spoken of.

.. list-table::
   :class: duality-columns

   * - **85.** The four vertices and six edges of a tetrahedron are projected from every center that lies in none of its faces by the four edges and six sides of a complete four-edge.
     - The four faces and six edges of a tetrahedron are intersected by every plane that passes through none of its vertices in the four sides and six vertices of a complete quadrilateral.

*Remark.* Where point and plane stand opposite to one another, the complete plane :math:`n`-gon stands opposite to the complete :math:`n`-lateral in the bundle of rays, and the complete plane :math:`n`-lateral stands opposite to the complete :math:`n`-edge.

.. list-table::
   :class: duality-columns

   * - **86.** The ten edges and ten faces of a complete pentagon in space are the edges and faces of five tetrahedra and at the same time (85) the edges and sides of five complete four-edges, and are therefore intersected by every plane that passes through none of the five vertices in the ten vertices and ten sides of five complete quadrilaterals and five complete quadrangles.
     - The ten edges and ten vertices of a complete pentahedron are the edges and vertices of five tetrahedra and at the same time the sides and vertices of five complete quadrilaterals, and are therefore projected from every center that lies in none of the five faces by the ten sides and ten edges of five complete four-edges and five complete four-laterals.

**87.** Two plane :math:`n`-gons are said to be related to one another when to every vertex of each is assigned a vertex of the other—which is called corresponding (homologous) to the former—and thereby also to every side of each a side of the other. The analogous statement holds for :math:`n`-laterals, :math:`n`-edges, and so on.

.. list-table::
   :class: duality-columns

   * - If two mutually related triangles lie in two planes whose line of intersection coincides with none of the six sides, yet every two homologous sides intersect each other (lie in the same plane), then the two triangles are sections of one and the same trihedron.
     - If two mutually related trihedra belong to two bundles of rays whose common ray coincides with none of the six edges, yet every two homologous edges intersect each other (have a point in common), then the two trihedra are apparent projections of one and the same triangle.
   * - **88.** If two mutually related complete plane quadrangles lie in two planes whose line of intersection passes through none of the eight vertices, and five sides of the one quadrangle intersect the homologous sides of the other, then the two quadrangles are sections of one and the same complete four-edge, whence their two remaining sides also intersect each other.
     - If two mutually related complete four-laterals belong to two bundles of rays whose common ray lies in none of the eight sides, and five edges of the one four-lateral intersect the homologous edges of the other, then the two four-laterals are apparent projections of one and the same complete plane quadrilateral, whence their two remaining edges also intersect each other.

This follows from 87 when one observes that trihedra having two edges in common are concentric, while triangles having two sides in common lie in the same plane.

**89.** Two :math:`n`-gons or :math:`n`-laterals lying in the same plane that are related to one another are called perspective to each other (in perspective position) when they are the projections (from two points :math:`M, M_1`) of one and the same third plane :math:`n`-gon or :math:`n`-lateral :math:`N`, and thus the straight lines each joining a pair of homologous vertices of those configurations all pass through one and the same point (the trace of the straight line :math:`MM_1`), while the points in each of which a pair of homologous sides intersect all lie on one and the same straight line (the trace of the plane :math:`N`).

**90.** If two mutually related triangles :math:`ABC, A_1 B_1 C_1` lie in the same plane, yet have no element in common with each other, and

.. list-table::
   :class: duality-columns

   * - the three points in each of which a pair of homologous sides intersect lie on one and the same straight line :math:`u` that is not a side of either triangle, then the triangles lie in perspective, whence also the three straight lines each joining a pair of homologous vertices intersect in one point. — For if one projects the triangle :math:`ABC` onto any other plane passing through the straight line :math:`u`, one obtains a third triangle :math:`A_2 B_2 C_2`, of which (by 87) the triangle :math:`A_1 B_1 C_1` is also a projection.
     - the three straight lines each joining a pair of homologous vertices intersect in one and the same point :math:`S` that is not a vertex of either triangle, then the triangles lie in perspective, whence also the three points in each of which a pair of homologous sides intersect lie on one straight line. — For if one projects the triangle :math:`ABC` from any point :math:`M` and the triangle :math:`A_1 B_1 C_1` from another point :math:`M_1` of the straight line :math:`MS`, one obtains two trihedra which (87) are apparent projections of one and the same third triangle :math:`A_2 B_2 C_2`.

In the above theorems, which at bottom differ from one another only in the form of their statement, there occur ten points and ten straight lines which are the traces of the ten edges and ten faces of a complete pentagon in space, and are therefore also the vertices and sides of ten pairs of perspective triangles. Instead of saying that the three points :math:`D, E, F` in which the sides :math:`AB, AC, BC` of the triangle :math:`ABC` are intersected by the homologous sides of the triangle :math:`A_1 B_1 C_1` lie on one straight line, one may also say that the three straight lines each joining a pair of homologous vertices of the triangles :math:`BB_1D, CC_1E` intersect in one point.

.. list-table::
   :class: duality-columns

   * - **91.** If two mutually related complete quadrangles lie in the same plane, and a straight line :math:`u` passing through none of their vertices is intersected by five sides of the one quadrangle at the same points in which the homologous sides of the other intersect it, then the quadrangles lie in perspective, whence also their two remaining sides intersect that straight line at one and the same point, and so on.
     - If two mutually related complete quadrilaterals lie in the same plane, and from a point :math:`S` lying in none of their sides five vertices of the one quadrilateral are projected by the same rays that project from it the homologous vertices of the other, then the quadrilaterals lie in perspective, whence also their two remaining vertices are projected from that point by one and the same ray, and so on.

These theorems may be reduced to 88 in the very same way as the preceding ones were reduced to 87.

**92.** If two tetrahedra having no element in common with each other are related to one another, and the four straight lines :math:`(p)` each joining a pair of homologous vertices pass through one and the same point that is not a vertex of either tetrahedron, then the four straight lines :math:`(q)` in each of which a pair of homologous faces intersect lie in one and the same plane that is not a face of either tetrahedron; and conversely. Two such tetrahedra are called perspective to each other.

.. list-table::
   :class: duality-columns

   * - If the straight lines :math:`(p)` pass through one and the same point that is not a vertex of either tetrahedron, then (68) each pair of homologous edges also intersect in a point that is not a vertex of either tetrahedron. Since furthermore among the six points in each of which a pair of homologous edges intersect, every three lying in one and the same face of the one tetrahedron also lie in the homologous face of the other and hence on one and the same straight line, those six points are the vertices of a complete quadrilateral whose sides are the straight lines :math:`(q)`.
     - If the straight lines :math:`(q)` lie in one and the same plane that is not a face of either tetrahedron, then (68) each pair of homologous edges also lie in the same plane that is not a face of either tetrahedron. Since furthermore among the six planes each joining a pair of homologous edges, every three passing through one and the same vertex of the one tetrahedron also pass through the homologous vertex of the other and hence through one and the same straight line, those six planes are the sides of a complete four-edge whose edges are the straight lines :math:`(p)`.

Here 15 points, 20 straight lines, and 15 planes come under consideration, which are the vertices, edges, and faces of 15 pairs of perspective tetrahedra, as well as of 6 complete pentagons and 6 complete pentahedra. The 10 vertices and 10 edges of each of these pentahedra lie in the 10 edges and 10 faces of the complete pentagon that has the five remaining ones of the 15 points as its vertices.

.. toctree::
   :hidden:

   de
   summary
   notes
