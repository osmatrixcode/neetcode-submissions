class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        create a DS: {sorted_word: [list of words]}

        loop through the DS
        append DS values, to a res array 
        output the array 
        """

        my_dict = {}
        res_arr = []

        for word in strs: 
            sorted_word = "".join(sorted(word))

            if sorted_word not in my_dict: 
                my_dict[sorted_word] = []

            my_dict[sorted_word].append(word)

        for k,v in my_dict.items(): 
            res_arr.append(v) 

        return res_arr
