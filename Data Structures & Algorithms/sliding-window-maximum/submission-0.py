class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l=0
        r=k
        ans=[]
        max_num=float('-inf')
        for i in range(l,r):
            if nums[i]>max_num:
                max_num=nums[i]
        ans.append(max_num)
        while r<len(nums):
            if nums[l]==max_num:
                max_num=float('-inf')
                for i in range(l+1,r+1):
                  if nums[i]>max_num:
                     max_num=nums[i]
            else:
              max_num=max(max_num,nums[r])
            l+=1
            r+=1
            ans.append(max_num)
        return ans
    