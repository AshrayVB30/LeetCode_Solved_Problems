class Solution:

  def sortItems(
      self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
  ) -> list[int]:
    # Step 1: Give each ungrouped item (-1) its own unique group ID starting at m.
    # This ensures ungrouped items don't have to stay adjacent to one another
    # while letting us treat every item as belonging to a single group.
    next_group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = next_group_id
        next_group_id += 1

    total_groups = next_group_id

    # Step 2: Build adjacency lists and in-degrees for both the item graph
    # and the group graph.
    item_graph: list[list[int]] = [[] for _ in range(n)]
    item_indegree = [0] * n

    group_graph: list[list[int]] = [[] for _ in range(total_groups)]
    group_indegree = [0] * total_groups
    seen_group_edges: set[tuple[int, int]] = set()

    for curr in range(n):
      curr_group = group[curr]
      for prev in beforeItems[curr]:
        # Item dependency: `prev` must appear before `curr`.
        item_graph[prev].append(curr)
        item_indegree[curr] += 1

        # Group dependency: if `prev` and `curr` are in different groups,
        # `group[prev]` must appear before `group[curr]`.
        prev_group = group[prev]
        if prev_group != curr_group and (prev_group, curr_group) not in seen_group_edges:
          seen_group_edges.add((prev_group, curr_group))
          group_graph[prev_group].append(curr_group)
          group_indegree[curr_group] += 1

    # Helper for Kahn's topological sort on nodes `0 .. num_nodes - 1`.
    def topo_sort(
        num_nodes: int, adj: list[list[int]], indegree: list[int]
    ) -> list[int]:
      queue = deque([u for u in range(num_nodes) if indegree[u] == 0])
      order: list[int] = []

      while queue:
        u = queue.popleft()
        order.append(u)
        for v in adj[u]:
          indegree[v] -= 1
          if indegree[v] == 0:
            queue.append(v)

      # A valid topological ordering exists only if all nodes are visited.
      return order if len(order) == num_nodes else []

    # Step 3: Topologically sort groups first, then items.
    group_order = topo_sort(total_groups, group_graph, group_indegree)
    if not group_order:
      return []

    item_order = topo_sort(n, item_graph, item_indegree)
    if not item_order:
      return []

    # Step 4: Partition topologically sorted items by group, then emit them
    # in the topologically sorted group order.
    grouped_items: dict[int, list[int]] = defaultdict(list)
    for item in item_order:
      grouped_items[group[item]].append(item)

    result: list[int] = []
    for grp in group_order:
      result.extend(grouped_items[grp])

    return result