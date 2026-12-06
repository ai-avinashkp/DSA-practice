# Day 4 · Sliding windows

## Example 1 · Maximum Average Subarray

**Problem.** Given an integer list and a window size k with 1 <= k <= len(nums), return the largest average among all contiguous subarrays of exactly k elements.

1. **Why and when.** “Contiguous” and “exactly k” signal a fixed-size window. All candidates have the same denominator, so compare sums.
2. **Architecture and mechanics.** With [1, 12, -5, -6, 50, 3] and k = 4, the window sums are 2, 51, and 42. The first slide drops 1 and adds 50. The best average is 51 / 4 = 12.75.
3. **Time and space.** Resumming each window costs O((n - k + 1)k) time. The rolling sum costs O(n) time. Both implementations use O(1) extra space because they avoid slicing.
4. **Interview pattern.** Start by summing each candidate independently. Adjacent windows share k - 1 elements, so remove the outgoing value and add the incoming value. Initialize the best sum from the first window so negative inputs work.

```text
Baseline
For each valid start, sum the next k values.
Return the largest sum divided by k.

Sliding window
Sum the first k values and save that sum as the best.
For each remaining index right:
    Add nums[right] and subtract nums[right - k].
    Update the best sum.
Return the best sum divided by k.
```

```python
def max_average_brute(nums, k):
    best = max(
        sum(nums[start + offset] for offset in range(k))
        for start in range(len(nums) - k + 1)
    )
    return best / k


def max_average(nums, k):
    total = sum(nums[i] for i in range(k))
    best = total
    for right in range(k, len(nums)):
        total += nums[right] - nums[right - k]
        best = max(best, total)
    return best / k


# max_average([1, 12, -5, -6, 50, 3], 4) -> 12.75
# max_average([-4, -2, -7], 2) -> -3.0
```

## Example 2 · Longest Substring Without Repeating Characters

**Problem.** Given a string, return the length of its longest contiguous substring in which every character is distinct. Return 0 for an empty string. Comparisons are case-sensitive.

1. **Why and when.** “Longest contiguous” with a validity rule suggests a variable-size window. A repeated character can be removed by shrinking the left edge.
2. **Architecture and mechanics.** In "abba", the first two letters give "ab". When the second b arrives, remove a and then the earlier b before adding the new b. The remaining suffix grows to "ba". The best length is 2.
3. **Time and space.** Restarting at each index costs O(n²) expected time in the worst input case. The window takes O(n) expected time with average constant-time set operations. Each character enters once and leaves at most once. Both use O(min(n, σ)) extra space, where σ is the number of possible characters.
4. **Interview pattern.** Extend from each start until a repeat for the baseline. In the optimized version, carry the last valid window forward. Remove characters until the incoming character can be added, then record the valid length.

```text
Baseline
For each start, create an empty set.
Extend right until a character repeats or the string ends.
Track the longest distinct run and return its length.

Sliding window
Start with left = 0, best = 0, and an empty set.
For each character at right:
    While the character is already in the set:
        Remove the character at left and advance left.
    Add the new character.
    Update best with right - left + 1.
Return best.
```

```python
def longest_unique_brute(text):
    best = 0
    for left in range(len(text)):
        seen = set()
        for right in range(left, len(text)):
            char = text[right]
            if char in seen:
                break
            seen.add(char)
            best = max(best, right - left + 1)
    return best


def longest_unique(text):
    seen = set()
    left = 0
    best = 0
    for right, char in enumerate(text):
        while char in seen:
            seen.remove(text[left])
            left += 1
        seen.add(char)
        best = max(best, right - left + 1)
    return best


# longest_unique("abba") -> 2
# longest_unique("pwwkew") -> 3
```

Run `uv run --no-project python DSA/day4/sliding_window.py` from the repository root.
