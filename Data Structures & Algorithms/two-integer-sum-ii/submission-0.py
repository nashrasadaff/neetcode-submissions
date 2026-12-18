class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        map={}
        for i in range(len(numbers)):
            needed=target-numbers[i]
            if needed in map:
                return [map[needed]+1,i+1]
            map[numbers[i]]=i
        
