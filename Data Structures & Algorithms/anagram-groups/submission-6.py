class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            count = {}
            for letter in word:
                if letter not in count:
                    count[letter] = 1
                else:
                    count[letter] += 1
            
            letter_arr = [0] * 26
            for letter in count:
                letter_num = ord(letter) - 97
                letter_arr[letter_num] = count[letter]

            letter_tup = tuple(letter_arr)

            if letter_tup not in groups:
                groups[letter_tup] = []
            groups[letter_tup].append(word)
        
        output = []
        for group in groups:
            output.append(groups[group])
        return output