:layout: book
:canonical_id: § 9
:breadcrumb_title: § 9
:order: 11
:type: section
:excerpt: Projective correspondence defined by preservation of harmonic nets, perspectivity, the Fundamental Theorem of Projective Geometry, and sense preservation (Articles 103–120).
:folios: 0064, 0065, 0066, 0067, 0068, 0069, 0070, 0071, 0072, 0073, 0074, 0075
:folio: 1847 p. 49–60
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _geometrie_der_lage-sec_09-en:
.. _geometrie-sec_09-en:
.. _geometrie-sec_09:
.. _geometrie-sec-09-en:
.. _geometrie-sec-09:
.. _geometrie-unit-3-en:

§ 9. Projective Relationship Between One-Dimensional Forms
==========================================================

.. rubric:: Karl Georg Christian von Staudt — *Geometrie der Lage* (Nürnberg, 1847), § 9 (pp. 49–60)

**103.** Two :term:`uniform fundamental forms <grundgebilde>` are called :term:`projective <projektivisch>` to one another (:math:`\barwedge`) when they are related to one another in such a way that to every :term:`harmonic form <harmonisches-gebilde>` in the one corresponds a harmonic form in the other.

If among arbitrarily many forms the second is projective to the first, and each subsequent one is projective to one of the preceding, then all are projective to one another. This theorem holds not only for uniform forms, but also, as will emerge from later definitions, for other forms; therefore, to avoid repetitions, it has been stated here immediately in full generality.

**104.** Two projective uniform forms can moreover lie in perspective. Namely, those forms are called perspective to one another—that is, projective and at the same time lying in perspective:

- :math:`\alpha`) a rectilinear form and a pencil, or a pencil of rays and a pencil of planes, when the one form is a section of the other;
- :math:`\beta`) two rectilinear forms, when they are sections of one and the same pencil of rays;
- :math:`\gamma`) two pencils of rays, when they are either projections of one and the same rectilinear form, or sections of one and the same pencil of planes, or both at once;
- :math:`\delta`) two pencils of planes, when they are projections of one and the same pencil of rays.

**105.** If in a plane one projects

.. list-table::
   :class: duality-columns

   * - a rectilinear form :math:`u` from two points :math:`S_1, S_2` onto one and the same other straight line :math:`v`, one obtains two rectilinear forms :math:`u_1, u_2` projective to one another, which lie in one and the same straight line :math:`v` and have one or two points correspondingly in common, according as the straight lines :math:`u, v, S_1 S_2` intersect in one point or in three points.
     - two rectilinear forms which are sections of one and the same pencil of rays from one and the same other point, one obtains two pencils of rays projective to one another, which are concentric and have one or two rays correspondingly in common, according as the point of intersection of the rectilinear forms does or does not lie in one and the same straight line with the two centers of the three pencils.

To the point :math:`A_1` of the form :math:`u_1` corresponds the point :math:`A_2` of the form :math:`u_2` when the rays :math:`S_1 A_1, S_2 A_2` cut the straight line :math:`u` in one and the same point :math:`A`. The three forms :math:`u, u_1, u_2` thus have the point :math:`uv` correspondingly in common, while the two forms :math:`u_1, u_2`, if the straight line :math:`v` is cut by the straight line :math:`S_1 S_2` in a point distinct from :math:`uv`, have this point as well correspondingly in common.

**106.** If two projective uniform forms have three elements correspondingly in common, then they have all their elements correspondingly in common.

It suffices here to consider two projective rectilinear forms lying in one and the same straight line. Now if the forms have the points :math:`A, B` and every point of the segment :math:`AB` correspondingly in common, then they also (103) have every point that is harmonically separated from a point of this segment by the points :math:`A, B`—namely every point of the segment :math:`B \cdot A`—correspondingly in common. If, however, the forms had no continuous succession of elements, yet more than two isolated elements correspondingly in common, then, if :math:`A, B` are two consecutive ones, one of the two segments :math:`AB, B \cdot A` would contain no self-corresponding element at all, while the other would contain at least one self-corresponding element :math:`P`; which leads to a contradiction, since in the segment :math:`AB` there is a point :math:`Q` which is harmonically separated from the point :math:`P` by the points :math:`A, B`. Two projective uniform forms can therefore, unless every element of the one is to coincide with the homologous element of the other, have at most two elements correspondingly in common.

