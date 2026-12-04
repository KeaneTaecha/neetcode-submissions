class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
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