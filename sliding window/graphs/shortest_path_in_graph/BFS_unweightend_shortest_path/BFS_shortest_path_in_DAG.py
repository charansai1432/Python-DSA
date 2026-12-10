
#  this is a question we use the both "topological sort (BFs/DFS)  + shortest_path + edge relaxation " Technique 

# edge relaxation -> if there are 2 valid paths in a graph to reach to a node from source 
#  we have the path that is shoretest to the source 

#  Here the graph contain the weight for every vertex 

#  here the question (graph) is a directed graph 

#  if question in  a  DAG + either (-ve/ve) weigths --> use the topo sort + edge relaxation 


# -------------------------------------------------------------------
# Is Graph Unweighted?
#     YES -> BFS

# Else

# Is Graph a DAG?
#     YES -> Topological Sort + Edge Relaxation

# Else

# Are all weights non-negative?
#     YES -> Dijkstra

# Else
#     Bellman-Ford

# -----------------------------------------------------------------------------------------

def shortest_path_in_DAG(edges,n,source):
    
    # first we will implement the topological sorting usig the BFS (kahns algo)
    from collections import deque
    queue = deque()
    
    indegree = [0]*n 
    
    # 1st convert the edge list to adjacency list 
    
    adj = [[] for _ in range(n)]
    
    for u , v, weight in edges:
        adj[u].append((v,weight))
        
    # calculate the indegree for every vertex 
    
    for node in range(n):
        for neighbour,weight in adj[node]:
            indegree[neighbour] += 1 
            
    # check an vertex have the indegree '0' if have store it into the queue
    
    for node in range(n):
        if indegree[node] == 0:
            queue.append(node)
            
    # implement the BFS approach 
    
    topo = []       # we to store the elements in a topological order using this topo sort 
    
    while queue:
        node   = queue.popleft()
        topo.append(node)
        
        for neighbour , weight in adj[node]:
            indegree[neighbour] -= 1
            
            if indegree[neighbour] ==0 :
                queue.append(neighbour)
                
    # now we have implemented the topological sorting ok 
    #  now we have to perform the edge relaxation + shortest path from source 
    
    distance = [float('inf')] * len(topo)   # which gives the either node/neighbour is visited and whether this weight is shortest to this node 
    
    # now normal shortest path code in the previous problems right that na 
    
    distance[source] = 0
    
    for node in topo:       # here we are performing the EDGE Relaxation on the topological sorting 
        
        if distance[node] == float('inf'):
            continue
        
        
        for neighbour , weight in adj[node]:
            
            new_distance_neighbour = distance[node] + weight        # initially we have distance of neighbour assume it is '3' .. to this same neighbour we also visit using a differnt path ok --> that path gives the distance of only '2'
                                                                # i.e calculating the distance of neighbour 
            
            if new_distance_neighbour < distance[neighbour]:       # this line performs the edge relaxation exactly -> if a small distance is found -> just update the neighbour with that distance 
                distance[neighbour] = new_distance_neighbour
    
    return distance    
    
edges = [
    [0, 1, 2],
    [0,2,10],
    [1,2,3],
    [2,3,1]
]
print(shortest_path_in_DAG(edges,4,0))