**107.** If a rectilinear form and a pencil, or a pencil of rays and a pencil of planes, are projective to one another, and three elements of the one form lie in the elements corresponding to them in the other (so that the one form has three elements correspondingly in common with a section of the other), then (106) the one form is a section of the other.

.. list-table::
   :class: duality-columns

   * - **108.** If two projective rectilinear forms :math:`u, u_1`, which lie in the same plane but not in one and the same straight line, have their point of intersection :math:`A` correspondingly in common, then they are sections of one and the same pencil of rays. — Let :math:`S` be the point of intersection of two straight lines :math:`BB_1, CC_1`, each of which joins a point of the form :math:`u` with the homologous point of the form :math:`u_1`. Since (103) the pencil of rays which projects the rectilinear form :math:`u_1` from the point :math:`S` is also projective to the rectilinear form :math:`u`, and three points :math:`A, B, C` of this form lie in the homologous rays of the pencil, the theorem follows from 107.
     - If two projective pencils of rays :math:`S, S_1`, which lie in the same plane but are not concentric, have the ray :math:`a` joining their centers correspondingly in common, then they are projections of one and the same rectilinear form. — Join the point of intersection :math:`bb_1` of two homologous rays with the point of intersection :math:`cc_1` of two other homologous rays by a straight line. Since (103) the section :math:`u` of the pencil :math:`S_1` by that straight line is also projective to the pencil :math:`S`, and three rays :math:`a, b, c` of this pencil pass through the points corresponding to them in the rectilinear form :math:`u`, the theorem follows from 107.
   * - If two projective pencils of rays which are concentric, but lie in two planes, have the line of intersection of these planes correspondingly in common, then they are sections of one and the same pencil of planes.
     - If two projective pencils of planes whose axes intersect have the plane determined by these lines correspondingly in common, then they are projections of one and the same pencil of rays.
   * - **109.** If two projective rectilinear forms lie in the same plane, but not in one and the same straight line, and of the straight lines each joining a pair of homologous points any three intersect in one point, then the two rectilinear forms are sections of one and the same pencil of rays. Therefore, if two intersecting rectilinear forms are projective without lying in perspective, no three of the straight lines each joining a pair of homologous points intersect in one point.
     - If two projective pencils of rays lie in the same plane, but are not concentric, and of the points in each of which a pair of homologous rays intersect any three lie in one straight line, then the two pencils are projections of one and the same rectilinear form. Therefore, if two non-concentric pencils of rays lying in the same plane are projective without lying in perspective, no three of the points in each of which a pair of homologous rays intersect lie in one straight line.

The proofs of these theorems, to which correspond two theorems from the geometry of the bundle of rays, agree completely with the preceding ones.

**110.** If one wishes to relate two uniform fundamental forms projectively to one another, one may choose arbitrarily for three elements of the one three elements of the other which are to correspond to them, whereby, however, to every element of the one form an element in the other is then assigned.

**I.** If two intersecting rectilinear forms :math:`u, u_1` are to be related projectively to one another so that they have their point of intersection :math:`A` correspondingly in common and to the points :math:`B, C` of the one correspond the points :math:`B_1, C_1` of the other, then (108) the one must be a projection of the other from the point in which the straight lines :math:`BB_1, CC_1` intersect.

**II.** If two rectilinear forms :math:`u, u_2` which do not lie in one and the same straight line are to be related projectively to one another so that to the points :math:`A, B, C` of the former correspond the points :math:`A_2, B_2, C_2` of the latter, then from a point :math:`S` lying outside both forms, yet in one and the same straight line with two points :math:`A, A_2` that are to correspond to one another, project the form :math:`u_2` onto a straight line :math:`u_1` which cuts the straight line :math:`u` at the point :math:`A` and the straight line :math:`u_2` at any point distinct from :math:`A_2`. Since the rectilinear forms :math:`u_1, u_2` are now projectively related to one another, this case is reduced to the preceding one, namely to relating the forms :math:`u, u_1` projectively to one another so that to the points :math:`A, B, C` of the former correspond the points :math:`A, B_1, C_1` of the latter, which are the projections of the points :math:`A_2, B_2, C_2`. If the three straight lines :math:`AA_2, BB_2, CC_2` pass through one and the same point :math:`M`, then (109) :math:`u` must be a projection of :math:`u_2` from the point :math:`M`.

