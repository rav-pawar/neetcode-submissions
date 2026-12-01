class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        res = False
        visited = set()
        graph = {i:[] for i in range(n)}

        for e in edges:
            graph[e[0]].append(e[1])
            graph[e[1]].append(e[0])
        print(graph)

        def dfs(root,prev):
            if root in visited:
                return False
            visited.add(root)
            for nei in graph[root]:
                if nei == prev:
                    continue
                if not dfs(nei,root):
                    return False
            return True

        
        return dfs(0,-1) and n==len(visited)