

# BFS shortest path in unweightend graph 

def BFS_unweightend_shortest_path_graph(edges,source,n):
    
    # n = len(edges)
    
    # created an adjacecny list from the edge list 
    adj = [[] for _ in range(n)]
    
    for edge in edges:
        u = edge[0]
        v = edge[1]
        
        adj[u].append(v)
        adj[v].append(u)
        
    # distance array --> which is used to calculate the distance from source to cur_node
    distance = [-1]*n
    from collections import deque
    queue = deque()
    
    distance[source] = 0  # means source to source distance is '0'.
    
    queue.append(source)
    
    while queue:
        node = queue.popleft()
        for neighbours in adj[node]:
            if distance[neighbours] == -1:          # not visited --> we have calculate the distance from the node to its neighbours 
                
                distance[neighbours] = distance[node] + 1
                
                queue.append(neighbours)
    
    return distance
                
        
        
    
print(BFS_unweightend_shortest_path_graph([[0, 1],[0, 2],[1, 3],[1, 4],[2, 4],[3, 5],[4, 5]],0,6))




# BFS is correct only when all edge weights are equal (typically 1).  --> so for this question we have only BFS approach --> no DFS 
#  because the DFS doesn't guarantee the shortest path 

#  BFS gurantee the shortest path in unweightend graph 




# practising again to remember the logic 

def BFS_unweightend_shortest_path(edges,n,source):
    
    # create a adjacency list from the edge list 
    
    adj = [[] for _ in range(n)]
    
    # creating adjacency list with undirected graph 
    
    for edge in edges:
        u = edge[0]
        v = edge[1]
        adj[u].append(v)
        
    # whcih is used to store the distance from cur_node to source 
    distance = [-1]*n 
    from collections import deque 
    queue = deque()
    
    # storing in a queue 
    queue.append(source)
    
    # marking the distance of source to itself is '0' right 
    
    distance[source] = 0 
    
    # implement the normal BFS technique from here 
    
    while queue:
        node = queue.popleft()
        for neighbour in adj[node]:
            if distance[neighbour] == -1 :  # here -1 which indicates that still this neighbour is not yet visited 
                distance[neighbour] = distance[node] + 1 
                
                queue.append(neighbour)
    return distance
print(BFS_unweightend_shortest_path([[0, 1],[0, 2],[1, 3],[1, 4],[2, 4],[3, 5],[4, 5]],6,0))
    