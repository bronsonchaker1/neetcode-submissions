class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # Hashmap to count the occurances of each value
        count = {}
        # Array that is the saem size of the input array to count       frequency
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq[c].append(n)

        res = []

        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

# Time Complexity O(n)