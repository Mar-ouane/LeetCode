class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        count = {}
        for i in nums:
            count[i] = count.get(i,0) + 1
            if count.get(i,0) > 1:
                return True
        return False

        