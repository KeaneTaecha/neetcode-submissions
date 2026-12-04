class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = {}
        for c in s:
            count[c] = count.get(c, 0) + 1

        for c in t:
            if count.get(c, 0) == 0:
                return False
            count[c] -= 1

        return True
        # letters_s = {}

        # if len(s) != len(t):
        #     return False

        # for char in s:
        #     if char in letters_s:
        #         letters_s[char] += 1
        #     else:
        #         letters_s[char] = 1
        
        # for char in t:
        #     if char in letters_s:
        #         if letters_s[char] == 0:
        #             return False
        #         else:
        #             letters_s[char] -= 1
        #     else:
        #         return False
        
        # for letter in letters_s:
        #     if letters_s[letter] != 0:
        #         return False
        # return True