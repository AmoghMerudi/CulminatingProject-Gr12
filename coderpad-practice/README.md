# CoderPad practice problems

Three timed CoderPad exercises, each in the language the pad required. Every
file is runnable on its own and checks itself against the worked examples plus
a brute-force reference implementation.

| Problem | Language | File | Idea |
| --- | --- | --- | --- |
| Rotating table | Python | [`rotating_table.py`](rotating_table.py) | Three-stage DP over tray offsets |
| Simple network | Ruby | [`network_endpoint.rb`](network_endpoint.rb) | Hash of links, walk until repeat |
| Longest profit run | C++ | [`longest_profit.cpp`](longest_profit.cpp) | Longest increasing subsequence |

Run them with:

```sh
python3 rotating_table.py
ruby network_endpoint.rb
g++ -O2 -o longest_profit longest_profit.cpp && ./longest_profit
```

---

## 1. Rotating table (Python)

**The problem.** A restaurant has a round table with a rotating tray. Seats are
numbered clockwise, `0` to `seats - 1`, and the customer sits at seat
`customer`. Each seat may hold a starter (`E`), a main course (`P`), a dessert
(`D`) or nothing (`N`); the layout is the string `dishes`. The customer turns
the tray one seat at a time, in either direction, and the meal ends once they
have eaten a starter, then a main course, then a dessert — in that order.
`calculate_turns(seats, customer, dishes)` returns the minimum number of turns.

With `seats = 7`, `customer = 1`, `dishes = "ENPD"` the answer is `4`.

**The approach.** The tray's entire state is a single net offset `k`, so after
`k` turns the dish in front of the customer is `layout[(customer - k) % seats]`.
That turns the meal into three stages — reach an offset showing `E`, then one
showing `P`, then one showing `D` — where the cost of moving between two
offsets is the shorter arc around the circle, since the tray turns both ways.

A DP across those three stages, keeping the cheapest cost to reach each offset,
is the whole solution. It has to be a DP rather than a greedy walk: in the
worked example the customer turns `+1` to reach the starter, then reverses past
the origin to `-1` for the main and `-2` for the dessert, for four turns total.
Grabbing the nearest dish at each step doesn't find that.

**Details worth noting.**

- `dishes` can be shorter than `seats` (the example is 7 seats, 4 characters),
  so the layout is padded with `N`.
- Sizes are tiny — under 20 seats — so scanning every offset per stage is fine.

---

## 2. Simple network (Ruby)

**The problem.** In this network each node has at most one outgoing link, given
by two parallel arrays: `from_ids[i]` links to `to_ids[i]`. Starting at
`start_node_id` and following links, `compute(start_node_id, from_ids, to_ids)`
returns the id of the last node reached. If the walk runs into a loop, it
returns the id of the last node traversed *before* the loop closes.

**The approach.** One outgoing link per node means the network collapses to a
hash of `from -> to`, and traversal is a plain walk with a set of visited nodes.
The walk stops two ways, and the current node is the answer in both:

- there is no outgoing link, so this is a genuine endpoint; or
- the next node has already been visited, so a loop is closing and the current
  node is the last one traversed before it does.

**Details worth noting.**

- An isolated start node never enters the loop body and returns itself.
- A pure cycle like `1 -> 2 -> 3 -> 1` starting at `1` returns `3`.
- Disjoint parts of the network are irrelevant; unreachable links sit unused.
- The walk is iterative, not recursive, so a 200k-node chain has no stack depth
  problem and runs in well under the time limit.

---

## 3. Longest profit run (C++)

**The problem.** Given a vector of monthly net profits, return the length of
the longest chronologically ordered sequence of months with increasing profit.
The months may be non-adjacent. `[-1, 9, 0, 8, -5, 6, -24]` gives `3`.

**The approach.** "May be non-adjacent" makes this the longest strictly
increasing *subsequence*, not a contiguous run. Solved with patience sorting:
keep an array `tails` where `tails[k]` is the smallest value that can end an
increasing sequence of length `k + 1`. That array stays sorted, so a binary
search places each new value — it either extends the longest sequence so far
(appended to the end) or improves an existing one (overwritten in place). The
final length of `tails` is the answer, in O(n log n).

**Details worth noting.**

- `lower_bound` gives *strictly* increasing, so `[2, 2, 2]` returns `1`: a flat
  month isn't a gain. `upper_bound` would make it non-decreasing instead — the
  one line to change if a problem wants ties to count.
- Inputs top out around 1000 integers, so an O(n²) DP would also pass. The
  binary-search version costs nothing extra and is included as the reference
  implementation in the self-test.
