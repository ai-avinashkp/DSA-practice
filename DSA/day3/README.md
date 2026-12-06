# Day 3 · Two pointers

## Example 1 · Valid Palindrome

**Problem.** Given an ASCII string, return whether its letters and digits read the same forward and backward, ignoring case. Ignore punctuation and whitespace. If no letters or digits remain, return True.

1. **Why and when.** A palindrome compares mirrored positions. Two indices let you read both ends of the original string.
2. **Architecture and mechanics.** Start at the outermost characters. In `"A b,a"`, match A with a, skip the space and comma, then meet at b.
3. **Time and space.** Both approaches take O(n) time. Building a cleaned list and its reversal uses O(n) extra space. Moving two indices uses O(1).
4. **Interview pattern.** First filter and compare with the reversal. Then skip ignored characters in place. After comparing a matching pair, only the characters between the pointers still need checking.

```text
Baseline
Keep only letters and digits and lowercase them.
Compare the cleaned list with its reversal.

Optimized
Start one pointer at each end.
While left is before right:
    Skip an ignored character from either end if present.
    Otherwise compare the lowercase characters.
    Return false on mismatch or move both pointers inward on a match.
Return true.
```

```python
def palindrome_baseline(text):
    cleaned = [char.lower() for char in text if char.isalnum()]
    return cleaned == cleaned[::-1]


def valid_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if not text[left].isalnum():
            left += 1
        elif not text[right].isalnum():
            right -= 1
        else:
            if text[left].lower() != text[right].lower():
                return False
            left += 1
            right -= 1
    return True


# valid_palindrome("A b,a") -> True
# valid_palindrome("ab") -> False
```

## Example 2 · Two Sum II

**Problem.** Given a list of integers sorted in nondecreasing order and a target, return the 1-based indices of two distinct elements that sum to the target. If several pairs match, any is valid. Return None if no pair exists.

1. **Why and when.** The input is sorted, so moving inward changes the sum in a predictable direction.
2. **Architecture and mechanics.** For `[1, 3, 4, 8]` with target 7, start with 1 + 8 = 9. Move right inward, giving 1 + 4 = 5. Move left inward, giving 3 + 4 = 7. Return (2, 3).
3. **Time and space.** Checking all pairs takes O(n²) worst-case time. Each pointer move shrinks the search range, giving O(n) worst-case time. Both use O(1) extra space.
4. **Interview pattern.** Start by checking all pairs. If the current sum is too small, the left value paired with any remaining value gives a sum at most as large, so drop it. If the sum is too large, the right value paired with any remaining value gives a sum at least as large, so drop it.

```text
Baseline
Check every pair of distinct indices.
Return the 1-based indices of the first match, or None.

Optimized
Start one pointer at each end.
While left is before right:
    Add the two values.
    On a match, return both indices plus one.
    If the sum is too small, advance left.
    If the sum is too large, retreat right.
Return None.
```

```python
def sorted_two_sum_baseline(nums, target):
    for left, value in enumerate(nums):
        for right in range(left + 1, len(nums)):
            if value + nums[right] == target:
                return left + 1, right + 1
    return None


def sorted_two_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left + 1, right + 1
        if total < target:
            left += 1
        else:
            right -= 1
    return None


# sorted_two_sum([1, 3, 4, 8], 7) -> (2, 3)
# sorted_two_sum([2, 2], 4) -> (1, 2)
```

Run `uv run --no-project python DSA/day3/two_pointers.py` from the repository root.
