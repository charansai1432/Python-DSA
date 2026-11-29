
# BFS approach 

def course_schedular_II_BFS(course,pre_req):
    from collections import deque
    queue = deque()
    
    adj = [[] for _ in range(course)]
    
    for edge in pre_req:
        u = edge[1]
        v = edge[0]
        adj[u].append(v)
        
    # calculate the indegree
    indegree = [0]*course
    
    for node in range(course):
        for neighbours in adj[node]:
            indegree[neighbours] += 1 
    
    # store '0' degree inside the queue
    
    for node in range(course):
        if indegree[node] == 0:
            queue.append(node)
            
    # normal BFS 
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbour in adj[node]:
            indegree[neighbour] -=1 
            
            if indegree[neighbour] == 0:
                queue.append(neighbour)
    if len(result) == course:
        return result
    return []
print(course_schedular_II_BFS(2,[[1,0]]))


# DFS approach 

def course_schedular_II_DFS(course,pre_req):
    visited = [False]*course 
    recrusive_path = [False]*course
    result = []
    
    adj = [[] for _ in range(course)]
    
    for edge in pre_req:
        u = edge[1]
        v = edge[0]
        adj[u].append(v)
    def dfs(node):
        visited[node] = True 
        recrusive_path[node] = True 
        
        for neighbour in adj[node]:
            if not visited[neighbour]:
                if dfs(neighbour):
                    return True 
            elif recrusive_path[neighbour]:
                return True 
            
        recrusive_path[node] = False 

        result.append(node)
        
        return False 
    
    
    for node in range(course):
        if not visited[node]:
            if dfs(node):
                return []
    result.reverse()
    return result
print(course_schedular_II_DFS(2,[[1,0]]))