**III.** If two rectilinear forms :math:`u, u_3` lying in one and the same straight line are to be related projectively to one another so that to the points :math:`A, B, C` of the former correspond the points :math:`A_3, B_3, C_3` of the latter, one need only, in order to reduce this case to II, project the form :math:`u_3` onto any other straight line :math:`u_2`. Should :math:`A` happen to be identical with :math:`A_3`, one can reduce this case immediately to I by laying the line of projection through the point :math:`A`.

**IV.** The cases in which a rectilinear form and a pencil, or two pencils, are to be related projectively to one another so that three specified elements of the one form correspond to three specified elements of the other can be reduced to those already considered, since for every pencil its section by a straight line may be substituted.

.. list-table::
   :class: duality-columns

   * - **111.** Two projective rectilinear forms :math:`u, u_1`, which lie in one and the same straight line and have a point :math:`A` correspondingly in common, can be regarded as projections of one and the same third rectilinear form. Namely, if one projects the rectilinear form :math:`u` from any point :math:`M` and the rectilinear form :math:`u_1` from another point :math:`M_1` of the straight line :math:`MA`, one obtains two pencils of rays projective to one another which have the ray :math:`MM_1` correspondingly in common and hence (108) are projections of one and the same third form :math:`u_2`.
     - Two projective concentric pencils of rays :math:`S, S_1`, which lie in the same plane and have a ray :math:`a` correspondingly in common, can be regarded as projections of two rectilinear forms which are sections of one and the same third pencil. Namely, if the pencil :math:`S` is cut by any straight line :math:`v` and the pencil :math:`S_1` by another straight line :math:`v_1` passing through the point :math:`av`, one obtains two rectilinear forms projective to one another which have the point :math:`vv_1` correspondingly in common and hence are sections of one and the same pencil of rays.

If the straight line :math:`u_2`, which is cut by every two homologous rays :math:`MB, M_1 B_1` of the pencils :math:`M, M_1` in one and the same point, does not pass through the point :math:`A`, then the forms :math:`u, u_1` have yet another point correspondingly in common. Thus, if two rectilinear forms situated in one and the same straight line (or two concentric pencils of rays lying in the same plane, or two pencils of planes having a common axis) are to be related projectively to one another so that they have only one element :math:`A`, which is given, correspondingly in common, then one may choose arbitrarily only for one further element :math:`B` of the one form the homologous element :math:`B_1` of the other.

In 104 it was not yet taken into account that projective rectilinear forms can lie in one and the same straight line. Two such forms are said to lie in perspective when at least one element of the one coincides with the homologous element of the other. Likewise, two pencils of rays which are concentric and at the same time lie in the same plane, as well as two pencils of planes having a common axis, are said to lie in perspective when they have at least one element correspondingly in common.

**112.** From 110 it follows that two projective rectilinear forms, even when they are not sections of one and the same pencil of rays, can nevertheless be regarded as the first and last of three or four rectilinear forms of which each succeeding one is a projection of the preceding from a point. Hereby not only is the expression “projective” explained, but it is at the same time proved that to every continuous succession of elements in the one of two uniform forms projective to one another corresponds a continuous succession of elements in the other.

If in two uniform forms :math:`u, u_1` projective to one another two homologous elements move so that they always remain homologous elements, then as the one element describes the form :math:`u`, the other must describe the form :math:`u_1`. If :math:`u, u_1` are two rectilinear forms lying in one and the same straight line, or two concentric pencils of rays lying moreover in the same plane, or two pencils of planes having a common axis, they shall be called concordantly projective or oppositely projective, according as two moving homologous elements move in one and the same sense or in the opposite sense. In the latter case the forms evidently have two elements correspondingly in common by which every two homologous elements are separated. If a portion :math:`AB` (a segment :math:`AB` or an angle :math:`AB`) of the form :math:`u` lies in the corresponding portion :math:`A_1 B_1` of the form :math:`u_1`, without either of the two elements :math:`A, B` coinciding with the element corresponding to it, one can likewise conclude that the forms have two elements correspondingly in common, of which the one lies in the portion :math:`AB` and the other in the portion :math:`A_1 \cdot B_1` which corresponds to the portion :math:`A \cdot B`.

**113.** If one triangle is inscribed in another, then there exist infinitely many triangles each of which is inscribed in the latter and at the same time circumscribed about the former.

For if one relates (110) the three rectilinear forms having the sides of the latter triangle as carriers projectively to one another so that they are cut by each side of the former triangle in homologous points, then every three other homologous points are the vertices of a triangle which is inscribed in the latter and at the same time (108) circumscribed about the former.

