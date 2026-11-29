
# BFS approach 

def course_schedular(course,prereq):
    
    # solving using the BFS approach using the kahn's algo 
    
    adj = [[] for _ in range(course)]
    
    for edge in prereq:
        u = edge[1]
        v = edge[0]
        adj[u].append(v)
        
    # calculating the indegree for kahn's algo 
    
    indegree = [0]*course
    for node in range(course):
        for neighbour in adj[node]:
            indegree[neighbour] += 1 
    
    # store inside the queue whose vertex having the '0' value (indegree)
    from collections import deque
    queue = deque()
    for node in range(course):
        if indegree[node] == 0:
            queue.append(node)
            
    # normal BFS logic 
    
    completed_course = 0
    while queue:
        node = queue.popleft()
        completed_course += 1 
        
        for neighbours in adj[node]:
            indegree[neighbours] -= 1 
            
            if indegree[neighbours] ==0 :
                queue.append(neighbours)
    
    return completed_course == course
print(course_schedular(2,[[1,0]]))


# DFS approach 

def course_Schedular_DFS(course,pre_req):
    
    adj = [[] for _ in range(course)]
    
    for edge in pre_req:
        u = edge[1]
        v = edge[0]
        adj[u].append(v)
        
    # DFS logic 
    
    def dfs(node):
        visited[node] = True 
        recrusive_path[node] = True 
        
        for neighbours in adj[node]:
            if not visited[neighbours]:
                if dfs(neighbours):
                    return True 
                
            elif recrusive_path[neighbours]:
                return True 
        recrusive_path[node] = False 
        return False 
    visited = [False]*course
    recrusive_path = [False]*course
    for node in range(course):
        if not visited[node]:
            if dfs(node):
                return False 
    return True 
print(course_Schedular_DFS(2,[[1,0],[0,1]]))





