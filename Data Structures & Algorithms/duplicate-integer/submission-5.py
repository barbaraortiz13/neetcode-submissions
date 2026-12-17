class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = defaultdict(int)

        for n in nums:
            if n not in seen:
                seen[n]+=1

            else:
                return True
        
        return False
