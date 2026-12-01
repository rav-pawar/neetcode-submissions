class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        res = 0
        graph = {i : set() for i in range(n)}
        for a,b in edges:
            graph[a].add(b)
            graph[b].add(a)

        print(graph)

        def dfs(r):
            if r in vis:
                return
            vis.add(r)
            # if len(graph[r])==0:
            #     return
            for nei in graph[r]:
                dfs(nei)
            

        vis= set()
        for i in range(n):
            print(vis,res,i)
            if i not in vis:
                res+=1
                dfs(i)


        return res