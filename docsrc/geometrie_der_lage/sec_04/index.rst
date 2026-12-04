:layout: book
:canonical_id: § 4
:breadcrumb_title: § 4
:order: 6
:type: section
:excerpt: Simple polygons, polyhedral corners, von Staudt's spanning-tree proof of Euler's polyhedron formula E + F = K + 2, and Platonic classification (Articles 43–53).
:folios: 0033, 0034, 0035, 0036, 0037, 0038
:folio: 1847 p. 18–23
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_04-en:
.. _geometrie-sec_04-en:
.. _geometrie-sec_04:
.. _geometrie-sec-04-en:
.. _geometrie-sec-04:

§ 4. On n-Gons, n-Edges & Polyhedra
===================================

.. rubric:: Karl Georg Christian von Staudt — *Geometrie der Lage* (Nürnberg, 1847), § 4 (pp. 18–23)

**43.** A plane figure enclosed by straight lines (sides) is called rectilinear, and is named either an :math:`n`-gon (*nEck*) after the number :math:`n` of its vertices, or an :math:`n`-lateral (*nSeit*) after the number of its sides, of which there are just as many.

A quadrilateral that has two sides parallel to one another is called a trapezoid. A parallelogram is a quadrilateral in which each pair of opposite sides is parallel to one another, or in which two parallel strips intersect each other.

**44.** Instead of cone one prefers to say pyramid, and instead of cylinder, prism, when the mantle of the configuration is a broken surface. The mantle of an :math:`n`-sided pyramid of half-rays is composed of :math:`n` simple plane angles; the mantle of an :math:`n`-sided pyramid of rays, of :math:`n` complete plane angles; and the mantle of an :math:`n`-sided prism of rays, of :math:`n` parallel strips (sides). Ordinarily, however, such a configuration is named an :math:`n`-edge (*nKant*) after the number :math:`n` of its edges, so that a plane :math:`n`-gon is projected from every point situated outside its plane, as well as along every direction not contained in its plane, by an :math:`n`-edge.

**45.** Unbounded space is divided by three planes intersecting in one point into eight simple or four complete trihedra (three-edges). By four planes passing through its center, no three of which intersect in one and the same straight line, an ordinary bundle of rays is divided into four trihedra and three four-edges. For the fourth plane is divided by the three rays in which the first three planes intersect it into three angles, each of which divides one of the four trihedra formed by the first three planes with one another into a trihedron and a four-edge.

**46.** A solid enclosed by plane surfaces is called polyhedral (plane-faced), and is named an :math:`n`-hedron (*nFlach*) after the number :math:`n` of its faces, all of which are rectilinear figures. Along every edge of a polyhedron (plane-faced solid) two of its faces meet, while at every vertex three or more faces (forming a solid angle) and just as many edges meet.

The mantle of a pyramid having an :math:`n`-gon as its base is composed of :math:`n` triangles that have the sides of the :math:`n`-gon as their bases and a point situated outside its plane as their common apex. If a piece that is itself again a pyramid is cut off from a pyramid by a plane parallel to its base, there remains a truncated pyramid whose upper face is parallel to its base and whose lateral faces are trapezoids. An :math:`n`-sided prism of rays and a parallel space whose aspect does not contain the direction of the former configuration intersect in an :math:`n`-sided prism, whose mantle is namely composed of :math:`n` parallelograms.

**47.** If one regards any one of the four triangles that bound a tetrahedron (four-hedron) as its base, and thus the remaining ones as lateral faces, the solid appears as a three-sided pyramid. A tetrahedron is divided by a plane intersecting it either into two tetrahedra, or into a three-sided and a four-sided pyramid, or into a tetrahedron and a solid enclosed by two triangles and three quadrilaterals, or into two such pentahedra (five-hedra), according as the plane intersects one, or two, or three, or four edges of the tetrahedron. In the first three cases the section of the tetrahedron by the plane is a triangle, whereas in the fourth it is a quadrilateral. If the cutting plane is parallel to two opposite edges, the section is a parallelogram.

**48.** A parallelepiped is a solid enclosed by six parallelograms, or in which three parallel spaces whose aspects do not all three contain one and the same direction intersect one another. For each pair of three such parallel spaces intersects in a four-sided prism of rays, whose intersection with the third is a parallelepiped.

By three straight lines whose directions are not contained in one and the same aspect, and of which no two intersect each other, a parallelepiped is determined—namely one of which each of the three straight lines contains an edge, and which arises when through each pair of the three straight lines one lays two mutually parallel planes (containing the directions of both).

**49.** If every vertex of a polyhedron can be joined with every other vertex by an edge or by a broken line composed of edges, and if its surface is divided into two parts by every closed line composed of edges that does not pass more than once through one and the same point, then the number :math:`E` of vertices plus the number :math:`F` of faces is equal to the number :math:`K` of edges plus two.

