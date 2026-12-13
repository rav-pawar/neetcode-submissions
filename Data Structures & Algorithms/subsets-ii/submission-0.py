class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        res=set()
        size=len(nums)
        def dfs(j, path):
            res.add(tuple(sorted(path[:])))
            if j==size:
                return
            
            for k in range(j,size):
                path.append(nums[k])
                dfs(k+1, path)
                path.pop()
        dfs(0,[])
        print(res)
        res2=[]
        for r in res:
            res2.append(list(r))
        return res2
            