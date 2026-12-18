

#  the floyd warshall algo is mainly used to get the shortest path from the src to each node 

# the floyd warshall can easily be identified where we want the every pair of vertex's to get the shortest path 

#  pattern recog

#  1. if the given graph is a directed/bi-directional, -ve/+ve edges --> shortest path between the every pair of vertex's
# 
#  2. {VVVIMP} the floyd warshall algo is not suitable for -ve cycle detection 

# Approach 

#  Here to reach the shortest path between the any vertex ..
#  if there is any intermediate vertex is there --> we have to check whether that path leads to a shortest path 
#  this approach which check's for the every node na for the all combinations --> i.e for every node we will check for the shortest path na 
#  that means it's also be in the DP logic here how --> getting the every possible way for the each node ..


#  {VVVIMP} 

#  if (+ve/-ve) weights , shortest path from each node , directed/bi-directional

#  in place modification  --> here below question we did the in-place modification --> in the distance array itself right.

#  shortest path 

#  all this leads to {{VVVIMP} floyd_warshall algo}

#  here 'k' is the intermediate node

#  'i' is the starting node

#  'j' is the destination node 

#  {{VVVIMP}} --> the outer for loop definately should be the "Intermediate node" --> i.e 'k' from that node we will check whether the node is reachable or not 
#  and then is there any shortest path through that node.

def floyd_warshall_implementation(distance):
    
    n = len(distance)
    
    for k in range(n):
        for i in range(n):
            for j in range(n):
                
                if distance[i][k] != float('inf') and distance[k][j] != float('inf'):       # checks whether the node is reachable or not.
                    
                    distance[i][j] = min(distance[i][j],distance[i][k] + distance[k][j])    # calculates the shortest_path between the intermediatrie's 
                        # for example there are 4 vertex's src to destination is 0 and 4 .. to reach 4 we have to 2 path .. 0 -> 1 -> 4 and 0 -> 2 - > 4 .. here 1 and 2 are intermediates 
                        #  here the path 1 -> 2 -> 4 which gives the shortest path ---> here the edges have the either (-ve/+ve/both) --> we use this approach --> floyd warshall algo
    return distance

print(floyd_warshall_implementation(distance=[
    [0,3,float('inf'),15],
    [float('inf'),0,2,float('inf')],
    [float('inf'),float('inf'),0,4],
    [float('inf'),float('inf'),float('inf'),0]
]))