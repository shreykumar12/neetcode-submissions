class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        res = [0] * len(queries)
        vowels = set(['a', 'e', 'i', 'o', 'u'])
        
        for i in range(len(queries)):
            l, r = queries[i][0], queries[i][1]
            search = words[l:r + 1]
            for w in search:
                if w[0] in vowels and w[len(w)-1] in vowels:
                    res[i] += 1
        
        return res