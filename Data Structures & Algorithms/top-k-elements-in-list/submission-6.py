class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums or not k:
            return []
        nums_map = collections.Counter(nums)
        n = len(nums)
        result = []
        bucket = [0]*(n+1)
        for item, freq in nums_map.items():
            if bucket[freq] == 0:
                bucket[freq] = [item]
            else:
                bucket[freq].append(item)
        for i in range(n, -1, -1):
            if len(result) != k and bucket[i] != 0:
                result.extend(bucket[i])
        return result