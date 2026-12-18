# the bellman ford algo is mainly used in the shortest distance from source to every other vertex's
# the each vertex is conneccted with edges 

#  if the edges are (-ve) --> we have to use the either bellman_ford / ford_warshall algo 

#  the bellman ford algo also capable handling the (-ve) cycle too and shortest path from src to destination 


#  approach 

#  1. in the bellman ford algo --> 1st we have to relax the edges of upto V-1 times --> after the v-1 times we will remain with the shortest 
#       path from the src to each node 

#  2. if we want to detect any negative cycle --> after all the edge relaxation --> we again try to relax the edges --> if edge relaxation happens -> then cycle(-ve) present too 

#  the -ve cycle means --> eventually we reach to same node from where we started is known as cycle
#  -ve cycle edge weight means --> after each cycle the cost(new_negative_distance) increases .. this can tells that there is -ve cycle present.

def bellman_ford(v,edges,src):
    
    distance = [float('inf')]*v
    
    distance[src] = 0
    
    for _ in range(v-1):        # for the 'v' vertex we have a shortest path of v-1 edges right .. i.e with the v-1 edges we can find the shortest path from src to each other node.
        
        for u,v,w in edges:
            new_distance = distance[u] + w 
            
            if new_distance < distance[v]:
                distance[v] = new_distance
                
    # return distance         # from src to each other node the distance 

    
    # for -ve cycle detection 
    for u,v,w in edges:
        new_distance = distance[u] + w
        
        if new_distance < distance[v]:
            return [-1]
    return distance



edges = [
    [0,1,4],
    [0,2,5],
    [1,2,-3]
]
print(bellman_ford(3,edges,0))