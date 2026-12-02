
# 
#   # here the actual question --> we have to find the all terminal nodes and in the sorted order 
# 
#   Here in this question .. A node is a terminal node if there are no outgoing edges. A node is a safe node if every possible path 
#   starting from that node leads to a terminal node (or another safe node).
#       

# 
# 
#       a ternimal node is a node --> whose outgoing edges are zero 
# 
# 

# BFS approach using the kahn's algo 

#  approach 

#       1. cacluate the outdegree for each node 
#       2. make a reverse graph --> and check the nodes whose vertex's lead to '0' out_degree
#       3. here in the queue we store the '0' outgree vertex 
        #  4. atlast we print the result after performing sort 

def BFS_eventual_safe_states(graph):
    n = len(graph)
    
    # calucalate out_degree for each vertex
    
    out_degree = [0]*n
    for node in range(n):
        out_degree[node] = len(graph[node])
    
    
    # reverse graph creation 
    
    reverse_graph = [[] for _ in range(n)]
    
    for node in range(n):
        for neighbour in graph[node]:
            reverse_graph[neighbour].append(node)
            
    # create a queue
    
    from collections import deque
    queue =  deque()
    
    for node in range(n):
        if out_degree[node] == 0:
            queue.append(node)
            
    # result list is used to store the processed the out_degree '0' vertex (terminal_nodes)
    
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbours in reverse_graph[node]:
            out_degree[neighbours] -= 1
            
            if out_degree[neighbours] == 0:
                queue.append(neighbours)
                
    result.sort()
    return result
print(BFS_eventual_safe_states(graph = [[1,2],[2,3],[5],[0],[5],[],[]]))
    
# DFS approach using Recrusion 

#  DFS approach --> directed graph + cycle detection 


#  this DFS approach is in-efficient for large inputs --> at worst case it provides the Time complexity as O(V(V+E))

#  because for every node .. we are checking whether this node reach to any cycle and point to terminal node are not ..

#  the optimal solution is --> 3-state DFS Technique 

def DFS_eventual_safe_state(graph):
    
    result = []
    def safe_check(start):
        visited = [False]*len(graph)
        recrusive_path = [False]*len(graph)
        
        def dfs(node):
            visited[node] = True 
            recrusive_path[node] = True 
            
            for neighbours in graph[node]:
                if not visited[neighbours]:
                    if dfs(neighbours):
                        return True 
                elif recrusive_path[neighbours]:
                    return True 
                
            recrusive_path[node] = False 
            # result.append(node)
            return False
        return not dfs(start)
    
    for node in range(len(graph)):
        if safe_check(node):
            result.append(node)
    return result
print(DFS_eventual_safe_state(graph = [[1,2],[2,3],[5],[0],[5],[],[]]))


# the three state technique 

def DFS_three_state_Technique_safe_state(graph):
    safe_state = [0]*len(graph)
    
    # 0 - > unvisited node
    # 1 - > currently visiting == cur_recrusive path 
    # 2 - > safe node
    
    
    n = len(graph)
    result = []
    def dfs(node):
        
        if safe_state[node] == 1:
            return False #  --> cur_node in the recrusive path means the cycle exists right 
        
        if safe_state[node] == 2:
            return True   # --> not a cycle , cur_node is safe node
        
        safe_state[node] = 1
        
        for neighbours in graph[node]:
            if  not dfs(neighbours):
                return False  
        safe_state[node] = 2
        return True
    
    for node in range(n):
        if  dfs(node):
            result.append(node)
    return result
print(DFS_three_state_Technique_safe_state(graph=[[1,2],[2,3],[5],[0],[5],[],[]]))