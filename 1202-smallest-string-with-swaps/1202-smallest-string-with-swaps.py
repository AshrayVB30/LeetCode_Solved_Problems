class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
    n = len(s)

    # Initialize Union-Find (DSU) structures: each index starts as its own parent.
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
      # Path compression: attach x directly to the root of its component
      # so future lookups are nearly O(1).
      if parent[x] != x:
        parent[x] = find(parent[x])
      return parent[x]

    def union(a: int, b: int) -> None:
      root_a, root_b = find(a), find(b)
      if root_a == root_b:
        return  # Already in the same connected component

      # Union by rank: attach the shorter tree under the taller tree
      # to keep tree height small.
      if rank[root_a] < rank[root_b]:
        parent[root_a] = root_b
      elif rank[root_a] > rank[root_b]:
        parent[root_b] = root_a
      else:
        parent[root_b] = root_a
        rank[root_a] += 1

    # Merge all swappable index pairs into connected components.
    for a, b in pairs:
      union(a, b)

    # Group indices (already in ascending order) and their characters by component root.
    component_indices: dict[int, list[int]] = defaultdict(list)
    component_chars: dict[int, list[str]] = defaultdict(list)

    for i in range(n):
      root = find(i)
      component_indices[root].append(i)
      component_chars[root].append(s[i])

    # Build the result by sorting characters within each component and placing them
    # at that component's sorted indices.
    result = list(s)
    for root, idxs in component_indices.items():
      chars = sorted(component_chars[root])
      for idx, ch in zip(idxs, chars):
        result[idx] = ch

    return "".join(result)