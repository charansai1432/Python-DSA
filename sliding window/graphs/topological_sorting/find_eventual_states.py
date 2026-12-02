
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
    
    #  here in the question --> True means it is a safe node 
    #  False means the cur_node is having some cycle --> so the cur_node cann't be a safe node 
    
    
    n = len(graph)
    result = []
    def dfs(node):
        
        if safe_state[node] == 1:       #cur_node in the recrusive path means the cycle exists right 
            return False            #  --> in the cycle .. then cur_node can't be a safe node -> so return the False 
        
        if safe_state[node] == 2:
            return True   # --> not a cycle , cur_node is safe node --> if a node is safe --> we return True node 
        
        safe_state[node] = 1        # make the cur_node to '1' -> which tell us cur_node is currently in the recrusive stack 
        
        for neighbours in graph[node]:      # here a node is safe -> when all it's neighbours are safe --> then only we called its as safe node 
            
            if  not dfs(neighbours):            # if dfs() function return True --> the cur_node is safe node 
                return False                        # dfs function return False --> the cur_node is not safe node so we will return false 
                                                # if any of the neighbour return False --> then the cur_node is also False --> False means it isn't a safe node.
                                                
        safe_state[node] = 2        # after processing all the neighbour's --> if node & neighbours are True --> mark that cur_node as 2 --> i.e it is a safe node 
        
        
        return True     # atlast return True --> we found some safe nodes in the given graph 
    
    for node in range(n):
        if  dfs(node):          # dfs return True means we found some safe nodes ---> True --> return those cur_node and its neighbours if they are safe nodes 
            result.append(node)
    return result
print(DFS_three_state_Technique_safe_state(graph=[[1,2],[2,3],[5],[0],[5],[],[]]))


# Algorithm:

# If we revisit a node with state 1, we've found a cycle.
# If we reach a node with state 2, it's already known safe.
# Mark current node as 1.
# Check all neighbours.
# If any neighbour is unsafe (False), current node is unsafe.
# If all neighbours are safe, mark current node as 2.
# Return True.