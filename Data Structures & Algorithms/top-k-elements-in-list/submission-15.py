class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1

        buckets = [[] for _ in range(len(nums))]
        for count in counts:
            freq = counts[count]
            bucket = buckets[freq - 1]
            buckets[freq - 1].append(count)

        output = [None] * k
        bucket_size = len(buckets)
        for i in range(bucket_size):
            bucket = buckets[bucket_size - 1 - i]
            if bucket is not None:
                for sub_bucket in bucket:
                    output[k - 1] = sub_bucket
                    k -= 1
                    if k == 0:
                        break
                if k == 0:
                    break

        return output