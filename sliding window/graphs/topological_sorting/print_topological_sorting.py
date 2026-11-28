


#  the topological sorting by default use's the kahn's algo --> for the BFS approach

# BFS approach using the kahn's algo 

def print_topological_sort(adj):
    n = len(adj)
    
    indegree = [0]*n
    
    for node in range(n):
        for neighbours in adj[node]:
            indegree[neighbours] += 1 
            
    from collections import deque
    queue = deque()
    
    for node in range(n):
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
    
    if len(result) == n:
        return result 
    else:
        return []
print(print_topological_sort(adj=[
    [1,2],
    [3],
    [3],
    []
]))


# DFS approach 

def print_topological_sort_using_DFS(adj):
    n = len(adj)
    
    result = []
    visited = [False]*n
    recrusive_path = [False]*n
    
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
        
    
    for node in range(n):
        if not visited[node]:
            if  dfs(node):      # here dfs function return false --> because no cycle is found right because topological sorting works in the DAG (directed acyclic graph)
                return [] 
    result.reverse()
    return result
        
print(print_topological_sort(adj=[
    [1,2],
        [3],
        [3],
        []
]))