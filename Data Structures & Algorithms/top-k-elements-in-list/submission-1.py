from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frecuency = defaultdict(int)
        counter_lists = [[] for i in range(len(nums))]
        topKFrequentList = []

        for num in nums:
            frecuency[num] += 1
        for key,value in frecuency.items():
            counter_lists[value - 1].append(key)
        for counter_list in reversed(counter_lists):
            for num in counter_list:
                topKFrequentList.append(num)
                if len(topKFrequentList) == k:
                    return topKFrequentList


        