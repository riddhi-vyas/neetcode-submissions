class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []
        nums_map = Counter(nums)
        bucket = [0]*(len(nums)+1)
        for item, freq in nums_map.items():
            if bucket[freq] == 0:
                bucket[freq] = [item]
            else:
                bucket[freq].append(item)
        result = []
        for i in range(len(nums), -1, -1):
            if len(result) != k and bucket[i] != 0:
                result.extend(bucket[i])
        return result