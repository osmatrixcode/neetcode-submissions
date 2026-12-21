class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        loop through the numbers in the array
        - calculate the complement 
        - check if complement already in the dictionary

        output the two indexes as an res_arr

        DS: {number: idx}
        res_arr = [idx, idx]

        """

        my_dict = {} #{num:idx}
        res_arr = []

        for idx, num in enumerate(nums): 
            complement = target-num

            if complement not in my_dict: # 7-4 = 3, check if 3 in my_dict, if not, then add current num to dict and continue
                my_dict[num] = idx

            else: 
                return [my_dict[complement], idx]


