# Day 2 · Sets and frequency dictionaries

## Example 1 · Contains Duplicate

**Problem.** Given a list of integers, return True if any value appears at two distinct indices. Return False otherwise. An empty list returns False.

### 1. Why and when

Use a set when the question is whether a value has appeared before. A set stores one entry per distinct value.

### 2. Architecture and mechanics

Python hashes each integer to locate a slot in a hash table. With [4, 1, 4], the set starts empty, becomes {4}, then {4, 1}. The last 4 is already present.

### 3. Time and space

The baseline compares pairs in O(n²) worst-case time and uses O(1) extra space. The set scan takes O(n) expected time and O(k) extra space, where k is the number of distinct values stored and can reach n.

### 4. Interview walkthrough

The pair scan asks the same membership question repeatedly. Maintain the invariant that the set holds exactly the values from earlier positions. Check membership before inserting so every match comes from a distinct index.

```text
Baseline
For each index i, compare nums[i] with each value after it.
If any pair matches, return true.
Return false after all comparisons.

Optimized
Start with an empty set.
For each value, return true if it is already in the set.
Otherwise insert the value and continue.
Return false after the scan.
```

```python
def contains_duplicate_brute(nums):
    for i, value in enumerate(nums):
        for j in range(i + 1, len(nums)):
            if value == nums[j]:
                return True
    return False


def contains_duplicate(nums):
    seen = set()
    for value in nums:
        if value in seen:
            return True
        seen.add(value)
    return False


# Example run
# contains_duplicate_brute([4, 1, 4]) -> True
# contains_duplicate([4, 1, 4]) -> True
# contains_duplicate([4, 1, 5]) -> False
```

## Example 2 · Valid Anagram

**Problem.** Given two strings, return True if rearranging the characters of the first can produce the second. Compare characters exactly, including case and whitespace. Two empty strings are anagrams.

### 1. Why and when

Use a frequency dictionary when the question depends on how many times each value appears. Both "aab" and "abb" contain the same distinct letters, with different counts.

### 2. Architecture and mechanics

A dictionary uses each character as a hash key and stores its remaining count. For "aab" and "aba", start at {a: 2, b: 1}. Consuming a, b, a leaves counts {a: 0, b: 0}.

### 3. Time and space

For two strings of length n, sorting takes O(n log n) worst-case time and O(n) extra space in Python. Counting takes O(n) expected time and O(k) extra space for k distinct characters in the first string. A fixed alphabet bounds k. The optimized version rejects unequal lengths before building the dictionary.

### 4. Interview walkthrough

A first approach sorts both strings to put equal characters in the same order. To skip sorting, reserve one count per occurrence in the first string and consume one per occurrence in the second. With equal lengths, consuming every character without a shortage uses all reserved counts.

```text
Baseline
Sort the characters of both strings and compare the results.

Optimized
Return false if the lengths differ.
Count the characters in the first string.
For each character in the second string:
    Return false if its remaining count is zero or missing.
    Otherwise subtract one from its count.
Return true.
```

```python
def is_anagram_sort(left, right):
    return sorted(left) == sorted(right)


def is_anagram(left, right):
    if len(left) != len(right):
        return False

    counts = {}
    for char in left:
        counts[char] = counts.get(char, 0) + 1

    for char in right:
        remaining = counts.get(char, 0)
        if remaining == 0:
            return False
        counts[char] = remaining - 1
    return True


# Example run
# is_anagram_sort("aab", "aba") -> True
# is_anagram("aab", "aba") -> True
# is_anagram("aab", "abb") -> False
```

Run `uv run --no-project python DSA/day2/hashing.py` from the repository root. The script checks normal cases, empty inputs, and repeated values.