For if the solid has :math:`E` vertices, then :math:`E - 1` edges—of which the first joins two vertices with each other, the second joins one of them with a third, the third joins one of the preceding three with a fourth, and so on—are sufficient to enable one to pass from any vertex to any other. Now since no closed line is contained in such a system of edges, while each of the remaining (still free) edges forms a closed line with two or more edges of the system, the remaining edges are sufficient—and also all of them are required—in order to pass across them from any one of the :math:`F` faces of the solid to any other; whence one may conclude that the number of remaining edges is :math:`F - 1`, and hence the number of all edges is :math:`E + F - 2`, and therefore :math:`E + F = K + 2`.

**50.** To the preceding theorem the following remarks may be attached.

**I.** Because at least three edges meet at every vertex, while each edge joins only two vertices, :math:`3E` is not greater than :math:`2K`. Because, furthermore, every face is bounded by at least three edges, while only two faces meet along each edge, :math:`3F` is likewise not greater than :math:`2K`. Since accordingly neither of the two numbers :math:`3E, 3F`, whose sum is :math:`= 3K + 6`, is greater than :math:`2K`, neither is smaller than :math:`K + 6`, and consequently each is greater than :math:`K`; whence one may conclude that neither can more than five edges meet at every vertex, nor can every face be bounded by more than five edges.

**II.** If :math:`m` edges meet at every vertex, then :math:`mE = 2K`, and hence

.. math::

   E : F - 2 : K = 2 : m - 2 : m.

If every face is bounded by :math:`n` edges, then :math:`nF = 2K`, and hence

.. math::

   F : E - 2 : K = 2 : n - 2 : n.

**III.** If :math:`m` edges meet at every vertex and every face is bounded by :math:`n` edges, whence :math:`EF : (E - 2)(F - 2) = 4 : (m - 2)(n - 2)` and therefore :math:`(m - 2)(n - 2) < 4`, then we must have either :math:`m = 3` and :math:`n = 3`, or :math:`m = 3` and :math:`n = 4`, or :math:`m = 4` and :math:`n = 3`, or :math:`m = 3` and :math:`n = 5`, or :math:`m = 5` and :math:`n = 3`. In the first of these cases, as readily follows from II., the solid is a tetrahedron; in the second, an 8-vertex 6-hedron (hexahedron); in the third, a 6-vertex 8-hedron (octahedron); in the fourth, a 20-vertex 12-hedron (dodecahedron); and in the fifth, a 12-vertex 20-hedron (icosahedron).

**51.** Since the line composed of the two sides of a simple plane angle is determined by any portion of it containing the vertex of the angle, one says that every broken line composed of two straight lines forms a concave and a reflex plane angle, and likewise every broken surface composed of two plane surfaces forms a concave and a reflex dihedral angle.

Of the two simple angles that two consecutive sides of a plane :math:`n`-gon or simple :math:`n`-edge or prism of rays, or two adjacent faces of a polyhedron, form with one another, one ordinarily considers either only the interior one or only the concave one, which, when it is at the same time the interior one, is called a salient (convex) angle, and in the opposite case a re-entrant angle. The adjacent angles of a salient angle shall be called positive exterior angles, while the adjacent angles of a re-entrant angle shall be called negative exterior angles.

**52.** In what follows, unless the contrary is expressly noted, by an angle is always to be understood a complete angle, and by an :math:`n`-edge (*nKant*) always an :math:`n`-edge in a bundle of rays.

All rays that touch the perimeter of a plane :math:`n`-gon at one and the same vertex fill, according as the tangency takes place on the exterior or the interior side, a positive or a negative exterior angle, whose supplementary angle is in the former case a salient and in the latter case a re-entrant angle of the figure, and contains all rays that intersect its perimeter at that vertex. In the same way, all planes that touch the mantle of an :math:`n`-edge or the surface of a polyhedron along one and the same edge (from outside or from inside) fill an exterior angle which is the supplementary angle of a (salient or re-entrant) angle of the configuration.

**53.** If the perimeter of a plane :math:`n`-gon, or the mantle of an :math:`n`-edge, or the surface of a polyhedron is intersected by no straight line in more than two points, then the configuration manifestly has solely salient angles. Conversely, as one readily convinces oneself, one may always conclude from the latter property to the former.

The perimeter of an :math:`n`-gon can be intersected by a straight line in at most :math:`n` points, and consequently, when :math:`n` is an odd number, in at most :math:`n - 1` points. If a plane :math:`n`-gon has solely salient angles, the same holds also of every pyramid having the :math:`n`-gon as its base. If a polyhedron has solely salient angles, the same holds also of every section of it, as well as of each of the two parts into which the polyhedron is divided by the cutting plane.

.. toctree::
   :hidden:

   de
   summary
   notes
