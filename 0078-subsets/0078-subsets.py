class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        r = []
        s = []
        nums.sort()
        def cs(i):
            if i == len(nums):
                r.append(s[:])
                return 
            s.append(nums[i])
            cs(i+1)
            s.pop()
            cs(i+1)
        cs(0)
        return r