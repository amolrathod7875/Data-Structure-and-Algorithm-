class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        largest = second_largest = 0

        for num in nums:
            magnitude = abs(num)
            if magnitude >= largest:
                largest, second_largest = magnitude, largest
            elif magnitude > second_largest:
                second_largest = magnitude

        # Replace a third element with the endpoint matching the pair's sign.
        return largest * second_largest * 100_000
