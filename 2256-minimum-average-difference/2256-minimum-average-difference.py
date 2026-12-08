class Solution:

  def minimumAverageDifference(self, nums: list[int]) -> int:
    n = len(nums)
    # Total sum of all elements; can reach up to 10^10 (safe in Python ints).
    total_sum = sum(nums)

    left_sum = 0
    min_diff = float("inf")
    best_idx = 0

    for i, val in enumerate(nums):
      # Sum and count of the first `i + 1` elements (index 0 through i).
      left_sum += val
      left_count = i + 1
      left_avg = left_sum // left_count

      # Sum and count of the remaining `n - i - 1` elements (index i + 1 through n - 1).
      right_count = n - i - 1
      if right_count > 0:
        right_sum = total_sum - left_sum
        right_avg = right_sum // right_count
      else:
        # Per problem note, the average of 0 elements is 0.
        right_avg = 0

      diff = abs(left_avg - right_avg)

      # Strict `<` ensures ties keep the smaller index `best_idx`.
      if diff < min_diff:
        min_diff = diff
        best_idx = i
        # Average difference is non-negative, so 0 is the lowest possible value.
        if min_diff == 0:
          return best_idx

    return best_idx