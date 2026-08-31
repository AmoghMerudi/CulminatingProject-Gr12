"""
Rotating table -- minimum number of tray rotations to finish a meal.

A round table has `seats` seats numbered clockwise. The customer sits at seat
`customer`. Each seat may hold a starter (E), main course (P), dessert (D) or
nothing (N), given by `dishes` (padded with N if shorter than `seats`). The
tray turns one seat at a time in either direction; the meal ends once the
customer has eaten E, then P, then D, in that order. Return the minimum total
number of turns.
"""

import sys


def calculate_turns(seats, customer, dishes):
    # Pad / trim the layout so that layout[i] is what sits in front of seat i
    layout = (dishes + "N" * seats)[:seats]
    customer %= seats

    # After a net offset k, the dish in front of the customer is
    # layout[(customer - k) % seats]
    def dish_at(k):
        return layout[(customer - k) % seats]

    # Turning is one seat at a time in either direction, so moving between two
    # offsets costs the shorter way around the circle
    def cost(a, b):
        d = (b - a) % seats
        return min(d, seats - d)

    # Three stages (E, then P, then D) over at most 19 offsets, so the
    # brute-force minimum over all candidate offsets is instant
    best = {0: 0}  # offset -> cheapest number of turns to reach it
    for course in "EPD":
        nxt = {}
        for k in range(seats):
            if dish_at(k) != course:
                continue
            nxt[k] = min(c + cost(prev, k) for prev, c in best.items())
        if not nxt:  # course missing from the table
            return -1
        best = nxt

    return min(best.values())


def _brute(seats, customer, dishes):
    """Reference implementation: BFS over one-seat turns."""
    from collections import deque

    layout = (dishes + "N" * seats)[:seats]
    c = customer % seats

    def advance(off, stage):
        if stage < 3 and layout[(c - off) % seats] == "EPD"[stage]:
            return stage + 1
        return stage

    start_stage = advance(0, 0)
    queue = deque([(0, start_stage, 0)])
    seen = {(0, start_stage)}
    while queue:
        off, stage, turns = queue.popleft()
        if stage == 3:
            return turns
        for step in (1, -1):
            no = (off + step) % seats
            ns = advance(no, stage)
            if (no, ns) not in seen:
                seen.add((no, ns))
                queue.append((no, ns, turns + 1))
    return -1


def _self_test():
    import random

    assert calculate_turns(7, 1, "ENPD") == 4  # the worked example

    random.seed(0)
    for _ in range(20000):
        seats = random.randint(1, 19)
        customer = random.randrange(seats)
        n = random.randint(0, min(19, seats))
        dishes = "".join(random.choice("EPDN") for _ in range(n))
        assert calculate_turns(seats, customer, dishes) == _brute(seats, customer, dishes)
    print("rotating_table: all checks passed", file=sys.stderr)


if __name__ == "__main__":
    _self_test()
