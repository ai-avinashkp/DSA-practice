def two_sum_brute_force(nums, target):
    for i, value in enumerate(nums):
        for j in range(i + 1, len(nums)):
            if value + nums[j] == target:
                return i, j
    return None


def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return seen[complement], i
        seen[value] = i
    return None


if __name__ == "__main__":
    for solve in (two_sum_brute_force, two_sum):
        assert solve([8, 1, 6, 3], 9) == (0, 1)
        assert solve([3, 3], 6) == (0, 1)
        assert solve([-3, 4, 7], 1) == (0, 1)
        assert solve([3], 6) is None
        assert solve([], 0) is None
    print("Two Sum examples passed.")
