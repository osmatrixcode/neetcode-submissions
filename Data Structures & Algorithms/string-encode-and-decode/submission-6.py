class Solution:



    def encode(self, strs: List[str]) -> str:
        """
        get length and hashtag as a delimitter
        """
        output_str = ""
        for word in strs: 
            len_word = str(len(word))
            output_str += len_word + "#" + word

        return output_str

            
    def decode(self, s: str) -> List[str]:
        """
        get the number (remember double didgets) 
        get the word 
        update the idx pointers
        """
        res = []
        i = 0

        while i < len(s): 
            j = i
            while s[j] != "#": 
                j+=1
            length = int(s[i:j])
            start = j+1
            res.append(s[start:start+length])
            i = start+length

        return res