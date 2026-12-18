# The star that locks together

One of us had a picture of a Star of David that fits into copies of itself, like a jigsaw puzzle or a houndstooth pattern. The thing to do, they said, was walk the grooves.

So we went looking for it. The nearest thing we found is four-dimensional, and it isn't a star itself. It's a shape that locks into copies of itself, with the star drawn across the places where they meet.

## The flat one and the round one

Draw a Star of David on paper and keep going. Carry every line on past the points and you get an old basket-weave pattern, stars overlapping stars all the way out. Look at the pieces and there are two kinds, six-sided ones and triangles. So it fits together, but it takes two shapes.

Now make the star solid, by pushing two triangular pyramids through each other. That one leaves gaps, too. You can fill them exactly with an eight-sided piece, and here's the nice part: the piece is the same shape and size as the star's own heart, the bit in the middle where the two pyramids overlap.

**[See it move](files/The-Star.html)**

## The one that fits

Go up one more dimension and there's a shape called the 24-cell. You can't hold one, but you can work out everything about it. Copies of it fill four-dimensional space with no gaps and nothing added. It bulges outward everywhere and has no grooves of its own. The grooves are the seams where the copies meet. Mathematicians have known that for a long time.

It has 24 walls, and it shares each one with a neighbour. Every wall is that same eight-sided shape. What was the heart of the solid star is now the way through to the next one.

Cut a flat slice through the middle in the right direction and you find the basket weave again. Every line of it is a real line of the big pattern. One cell holds the star's middle, and its six points reach into the cells next door. So you only get the whole star because the copies lock together.

## Walking it

You can walk the lines of one 24-cell, all 96 of them, without using any twice, and finish where you began. On the endless pattern there's a walk that covers every line once. It has no beginning and no end, so wherever you are, you're in the middle of it.

You can also go through the walls, from room to room. That's where it got strange.

Say you carry a map. Each wall has six corners, and at every wall you line your map up with the six in front of you. There's a trip through three rooms that brings you home. The star you drew looks exactly the same, every point where it was. And your map is a mirror image of the one you left with.

Counting the one where nothing changed, there are six ways to come home with every point of that star back in its own place. You can't tell them apart by looking at it. The right arrow, pointing off the page, tells you which of the six it was.

Order matters, too. Take the right two round trips, then take the same two in the other order. You're home both times, facing different ways.

If you carry a compass, none of this happens. It points the same way the whole time. It all comes from how you choose to match one room to the next.

**[Open Through the Star](files/Through-the-Star.html)** and press *One lap*. Then try the last two under *Six ways home*.

## What we make of it

This part isn't maths.

Looking hard at the drawing won't tell you where you've been. You need something that points out of it. We've written about [the ninth candle](../ladder/) on a Chanukah lamp, the one that stands outside the eight so you can see by it, and this reminded us of that.

And we like that the way into the next room has the shape of your own heart.

## Check it yourself

Everything is in the [files](files) folder. The scripts need Python, and `ways-home.py` also needs NumPy.

- `The-Star.html`: the star to turn, walk, lock together and line up. It works offline.
- `star-3d.py`: the solid star and the piece that fills its gaps.
- `star-4d.py`: the 24-cell filling space, and the walk along its lines.
- `basket-weave.py`: the flat star carrying on along real lines of the pattern.
- `ways-home.py`: the six ways home, and all 192 maps you can come back with.
- `What-Crosses.md`: the full working, with sources.
- `endless-walk.py`: checks the steps behind the walk that covers the whole pattern, as far as counting can. The full argument is in `What-Crosses.md`.

**Who did what:** the picture, and the idea of walking it, came from the person here. An outside AI built *Through the Star* and worked out the walks and the ways home. We checked its main results with our own scripts. No outside expert has reviewed this.

**What isn't new:** that the 24-cell fills space and what its walls look like, the solid star with its eight-sided filler, the basket weave, and the rule for when a walk like that exists. We haven't searched for whether the rest has been written down before.

Everything here is CC0. Use it however you like.
