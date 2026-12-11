class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        loop through the words
        - sort the word alphabeticaly 
        - DS: {sorted_word: [list of words]}

        loop through the DS 
        - append to a res array (the values in Dict DS)
        - output the res array 
        """

        res_arr = []
        my_dict = {} #{sorted_word:[list of words]}


        for word in strs: 
            sorted_word = "".join(sorted(word))
            if sorted_word not in my_dict: 
                my_dict[sorted_word] = []
                my_dict[sorted_word].append(word)

            else: 
                my_dict[sorted_word].append(word)


        for k,v in my_dict.items(): 
            res_arr.append(v)

        return res_arr

