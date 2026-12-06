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

if __name__ == "__main__":
    for solve in (palindrome_baseline, valid_palindrome):
        assert solve("A b,a")
        assert solve("., ")
        assert solve("")
        assert not solve("ab")

    for solve in (sorted_two_sum_baseline, sorted_two_sum):
        assert solve([1, 3, 4, 8], 7) == (2, 3)
        assert solve([2, 2], 4) == (1, 2)
        assert solve([-3, -1, 2], 1) == (2, 3)
        assert solve([1, 3], 8) is None
        assert solve([], 0) is None

    print("Day 3 examples passed.")
