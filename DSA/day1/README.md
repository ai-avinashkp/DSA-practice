# Day 1 · Lists, Big-O, and Two Sum

## 1. Why and when

A Python list keeps values in order and gives you direct access by index. Think list when a problem says “return indices,” “scan in input order,” or “compare neighbors.” Think dictionary when each step asks “have I already seen this value, and where?”

## 2. Architecture and mechanics

```text
index       0   1   2   3
list       [8,  1,  6,  3]
seen       {8: 0, 1: 1}   # after the first two values
next        6 needs 9 - 6 = 3
```

A Python list uses a resizable array of references. The index identifies a slot directly. A dictionary hashes a key to locate an entry and stores the index as its value.

## 3. Time and space trade-offs

Big-O describes how work or extra memory grows as input size n grows. List indexing is O(1), a full scan is O(n), and insertion at the front is O(n) because entries shift. Appending is amortized O(1) because occasional resizing is spread over many appends. Dictionary lookup and insertion are average O(1).

Checking every pair takes O(n²) time and O(1) extra space. Recording earlier values takes O(n) expected time and O(n) extra space. At 10,000 values the pair scan may check 49,995,000 pairs.

## 4. Interview walkthrough · Two Sum

Given a list of integers and a target, return two distinct indices whose values add to the target. Ask whether a solution is guaranteed and whether any valid pair is acceptable. These implementations return None when no pair exists.

1. Start with a pair scan. For each index i, check indices after i. This avoids pairing an element with itself and checks each pair once.
2. Identify repeated work. For value x, the only possible partner is target - x. Store prior values and their indices so you can look up that partner directly.
3. With [8, 1, 6, 3] and target 9, the first value needs 1 and is stored as {8: 0}. The second value needs 8, already at index 0. Return (0, 1).
4. Look up the complement before storing the current value. With [3, 3] and target 6, the second 3 finds the first and returns (0, 1).

Before each iteration, the dictionary contains only earlier indices. Every valid pair has an earlier and a later index, so the lookup can find the pair when the later index is reached.

Run `python DSA/day1/two_sum.py` from the repository root. Then write both versions from memory and trace [3], [3, 3], and [-3, 4, 7] with targets 6, 6, and 1. Explain what the dictionary buys you and what it costs.