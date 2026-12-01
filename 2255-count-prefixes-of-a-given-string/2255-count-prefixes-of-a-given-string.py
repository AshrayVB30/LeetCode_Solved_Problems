class Solution:
    # Define a method that takes a list of candidate strings (`words`) and a target string (`s`),
    # and returns an integer count of how many words are prefixes of `s`.
    def countPrefixes(self, words: list[str], s: str) -> int:
        # Initialize a counter to track valid prefix matches across `words`.
        count = 0

        # Iterate through each string in `words` in order.
        # Duplicates in `words` are visited separately, so each matching occurrence is counted.
        for word in words:
            # Check if `s` begins with the exact characters in `word`.
            # If `word` is longer than `s`, `startswith` safely evaluates to False.
            if s.startswith(word):
                # Increment the match counter when `word` is a prefix of `s`.
                count += 1

        # Return the total number of words from `words` that appear as prefixes of `s`.
        return count