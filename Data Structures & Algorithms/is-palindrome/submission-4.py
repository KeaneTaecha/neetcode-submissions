class Solution:
    def isPalindrome(self, s: str) -> bool:
        size = len(s)
        last_index = size - 1
        
        # for i in range(size//2):
        #     print(s[i])
        #     print(s[last_index - i])
        #     if s[i] != s[last_index - i]:
        #         return False
        
        i = 0
        j = last_index
        while i < j:
            while i < j and not s[i].isalnum():
                i += 1
            while i < j and not s[j].isalnum():
                j -= 1
            
            print(s[i])
            print(s[j])
            if s[i].lower() != s[j].lower():
                print(s[i])
                print(s[j])
                return False
            
            i += 1
            j -= 1
        return True