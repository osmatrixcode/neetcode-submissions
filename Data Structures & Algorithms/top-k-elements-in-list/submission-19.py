class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        create DS that {word: count}
        create a bucket (each idx represents count, item represents words with idx count)

        loop decrement through the bucket
        append to a res array the words
        check if k met or not (size of res array)
        """

        my_dict = {}
        my_bucket = [[] for _ in range(len(nums)+1)]
        res_arr = []

        for num in nums: 
            my_dict[num] = my_dict.get(num,0)+1

        for key, val in my_dict.items(): 
            my_bucket[val].append(key) 

        for i in range(len(my_bucket)-1,0,-1): 
            bucket_item = my_bucket[i]
            if bucket_item == []: 
                continue
            else: 
                for word in bucket_item: 
                    res_arr.append(word)
                    if len(res_arr) == k:  
                        return res_arr
                    