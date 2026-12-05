from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # counts = {}
        # for num in nums:
        #     if num in counts:
        #         counts[num] += 1
        #     else:
        #         counts[num] = 1
        counts = Counter(nums)

        # max_freq = max(counts.values())
        # buckets = [[] for _ in range(max_freq)]
        # for num in counts:
        #     freq = counts[num]
        #     buckets[freq - 1].append(num)

        # output = []
        # bucket_size = len(buckets)
        # for i in range(bucket_size):
        #     bucket = buckets[bucket_size - 1 - i]
        #     for sub_bucket in bucket:
        #         output.append(sub_bucket)
        #         if k == len(output):
        #             return output

        # return output

        return heapq.nlargest(k, counts, key=counts.get)