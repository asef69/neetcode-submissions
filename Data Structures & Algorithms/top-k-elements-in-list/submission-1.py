class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sorted_freq=dict(Counter(nums).most_common(k))
        result=list(sorted_freq)
        return result
        