.. list-table::
   :class: duality-columns

   * - **114.** If the :math:`n` vertices of a plane :math:`n`-gon move in fixed straight lines which all pass through one and the same point :math:`S`, while :math:`n - 1` sides of it turn about fixed points, then (108) the remaining side also turns about a fixed point. For the :math:`n` vertices of the :math:`n`-gon are homologous points of :math:`n` rectilinear forms projective to one another which all have the point :math:`S` correspondingly in common. — Two non-consecutive vertices may also move in one straight line. If, however, they move in two straight lines, then the diagonal joining them also turns about a fixed point.
     - If in a plane the :math:`n` sides of an :math:`n`-gon turn about fixed points which all lie in one and the same straight line :math:`u`, while :math:`n - 1` vertices move in fixed straight lines, then the remaining vertex also moves in a fixed straight line. For the sides of the :math:`n`-gon are homologous rays of :math:`n` pencils of rays projective to one another which all have the ray :math:`u` correspondingly in common. — Two non-consecutive sides may also turn about one point. If, however, they turn about two points, then their point of intersection also moves in a fixed straight line.

A special case of the theorem on the right hand is:

If the directions of the four sides of a plane quadrangle are given, and three vertices lie in given proper straight lines, none of which has the same direction as either of the two sides whose point of intersection it contains, then the fourth vertex of the quadrangle also lies in a given straight line.

**115.** If two projective rectilinear forms :math:`u, u_1` do not lie in the same plane, then the straight lines (:math:`V`), each of which joins a pair of homologous points, fill out a closed ruled surface :math:`R`, which is also filled out by another family :math:`U` of straight lines.

Every straight line of the one family intersects every straight line of the other family, whereas among the straight lines belonging to one and the same family no two intersect.

.. list-table::
   :class: duality-columns

   * - Every point lying in a straight line of the one family lies also in a straight line of the other family.
     - Every plane passing through a straight line of the one family passes also through a straight line of the other family.

Let :math:`v, v_1, v_2` be three straight lines of the family :math:`V`. If one now projects the rectilinear forms :math:`u, u_1` from an axis :math:`u_2` which intersects the three straight lines :math:`v, v_1, v_2`, one obtains two pencils of planes projective to one another which have the three planes :math:`u_2 v, u_2 v_1, u_2 v_2` and consequently (106) all their elements correspondingly in common; hence every straight line of the family :math:`V`, because the homologous points which it joins lie in the same plane with the straight line :math:`u_2`, intersects this straight line, and conversely every straight line which intersects the three straight lines :math:`u, u_1, u_2` belongs to the family :math:`V`, so that every point of the straight line :math:`u_2` lies in a straight line of this family. What has just been said of the straight line :math:`u_2`, however, holds for every straight line which intersects any three straight lines of the family :math:`V` (and belongs to the family :math:`U`).

Two projective pencils of planes :math:`u, u_1` whose axes :math:`u, u_1` do not lie in the same plane likewise generate a ruled surface of the above kind. Namely, every straight line in which a pair of homologous planes of the pencils intersect also joins a pair of homologous points of the rectilinear forms :math:`u, u_1`, of which the former is a section of the pencil :math:`u_1` by the straight line :math:`u` and the latter is a section of the pencil :math:`u` by the straight line :math:`u_1`.

Instead of starting from two forms projective to one another, one may also assume three straight lines :math:`u, u_1, u_2` of which no two lie in the same plane. By every straight line :math:`v` which intersects the three assumed straight lines, three planes :math:`vu, vu_1, vu_2` and three points :math:`vu, vu_1, vu_2` are determined. If one now calls every six such elements corresponding to one another, one has related the three pencils of planes :math:`u, u_1, u_2` and the three rectilinear forms :math:`u, u_1, u_2` projectively to one another.

**116.** When two forms :math:`G, G_1`, each of which consists say only of isolated elements, are called projective, this means nothing other than that two fundamental forms can be related projectively to one another so that to the form :math:`G` in the one corresponds the form :math:`G_1` in the other. If therefore :math:`ABCD \barwedge abcd`, then also :math:`BCDA \barwedge bcda`, :math:`ACDB \barwedge acdb`, etc.

