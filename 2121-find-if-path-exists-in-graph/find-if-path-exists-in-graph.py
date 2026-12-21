class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if(source == destination):
            return True
        adj = defaultdict(list)
        for i in range(len(edges)):
            adj[edges[i][0]].append(edges[i][1])
            adj[edges[i][1]].append(edges[i][0])
        
        q = deque()
        q.append(source)
        visited = [False]*n
        while len(q)!=0:
            current = q.popleft()
            for i in adj[current]:
                if visited[i] == False:
                    if(i == destination):
                        return True
                    visited[i] = True
                    q.append(i)
        return False
                
        
