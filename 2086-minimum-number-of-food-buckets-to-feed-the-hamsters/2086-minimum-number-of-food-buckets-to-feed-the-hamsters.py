class Solution:

  def minimumBuckets(self, hamsters: str) -> int:
    n = len(hamsters)
    # Track indices where we place buckets so we can check if `i - 1`
    # already feeds hamster `i`.
    placed = set()
    buckets = 0

    for i in range(n):
      if hamsters[i] != "H":
        continue

      # Case 1: A bucket placed at `i - 1` already reaches hamster `i`.
      if i > 0 and (i - 1) in placed:
        continue

      # Case 2: Greedily place a bucket at `i + 1` if empty, because it can
      # also feed a hamster at `i + 2`.
      if i + 1 < n and hamsters[i + 1] == ".":
        placed.add(i + 1)
        buckets += 1
      # Case 3: Otherwise, fall back to placing a bucket at `i - 1` if empty.
      elif i > 0 and hamsters[i - 1] == ".":
        placed.add(i - 1)
        buckets += 1
      # Case 4: No adjacent empty slot exists to feed hamster `i`.
      else:
        return -1

    return buckets