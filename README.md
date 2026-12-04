# Exploring light through the mechanics of differentiation

An exploration, not a theory of light.

We take the mechanics by which an undivided whole differentiates and ask what they say about light. Where they say something, we set it beside what physics already knows. Some of it lines up exactly. Some of it lines up only in kind. Some of it does not line up at all, and that is listed too.

Every number here is arithmetic you can rerun with `python light.py`. Every statement carries a label, so you can see what it rests on.

| Label | Meaning |
|---|---|
| **Derived** | Follows from the rules |
| **Exact** | An identity. Check it yourself |
| **Physics** | Established physics, stated as such |
| **Reading** | An interpretation. It could be wrong |
| **Open** | Not settled |

## The mechanics, in brief

The engine is one sentence: the whole cannot remain undivided.

- A break lands on a node, or on the whole. Every one of them has the same chance.
- The attempt draws a direction, with no preference. If the direction falls inside the node's range, it **coheres** and the structure grows by one node. If not, it is an **instance**: it happens, it costs the node nothing, and it changes nothing.
- When a node with reach r coheres, its child gets r/(1 + r). The whole starts at 1, so the first break holds exactly one half.

Three more things are used below.

- There are three directions. (**Derived**)
- A **trapped turn** needs two full turns to come back to itself. So its chances go by half the direction: sin² of half the angle. (**Derived**)
- A chance is a part, closed out and back: the part squared. (**Derived** for a single break. Not yet for things joined.)

The top-level README of this repository describes an earlier form of the rule, from July 2026. This note uses the rules as they stood on 3 December 2026.

## One number

The mechanics give one number without anything being chosen.

1. Three directions with equal squares put one third along a trapped turn's own axis. It leans 54.7356° from that axis.
2. The first break holds one half, so the edge of its range is at 90°.
3. From the lean to the edge is 35.2644°.
4. Read as a trapped turn reads it, by half the direction, the share of that is

**0.0917517 = (1 − √(2/3)) / 2**

It is the least by which an instance can disagree with a trapped turn. We call it the framework's constant. What is left is **0.9082483**. (**Derived**, for the first break.)

## The picture

This is the idea the note explores. It is a **Reading**.

> To actualise takes the constant. The rest of the whole becomes light. It costs the node nothing. So whatever actualises, light follows.

Light is then not a separate thing. It is the other side of every actualisation: 0.0917517 to the actualising, 0.9082483 to light.

## What lines up

| From the mechanics | Light in physics | How well |
|---|---|---|
| The edge is at 90° from the axis | Light vibrates exactly square to the way it goes | Exact, as a **Reading** of the edge |
| The edge is a ring: two directions in it, none along | Light has two polarisations, none along its way | Exact, same **Reading** |
| Light holds no trapped turn | Light comes back after one full turn. An electron's turn needs two | Exact |
| An instance happens whole or not at all | Light is given off and taken up in whole portions | Exact |
| Light is the rest of the whole, not a child of a node | Light has no charge and no opposite kind | Exact in physics. A **Reading** on our side |
| A chance is a part squared | Light adds by its parts and is seen by their square | Exact |
| Nothing happens at a node except when a break lands | Nothing outruns light | In kind |
| Whatever actualises, light follows | An accelerated charge gives off light. Everything warm glows | In kind |
| The constant, 0.0917517 | The strength of one meeting of light and a charge (4π times the fine-structure constant), 0.0917012 | 0.055% apart. A near-miss |

## Exact relations

These are identities. `light.py` checks each one.

**One direction, read two ways.** Take the constant's direction, 35.2644°. Read with the halving, as a trapped turn reads it, it gives 0.0917517 and 0.9082483. Read without the halving, as something with no trapped turn would, it gives exactly 1/3 and 2/3. In physics light has two of the three directions. In one line:

**constant × (1 − constant) = 1/12**

**Two, three and four directions.** Run the same unfolding with n directions instead of three.

| Directions | The unfolding gives | In physics |
|---|---|---|
| 2 | 0.8535534 | The best a two-state thing can do with two yes-or-no questions (0.85) |
| 3 | 0.7886751 | The best it can do with three (0.79) |
| 4 | 0.75 on paper | No scheme exists |

The limits on the right are established results [1, 2]. The mechanics also stop at three: the closure rule holds only there. (**Derived**; the match is **Exact** for two, and to the two digits the sources print for three.)

**The constant, without the edge.** The direction with equal squares in three directions and the direction with equal squares in two of them are exactly 35.2644° apart. Read as a trapped turn reads it, the share of that is the constant. So the constant is the share between a trapped turn and something with two directions. Calling that something light is a **Reading**: it rests on the fact that light has two.

**Two half turns joined.** Physics reads two half turns joined into one whole turn by multiplying the single chances. At the constant's direction that gives 0.8249150, exactly 1/6, and 0.0084184. Our own rule for things joined is **Open**.

## Colour: a first try

Light comes at every frequency. The picture has to say what makes one light differ from another. This is a first try, and it is thin.

A node at depth d coheres with chance 2/(d + 1) each time a break lands on it. Until it does, it makes instances: (d − 1)/2 of them on average. Deeper nodes make more. Depth 1 makes none.

For warm light, the number of portions at one frequency follows the same pattern of counts, and there are more of them at the red end. So deeper goes with redder: depth behaves like wavelength, not frequency.

Two cautions. The pattern itself matches automatically: anything that tries again at one fixed chance gives it. And we treated the light that follows one node as light of one frequency, which is a choice. (**Open**)

## Tried and not found

- **The measured constant.** 4π divided by the framework's constant is 136.9606. The measured value is 137.035999. That is 0.055% apart. It is a near-miss and we do not claim more.
- **A second number.** The same question, put to the later breaks of the whole, gives nothing that sits near anything measured.
- **A speed.** The speed of light has no pure value: its digits come from the metre and the second. No measured speed matches 1 − constant as a part of light's speed.
- **Depth as frequency.** We guessed that depth is frequency. It came out the other way round. See above.

## What this does not show

- It does not derive the fine-structure constant.
- Most of the exact matches follow from two ingredients: three directions, and the turn that needs two full turns. Physics has both already. The matches show that the mechanics arrive at physics' own geometry from their own start. They do not test the constant in a way that could have failed.
- It covers a single break. The rule for things joined is open.
- It owes an account of colour, of why light bends near a mass, and of why the split would be the same at every actualisation.
- The picture is a reading. It may be wrong.

## How it was worked

Predictions were written down before each run. The ones that missed were kept. Comparisons with physics were made only after the mechanics had given their answer.

## Run it

```
python light.py
```

Python 3, standard library only. Runs in a second. It prints every number above and checks each identity.

## Files

- `light.py` — every number in this note
- `README.md` — this note

## References

1. M. Hayashi, K. Iwama, H. Nishimura, R. Raymond, S. Yamashita, "(4,1)-Quantum random access coding does not exist", arXiv:quant-ph/0604061 (2006).
2. A. Ambainis, D. Leung, L. Mancinska, M. Ozols, "Quantum random access codes with shared randomness", arXiv:0810.2937 (2008).
3. Fine-structure constant, 1/α = 137.035999177: CODATA 2022 recommended value.

## Status

An exploration. It finds that the mechanics of differentiation share the geometry physics uses for light, and it finds one number that sits close to a measured one. It does not explain light. Stated as what it is.
