class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            letter_arr = [0] * 26
            for letter in word:
                letter_num = ord(letter) - 97
                letter_arr[letter_num] += 1

            letter_tup = tuple(letter_arr)

            if letter_tup not in groups:
                groups[letter_tup] = []
            groups[letter_tup].append(word)
        
        output = []
        for group in groups:
            output.append(groups[group])
        return output