class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        results = []
        path = []

        self.dfs(nums, 0, path, results)

        return results

    def dfs(self, nums, start_index, path, results):
        results.append(path[:])

        for i in range(start_index, len(nums)):
            if i > start_index and nums[i] == nums[i-1]:
                continue

            path.append(nums[i])

            self.dfs(nums, i+1, path, results)

            path.pop()
