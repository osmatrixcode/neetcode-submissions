class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        need a DS that has: {num: count}
        go through each item in the DS: 
            create a new DS: bucket (idx is count)

        loop through the new DS (decreemenet) 
        add to a res_arr 
            - check if met k yet
        """
    
        my_dict_one = {}
        bucket = [[] for _ in range(len(nums)+1)]
        res = []

        for num in nums:
            my_dict_one[num] = my_dict_one.get(num,0)+1

        for key, val in my_dict_one.items(): 
            bucket[val].append(key) 


        for i in range(len(bucket)-1,0,-1): 
            for num in bucket[i]:
                res.append(num) 
                if len(res) == k: 
                    return res

