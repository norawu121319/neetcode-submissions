class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = []

        subset = []

        self.dfs(nums, 0, subset, results)

        return results

    def dfs(self, nums, i, subset, results):
        if i == len(nums):
            results.append(subset.copy())
            return

        subset.append(nums[i])
        self.dfs(nums, i+1, subset, results)

        subset.pop()

        self.dfs(nums, i+1, subset, results)