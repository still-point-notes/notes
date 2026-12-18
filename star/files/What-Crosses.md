# What crosses the wall?

*This comes from a longer piece of work, and a few references point to parts that aren't here.*

**You can come home to the very same star, with every point of the drawing in place, and be facing the opposite way on a second plane.** The choice that makes this possible is how you match one room to the next.

Open Through-the-Star.html. Press **One lap**, then change between **Match shared corners** and **Keep compass fixed**. The walk stays the same. The two rules answer different questions.

## 1. What you promise to keep

Picture two adjacent rooms. There are six pins in their common wall, arranged in three opposite pairs. Pick any pair. Its midpoint is halfway between the rooms’ centers. So you can find the next center just by doubling the trip from your center to that midpoint. All three pairs tell you the same thing.

A compass held parallel in the world keeps its direction. If instead you unfold a copy of the old room into the new one, requiring the six pins on your map to land back on the same six physical pins, that determines a mirror. It keeps directions along the wall and reverses the one through it. This changes the handedness of a local pattern. It does not force a person walking through flat space to turn.

That is the first missing distinction. **A point tells you where. A matching rule tells you what counts as the same thing when you get there.**

### Coordinates for the walk

Use the even-sum integer lattice D₄ for the centers. The 24 corners relative to a center are the eight signed coordinate units and all sixteen halves (±1,±1,±1,±1)/2. Neighbors are separated by a vector n with two entries ±1 and two zeros. Edges have length one.

The shared corners v have v · n = 1. Their offsets in the next room are v − n. The one linear map that matches them all is

    Rₙ(x) = x − (x · n)n.

It is a reflection because n · n = 2. The six vectors span four dimensions. Their three opposite differences span the wall directions and each pair sums to n. For a crossing from c to c+n the corresponding map on points is c+n+Rₙ(x−c). This fixes the physical wall point by point. A lab compass uses the identity on directions instead.

## 2. The drawing and the other triangle

Set u = (1,0,0,0) and v = (1,1,1,1)/2. They have length one and meet at 60 degrees. Join u, v, v−u, −u, −v, u−v in a ring. At each side a,b put a point at a+b. Join it to a and b.

All eighteen segments are actual edges of the four-dimensional tiling. The six inner ones can be traced in the cell centered at O. The twelve outer ones reach past that cell. This differs from joining alternate vertices with diagonals. Keep extending and the drawing becomes the trihexagonal or kagome pattern. In this plane the grid of multiples mu+nv has centers at both m and n even. The other three parity classes are corners. Unit segments between corners give the pattern, translated by 2u and 2v.

Take the gold triangle with corners u, v, u+v. The three rooms that meet there have centers

| Room | Center |
|---|---|
| A | (1,1,0,0) |
| B | (1,0,1,0) |
| C | (1,0,0,1) |

Both triangles have the **same center** (1,1/3,1/3,1/3). The first extends in directions (x,y,y,y). The second extends in directions (0,a,b,c) with a+b+c=0. Every direction in the first is perpendicular to every direction in the second. From the front, the whole trip through A, B and C collapses to one point.

Walk A → B → C → A. The mirrors exchange coordinate slots 2 and 3, then 3 and 4, then 4 and 2. Together they exchange 3 and 4. Every point of the first plane stays put, even at intermediate steps. The arrow from C toward B, (0,0,1,−1), turns into its negative. Two laps restore the whole frame on this route. A different route can take longer.

## 3. More than a flip

Start at O this time. The trip O → A → B → O swaps slots 2 and 3 on return. O → B → C → O swaps 3 and 4. Do both trips. Now do them in the other order. Either way you used the same walls, the same number of left and right hands and the same home. The two final arrows differ.

| Trips in order | Final direction of the original C-to-B arrow | Group |
|---|---|---|
| Stay home | C to B | L4 |
| OABO | C to A | R4 |
| OBCO | B to C | R4 |
| OCAO | A to B | R4 |
| OABO then OBCO | B to A | L4 |
| OBCO then OABO | A to C | L4 |

The letters here name directions between reference centers. Each of these six maps fixes the entire front plane on return. The last two are rotations by opposite thirds of a turn in the perpendicular plane.

These six exhaust the possibilities for a return fixing every point of the drawing under this rule. Each crossing is a signed permutation with an even number of sign changes. Fixing u and v leaves only the six permutations of the last three positions. No single marked corner of the 24-cell distinguishes all six. The last three entries of a corner repeat at least one value. The arrow has three different entries there, so it distinguishes all six. A line without an arrowhead only distinguishes three.

**The useful question is which possible histories still give different answers to the next thing you might ask.** If the only question is “which hand?”, one bit is enough. To reconstruct the six hidden possibilities needs three binary places at fixed length, assuming no other record. An oriented arrow supplies all six states geometrically. A check confined to the first plane cannot separate them, even with perfect resolution.

### What survives any trip?

All returns together give 192 different maps. Here is a short proof. For any neighboring displacements a and b with a · b = 1, go from 0 to a to b to 0. Multiplying the three mirrors gives

    R_b R_(b−a) R_a = R_(b−a).

Indeed R_(b−a) takes a to b, so conjugates R_a into R_b. Every possible wall normal s eᵢ + t eⱼ occurs as b−a by taking a=eₖ−s eᵢ and b=eₖ+t eⱼ for a spare k. Opposite normals give the same mirror. These twelve mirrors generate ordinary coordinate swaps and flips of any two signs. Thus all 24 permutations times 8 even sign choices occur. To retain every direction on an arbitrary return takes eight bits at fixed length.

