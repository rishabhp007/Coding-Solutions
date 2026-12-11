class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        
        for i in range(0,n):
            for j in range(n-i-1):
                if candidates[j] > candidates[j+1]:
                    candidates[j],candidates[j+1] = candidates[j+1], candidates[j]

        result = []
        current = []
        def backtrack (start, remaining):
            if remaining == 0:
                result.append(current.copy())
                return
            
            for i in range(start, n):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                if candidates[i] > remaining:
                    break
                current.append(candidates[i])
                backtrack(i+1, remaining - candidates[i])
                current.pop()
        backtrack(0,target)
        return result