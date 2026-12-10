class Solution:
    def isPalindrome(self, s: str) -> bool:
        last_index = len(s) - 1
        
        i = 0
        j = last_index
        while i < j:
            while i < j and not s[i].isalnum():
                i += 1
            while i < j and not s[j].isalnum():
                j -= 1
            
            if s[i].lower() != s[j].lower():
                return False
            
            i += 1
            j -= 1

        return True