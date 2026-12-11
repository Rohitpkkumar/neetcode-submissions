class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        string_length = 0
        string_size = ""
        for i, el in enumerate(strs):
            string_length += len(el)
            string_size += str(len(el)) + " "
            encoded_string += el

        return encoded_string + string_size + " " + str(string_length)

    def decode(self, s: str) -> List[str]:
        n = len(s)
        decoded_strs = []
        
        i = n-1
        while s[i] != " ":
            i -= 1
        string_length = int(s[i+1:])
        j = string_length

        string_size = []
        while j < i:
            length = ""
            while s[j] != " ":
                length += s[j]
                j += 1
            string_size.append(int(length))
            j += 1
        
        i = 0
        for el in string_size:
            decoded_strs.append(s[i:i+el])
            i += el

        return decoded_strs