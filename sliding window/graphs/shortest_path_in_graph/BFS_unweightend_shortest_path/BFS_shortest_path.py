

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