class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        found=set()
        for i in nums:
            if i not in found:
                found.add(i)
            else:
                return True
        return False

            