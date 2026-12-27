class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        sett = set(nums)
        return len(sett) != len(nums)
             

        