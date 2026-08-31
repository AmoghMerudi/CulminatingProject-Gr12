# Simple network -- find the endpoint node, or the last node before a loop closes.
#
# Every node has at most one outgoing link, described by two parallel arrays:
# from_ids[i] links to to_ids[i]. Starting at start_node_id and following the
# links, return the id of the final node reached. If the walk runs into a loop,
# return the id of the last node traversed before the loop closes.

def compute(start_node_id, from_ids, to_ids)
  links = {}
  from_ids.each_with_index { |from, i| links[from] = to_ids[i] }

  node = start_node_id
  seen = { node => true }
  while (nxt = links[node])
    break if seen[nxt] # the loop is closing; `node` is the last one traversed
    seen[nxt] = true
    node = nxt
  end
  node
end

if __FILE__ == $PROGRAM_NAME
  checks = [
    [[6, [4, 9, 6, 1], [9, 5, 1, 4]], 5],           # the worked example
    [[2, [1, 7, 3, 4, 2, 6, 9], [3, 3, 4, 6, 6, 9, 5]], 5], # the diagram
    [[1, [1, 2, 3], [2, 3, 1]], 3],                 # pure cycle
    [[1, [1, 2, 3, 4], [2, 3, 4, 2]], 4],           # tail feeding into a loop
    [[42, [], []], 42],                             # isolated node
    [[1, (1..200_000).to_a, (2..200_001).to_a], 200_001] # large linear network
  ]

  checks.each do |(args, expected)|
    actual = compute(*args)
    raise "expected #{expected}, got #{actual}" unless actual == expected
  end
  warn 'network_endpoint: all checks passed'
end
