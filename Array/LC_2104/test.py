from Array.LC_2104.code import Solution


def run_test(nums, expected):
    sol = Solution()
    r = sol.subArrayRanges(nums)

    status = "PASS" if r == expected else "FAIL"
    print(f"{status}: subArrayRanges({nums}) -> {r} (expected {expected})")
    print()


print("=== LC 2104: Sum of Subarray Ranges ===\n")
run_test([2, 1, 4, 3, 5], 26)
run_test([2, 1, 4, 3], 14)
run_test([5, 4, 3, 2, 1], 20)
run_test([1, 2, 3], 4)
run_test([1], 0)
