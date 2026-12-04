class Solution:
    def shortestDistance(self, wordsDict: list[str], word1: str, word2: str) -> int:  
        # did not understand the problem enough before starting to write a solution, ask more clarifying questions.
        result = float('inf')
        i1, i2 = -1, -1

        for i in range(len(wordsDict)):
            if wordsDict[i] == word1:
                i1 = i
            
            if wordsDict[i] == word2:
                i2 = i
            
            if i1 != -1 and i2 != -1:
                result = min(result, abs(i1 - i2))
                
        return result

       
