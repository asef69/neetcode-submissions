class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()        
        output=[]

        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            current_num=nums[i]
            left,right=i+1,len(nums)-1
            while left<right:
                summation=current_num+nums[left]+nums[right]
                if summation==0:
                    output.append([current_num,nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
                    while left<right and nums[right]==nums[right+1]:
                        right-=1
                elif summation<0:
                    left+=1
                else:
                    right-=1
        return output                            
