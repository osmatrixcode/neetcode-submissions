class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        loop through each number in the list
            if number not in dictionary: 
                add to a dictionary, {num: Boolean}
            if number alreaedy in a dictionary: 
                then output True (contains duplicate)
        return False (no duplicate ever found) 
        """

        my_dict = {}

        for num in nums: 
            if num not in my_dict: 
                my_dict[num] = True
            else:
                return True

        return False