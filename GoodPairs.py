class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        counts ={}
        good_pairs = 0

        for x in nums:
            good_pairs += counts.get(x,0)
            counts[x] = counts.get(x,0) +1

        return good_pairs
        