class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        sett = set(nums)
        return len(nums) != len(sett)
             

        