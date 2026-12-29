class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited, difference = {}, 0
        for i, n in enumerate(nums):
            print(f"I: {i}", f"N: {n}")
            difference = target - n
            if difference in visited:
                return [visited[difference], i]
            visited[n] = i
        return


        