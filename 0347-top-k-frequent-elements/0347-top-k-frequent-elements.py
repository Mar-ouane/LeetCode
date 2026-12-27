class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        res = []
        for num in nums:
            freq[num] = freq.get(num,0) + 1

        freq = dict(sorted(freq.items(),key=lambda freq:freq[1],reverse=True))
        for i in list(freq.keys())[:k]:
            res.append(i)

        return res


        