A corner can only move within its family. The three families are axes, half-sign corners with even minus count and half-sign corners with odd minus count. All eight corners within any one family can be exchanged transitively by return trips. **The old three sets of eight are exactly what survives about a single corner independently of the route.** This statement concerns transported corner labels. Physical points are still distinguishable.

### What became of the old 4 by 4 board?

One cell's 96 edges split into 16 central hexagons. Each uses one opposite pair from each of the three families. Selecting four hexagons that cover the 24 corners once can be done eight ways. The old board names them L1 through L4 and R1 through R4. Each left selection shares one hexagon with each right selection. The four selections on the same side share no hexagons.

The check enumerates all covers and matches the earlier quaternion construction. Every one of the 24 wall crossings exchanges the L and R families. On our first loop tile 144 stays fixed, so L4 becomes R4. Look at the other three tiles that went with it. They tell you what changed. Here the tiles describe local directions relative to a room's own center.

## 4. Can you walk all the grooves?

Use “edge” for a segment where four rooms meet. Two rooms meet across a wall, three at a triangular face and eight at a vertex, counting interiors of each kind. Walking along an edge leaves the choice of room open. A sequence of room crossings is a different walk.

The straight continuation of any unit edge runs forever. Another choice is to walk **every grid edge exactly once**. There is no last edge on the infinite grid. There cannot even be a single starting step with only forward time. The start would need odd degree, since every subsequent visit pairs one arrival with one departure. Each vertex has degree 16. A walk indexed by all integers does work. Here is a construction with two growing ends.

1. Use one fixed selection of four hexagons, say L4, at every center in world coordinates. This is a bookkeeping convention. Do not mirror this selection when changing rooms. Every physical edge is assigned exactly once. To see why, a directed edge has displacement d equal to one of the 24 corner vectors. One selected hexagon contains d. Its two edges in that direction start in the two other corner families, one each. The actual starting point's family determines which edge you need. Points in the same family differ by a unique center translation. The checker verifies the 48 directed types for all eight selections.
2. Take the origin and all 24 neighboring centers. Their assigned edges make one connected even graph, checked directly. It has a closed walk of 600 edges. Each further band below also has a closed walk.
3. Use the centers at distances 2–4 for the next band, 5–7 after that, and so on. Consecutive bands share vertices. Cut the next circuit at a vertex it shares with the old circuit and insert the old walk intact. Start the new circuit at a different shared vertex with the band yet to come. This adds edges at both ends without changing a single old step.
4. Every edge eventually belongs to one band. Both ends keep growing. Number steps relative to a fixed step in the first circuit. The resulting two-ended walk contains each edge once. The choices of axes, starting selection and order of available edges are real choices. The geometry gives many walks.

**Why the bands are connected.** Distance of a center x in wall crossings is the greater of max |xᵢ| and (sum |xᵢ|)/2. Both are lower bounds. Moving two largest nonzero magnitudes one step toward zero lowers the maximum of those bounds by one. If just one coordinate is nonzero, decrease it and raise a zero coordinate by one. Its original magnitude was even and at least two. This proves the formula. A step outward always exists too, by increasing a largest magnitude and one other.

On the sphere of distance r>0, first get total absolute value 2r. If below that, hold one magnitude r fixed and increase two other magnitudes by one at a time until the even deficit vanishes. Then transfer one unit at a time between coordinates to fill one magnitude to r and concentrate the other r units on a second coordinate. No magnitude need exceed r. Points with two such occupied coordinates connect by moving one leg to a fresh coordinate while keeping the other fixed. Spare coordinates let either sign change by moving off an axis and back. This connects the sphere using only wall steps.

The band from r−1 to r+1 is the union of the 25-center patches around that sphere. Neighboring patches share an entire center's selection. Therefore the band is connected, and its edges are unions of edge-disjoint circuits. For an explicit join after radius t=1,4,7,… use (t+1,t,0,0), shared between the centers (t,t,0,0) and (t+1,t+1,0,0). The code gives one deterministic choice of circuits and tests the first extension. Its 40,344 edges are the assigned edges through radius four, not all edges touching that ball.

## 5. The handoff

What I would put in the bag depends on the next job. A bare answer such as “7” can survive the trip while its role changes. For two alternatives, a known identity and a reliable “larger” label are enough to answer a later “smaller” by selecting the other. If more than two assignments are possible, find a question on which the remaining assignments disagree. That is the use of the arrow.

A correction to a particular fact and a correction to the rule used for future questions require different evidence. The geometry supplies an exact example of this distinction. It makes no prediction about which rule a language model uses. See the separate correction experiment.

### Background

- [Frank Vallentin, Acta Crystallographica A 81 (2025), pp. 5–8](https://journals.iucr.org/a/issues/2025/01/00/me6307/me6307.pdf), on the D₄ Voronoi cell and its octahedral walls.
- [MathWorld, Kagome Lattice](https://mathworld.wolfram.com/KagomeLattice.html), on the flat pattern of hexagons and triangles.
- [Coxeter Tournaments, Annals of Combinatorics](https://doi.org/10.1007/s00026-026-00824-y), for background on the Weyl group of type D.

The matching rule, route construction and calculations are given here so they can be checked independently. No claim of priority or historical meaning is intended. CC0 1.0.
