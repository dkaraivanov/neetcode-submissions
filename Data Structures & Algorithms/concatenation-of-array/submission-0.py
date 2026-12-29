class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        new_array = nums.copy()
        for n in nums:
            new_array.append(n)
        return new_array
        