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

if __name__ == "__main__":
    for solve in (max_average_brute, max_average):
        assert solve([1, 12, -5, -6, 50, 3], 4) == 12.75
        assert solve([-4, -2, -7], 2) == -3.0
        assert solve([2, 4], 2) == 3.0
        assert solve([2, 4], 1) == 4.0

    for solve in (longest_unique_brute, longest_unique):
        assert solve("abba") == 2
        assert solve("pwwkew") == 3
        assert solve("") == 0
        assert solve("aaaa") == 1
        assert solve("abcd") == 4

    print("Day 4 examples passed.")
