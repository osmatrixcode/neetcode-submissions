class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        a DS where count: [list of nums with that count]
        - need this DS, as count will change for every number (cannot immediately add it to the bucket)
        create a bucket [[]...[]] where idx represents count 
        loop decrmement through the bucket
        - enter a non empty bucket item  
        - check if k count met or not
        - if not, then append to a res arr
        """


        bucket = [[] for _ in range(len(nums)+1)]
        my_dict = {} #{number:count}
        res_arr = []

        for num in nums: 
            my_dict[num] = my_dict.get(num,0)+1

        for key, val in my_dict.items(): 
            bucket[val].append(key) 

        for i in range(len(bucket)-1,-1,-1): 
            if len(bucket[i]) != 0: 
                for num in bucket[i]: 
                    if len(res_arr) != k: 
                        res_arr.append(num)

        return res_arr

