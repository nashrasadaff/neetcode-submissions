class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
       ans=set()
       for i in range(len(nums)):
         hash=set()
         for j in range(i+1,len(nums)):
            needed=-(nums[i]+nums[j])
            if needed in hash:
                ans.add(tuple(sorted([nums[i],nums[j],needed])))
            if nums[j] not in hash:
                hash.add(nums[j])
       return [list(x) for x in ans]
        
