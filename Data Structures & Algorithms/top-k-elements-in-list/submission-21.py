class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        get a dictionary {num:count}
        create a 'bucket' where idx represents count, and array item is list of all numbers with that idx count

        decremenet through the bucket
        append to the res_array (until k items in res_array)

        return res_arr
        """

        my_dict = {}
        my_bucket = [[] for _ in range(len(nums)+1)]
        res_arr = []

        for num in nums: 
            my_dict[num] = my_dict.get(num,0)+1

        for key, val in my_dict.items(): 
            my_bucket[val].append(key) 

        for i in range(len(my_bucket)-1,-1,-1):
            if my_bucket[i] != []: 
                for item in my_bucket[i]: 
                    if len(res_arr) < k:
                        res_arr.append(item) 

        return res_arr
