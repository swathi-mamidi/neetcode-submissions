class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()
        for i in nums:
            if i in s:
                return True
                break
            else:
                s.add(i)
        if len(s) == len(nums):
            return False
        
            
        
        