Two uniform forms each of which consists of three elements are (110) always projective to one another. The statement, however, that two uniform forms :math:`ABCDE\ldots`, :math:`abcde\ldots`, each of which consists of :math:`n` elements, are projective to one another, takes the place—since by the one form and three elements of the other the remaining elements of the other are also determined—of :math:`n - 3` statements independent of one another, in each of which namely only four elements of the one form and four elements of the other come into consideration. For example, if

.. math::

   \begin{aligned}
   \text{1) } & ABCD \barwedge abcd \\
   \text{and 2) } & ACDE \barwedge acde \\
   \text{then also } & ABCDE \barwedge abcde \\
   \text{hence also } & ABDE \barwedge abde \\
   & BCDE \barwedge bcde \\
   & \text{etc.} \\
   \text{If further 3) } & CDEF \barwedge cdef \\
   \text{then also } & ABCDEF \barwedge abcdef \\
   & ADEF \barwedge adef \\
   & \text{etc.}
   \end{aligned}

**117.** All harmonic forms are (by 110 and 103) projective to one another. And if the one of two uniform forms projective to one another, each of which consists of four elements, is harmonic, then the other is also harmonic.

**118.** If the one of two uniform forms :math:`ABCD, CBAD` projective to one another, each of which consists of four elements, arises from the other by the interchange of two elements, then these are harmonically separated by the remaining two.

Let :math:`ABCD` be a rectilinear form and :math:`HKFD` its projection onto another straight line passing through the point :math:`D` from a point :math:`G`. Now if :math:`CBAD \barwedge ABCD` and consequently also :math:`CBAD \barwedge HKFD`, then (108) the straight lines :math:`CH, BK, AF` intersect in one and the same point, from which (93) the theorem follows. It is further remarked that (116) the statements :math:`ABCD \barwedge CBAD`, :math:`ACBD \barwedge CABD`, :math:`BDAC \barwedge BDCA`, etc. all agree with one another.

**119.** Every uniform form :math:`ABCD` consisting of four elements is, when two of them as well as the remaining two are interchanged with one another, projective to this its permutation.

Let :math:`ABCD` be a rectilinear form, :math:`EFGD` its projection onto another straight line passing through the point :math:`D` from a point :math:`M`, and :math:`N` the point of intersection of the straight lines :math:`MC, AF`; then of the four forms :math:`ABCD, EFGD, MNGC, BADC`, the second is a projection of the first from the point :math:`M`, the third is a projection of the second from the point :math:`A`, and the fourth is a projection of the third from the point :math:`F`, hence :math:`ABCD \barwedge BADC`. In the same way it is proved that :math:`ABCD \barwedge CDAB \barwedge DCBA` (or :math:`ACBD \barwedge CADB` and :math:`ADBC \barwedge DACB`).

Thus if :math:`abcd \barwedge ABCD`, then also :math:`abcd \barwedge BADC \barwedge CDAB \barwedge DCBA`.

**120.** If two projective uniform forms :math:`MNAB`, :math:`MNA_1B_1`, each of which consists of four elements, have two elements correspondingly in common, and of the four remaining elements two which neither correspond to one another nor belong to one and the same of the two forms are interchanged with one another, then there again arise two projective forms :math:`MNAA_1, MNBB_1`.

Let :math:`MNAB, MNA_1B_1` be two projective rectilinear forms; then the two pencils of rays, of which the one projects the rectilinear form :math:`MNAB` from a point :math:`S` and the other projects the rectilinear form :math:`MNA_1B_1` from another point :math:`S_1` of the straight line :math:`MS`, are projections of one and the same third rectilinear form :math:`M_2NA_2B_2`. Observing now that the forms :math:`MNAA_1, MNBB_1` are projections of the form :math:`MM_2SS_1` from the points :math:`A_2, B_2`, the theorem follows.

If the points :math:`A, A_1` lie in the segment :math:`MN`, while the points :math:`B, B_1` lie in the segment :math:`M\cdot N`, then, if in the former segment the point :math:`A_1` follows the point :math:`A`, in the latter the point :math:`B_1` must follow the point :math:`B`—or, what is the same thing, in the segment :math:`N\cdot M` the point :math:`B` must follow the point :math:`B_1`. Then :math:`MANB, MA_1NB_1` are homologous forms of two concordantly perspective fundamental forms, whereas :math:`MAA_1N, MBB_1N` are homologous forms of two oppositely perspective fundamental forms.

.. toctree::
   :hidden:

   de
   summary
   notes
