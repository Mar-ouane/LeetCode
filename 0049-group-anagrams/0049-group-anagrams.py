class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        lenght = len(strs)
        L = list()

        if lenght == 0 or  lenght == 1 :
            L.append(strs)
            return L

        # is anagram function 
        def isAnagram(self, s: str, t: str) -> bool:
            if len(s) != len (t):
                return False
            chars = set(s)
            for i in  chars:
                if s.count(i) != t.count(i):
                    return False
            return True

        # using the functions 
        seen = set()
        for i in range(lenght):
            words = []
            if strs[i] in seen:
                continue
            else:
                words.insert(0,strs[i])
                seen.add(strs[i])

            for j in range(i+1,lenght): 
                if isAnagram(self,strs[i],strs[j]) == True:
                    words.insert(0,strs[j])
                    seen.add(strs[j])
            L.insert(0,words)

        return L

            
            



            


        