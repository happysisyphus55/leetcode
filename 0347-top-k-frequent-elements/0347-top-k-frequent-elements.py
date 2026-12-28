from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        countElements = Counter(nums)
        top_items = [keys for keys,_ in countElements.most_common(k)]
        return top_items
        