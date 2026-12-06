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

if __name__ == "__main__":
    for solve in (contains_duplicate_brute, contains_duplicate):
        assert solve([4, 1, 4]) is True
        assert solve([4, 1, 5]) is False
        assert solve([]) is False

    for solve in (is_anagram_sort, is_anagram):
        assert solve("aab", "aba") is True
        assert solve("aab", "abb") is False
        assert solve("", "") is True
        assert solve("a", "aa") is False
        assert solve("A", "a") is False

    print("Day 2 examples passed.")
