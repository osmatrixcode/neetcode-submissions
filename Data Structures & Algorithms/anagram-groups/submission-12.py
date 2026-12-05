class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        loop through each word in the array: 
            sort the word (alhpabetical) 
            add to dictionary: [sorted_word: [list_of_words]]

        loop through dictionary: 
            add to a res_array (all the [list_of_words])
        """

        my_dict = {}
        res_arr = []

        for word in strs: 
            sorted_word = "".join(sorted(word))

            if sorted_word not in my_dict: 
                my_dict[sorted_word] = [word]

            else: 
                my_dict[sorted_word].append(word)

        for k,v in my_dict.items(): 
            res_arr.append(v) 

        return res_arr


            




