"""
LIGHT, THROUGH THE MECHANICS OF DIFFERENTIATION -- every number in light/README.md.

Python 3, standard library only. Runs in a second. Nothing is tuned.

What goes in (from the framework; see the README for where each comes from):
  - three directions with equal squares
  - the first break holds exactly half of the whole, so its edge is at 90 degrees
  - a trapped turn needs two full turns to come back, so its chances go by HALF the direction
What comes out is arithmetic. Each block prints its numbers and checks them.
"""
import math
import random

DEG = 180 / math.pi
close = lambda a, b, tol=1e-12: abs(a - b) < tol


def half_rule(t):
    """Chance by the rule of a trapped turn: sin^2 of half the direction."""
    return math.sin(t / 2) ** 2


def full_rule(t):
    """The same rule without the halving (what has no trapped turn)."""
    return math.sin(t) ** 2


# ---------------------------------------------------------------- 1. the constant
print("1. THE FRAMEWORK'S CONSTANT")
lean = math.acos(1 / math.sqrt(3))        # equal squares in three directions: 1/3 along its own axis
edge = math.pi / 2                        # the first break holds exactly half
gap = edge - lean                         # from the lean to the edge
k = half_rule(gap)                        # the constant
rest = 1 - k
print(f"   lean {lean*DEG:.4f} deg, edge {edge*DEG:.0f} deg, lean to edge {gap*DEG:.4f} deg")
print(f"   constant = {k:.10f}   rest = {rest:.10f}")
assert close(k, (1 - math.sqrt(2 / 3)) / 2) and close(rest, (1 + math.sqrt(2 / 3)) / 2)
assert close(12 * k * k - 12 * k + 1, 0)  # the two are the roots of 12x^2 - 12x + 1 = 0
print(f"   constant x rest = {k*rest:.12f}   (1/12 = {1/12:.12f})")
print(f"   rest / constant = {rest/k:.6f}   ((sqrt3 + sqrt2)^2 = {(math.sqrt(3)+math.sqrt(2))**2:.6f})")
assert close(k * rest, 1 / 12) and close(rest / k, (math.sqrt(3) + math.sqrt(2)) ** 2, 1e-9)

# ---------------------------------------------------------------- 2. one direction, two readings
print("\n2. ONE DIRECTION, READ TWO WAYS")
print(f"   with the halving (trapped turn): {half_rule(gap):.7f} and {1-half_rule(gap):.7f}")
print(f"   without it (no trapped turn):    {full_rule(gap):.7f} and {1-full_rule(gap):.7f}")
assert close(full_rule(gap), 1 / 3)
assert close(4 * k * rest, 1 / 3)

# ---------------------------------------------------------------- 3. two, three, four directions
print("\n3. EQUAL SQUARES IN n DIRECTIONS")
print("   n   lean       rest of the lean's share   lean to edge   its share")
for n in (2, 3, 4):
    ln = math.acos(1 / math.sqrt(n))
    g = math.pi / 2 - ln
    print(f"   {n}   {ln*DEG:7.4f}    {1-half_rule(ln):.7f}                  {g*DEG:7.4f}        {half_rule(g):.7f}")
assert close(1 - half_rule(math.pi / 4), math.cos(math.pi / 8) ** 2)       # n = 2: cos^2(22.5 deg)
assert close(1 - half_rule(lean), 0.5 + 1 / (2 * math.sqrt(3)))            # n = 3
three = [1 / math.sqrt(3)] * 3            # equal squares in three directions
two = [1 / math.sqrt(2), 1 / math.sqrt(2), 0.0]   # equal squares in two, none in the third
between = math.acos(sum(a * b for a, b in zip(three, two)))
print(f"   the three-direction thing and the two-direction thing are {between*DEG:.4f} deg apart;")
print(f"   the half-rule share of that is {half_rule(between):.10f}  (the constant)")
assert close(between, gap) and close(half_rule(between), k)

# ---------------------------------------------------------------- 4. two half turns joined
print("\n4. TWO HALF TURNS JOINED INTO ONE WHOLE TURN, read at the constant's direction")
both, one_each, neither = rest * rest, 2 * k * rest, k * k
print(f"   both agree {both:.7f}   one of each {one_each:.7f}   both disagree {neither:.7f}")
assert close(one_each, 1 / 6) and close(both + one_each + neither, 1)

# ---------------------------------------------------------------- 5. beside the measured number
print("\n5. BESIDE THE MEASURED NUMBER (a near-miss, stated as one)")
inv_alpha = 137.035999177                 # CODATA 2022
measured = 4 * math.pi / inv_alpha        # physics' charge squared in its natural units
print(f"   measured 4*pi*alpha = {measured:.10f}   constant = {k:.10f}")
print(f"   the constant is {100*(k/measured-1):.4f} % above;  4*pi/constant = {4*math.pi/k:.4f}  (measured {inv_alpha})")
assert 5.4e-4 < k / measured - 1 < 5.6e-4

# ---------------------------------------------------------------- 6. colour, a first try
print("\n6. COLOUR, A FIRST TRY: instances before a node coheres")
print("   depth  chance to cohere  mean instances (rule)  mean (run)   h*nu/kT if warm light")
rnd = random.Random(1)
for d in (2, 3, 5, 10):
    p = 2 / (d + 1)                       # chance to cohere at depth d, first structure
    runs, total = 200_000, 0
    for _ in range(runs):
        while rnd.random() >= p:          # each miss is an instance
            total += 1
    x = math.log((d + 1) / (d - 1))       # from matching (1-q) q^n with q = e^(-h nu / kT)
    print(f"   {d:5d}  {p:.4f}            {(d-1)/2:5.2f}                  {total/runs:5.3f}        {x:.4f}")
    assert abs(total / runs - (d - 1) / 2) < 0.03 * max(1, (d - 1) / 2)
print("   depth 1 always coheres: no instances, so no light follows it.")

print("\nAll checks passed.")
