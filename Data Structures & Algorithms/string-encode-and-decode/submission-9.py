class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for word in strs:
            encoded_str += str(len(word)) + "#" + word
        
        print(encoded_str)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        word = ""
        
        l = 0
        while l < len(s):
            size_end = s.find("#", l)
            size = int(s[l:size_end])

            start = size_end + 1
            end = start + size
            decoded_strs.append(s[start:end])

            l = end
        
        return decoded_strs
