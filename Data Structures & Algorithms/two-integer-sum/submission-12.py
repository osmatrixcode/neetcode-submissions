class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        go through each number in the array: 
            check if current num already in dictionary: 
                return dictionary val and current num
            calculate diff = target - num
            add to a dictionary: {diff: num}
        """

        my_dict = {}

        for idx, num in enumerate(nums): 
            if num in my_dict: 
                return [my_dict[num], idx]
            else: 
                diff = target - num
                my_dict[diff] = idx
                