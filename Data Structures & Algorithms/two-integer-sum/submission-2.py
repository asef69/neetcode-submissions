class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx=[]
        for i in range(0,len(nums)):
            complement = target - nums[i]
            if complement in nums[i+1:]:
                idx.append(i)
                idx.append(nums.index(complement, i + 1))
                return idx