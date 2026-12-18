
# 
# 
# this question is solved using the floyd_warshall technique

#   -> in the question they where 
# Look at the wording:

# "Find the shortest distance between cities and count how many cities (smallest cities to src ) are reachable within a threshold."

# This tells us:
# - We need shortest paths.
# - We need distances between every pair of vertices.
# - We have a relatively small graph (n is at most 100).

# This is a perfect use case for Floyd-Warshall.
# 

#  (directed/un-directed) , +ve/-ve weights , shortest path , no cycle , inplace modification --> floyd warshall algo 
# 
# 


def find_city_with_smallest_number_of_neighbours_at_threshold_frequency(n,edges,threshold):
    
    # build a adjacency matrix  --> because in the question clearly they mentioned it's a 2D matrix 
    #  if not mentioned we will do with the adjacency list itself 
    
    # create a adjacency matrix from the edge_list 
    
    adj = [[float('inf')]*n for _ in range(n)]
    
    # in normal way we make the 1st element to '0' --> in a matrix all diagonal elements are turned to '0' because the distance to itself is always '0' right
    
    for i in range(n):
        adj[i][i] = 0 
        
    # here the graph is un-directed graph i.e -- it's a bi-directional graph 
    
    for u,v,w in edges:
        adj[u][v] = w 
        adj[v][u] = w 
        
    # perform the floyd_warshall algo 
    
    for k in range(n):
        for i in range(n):
            for j in range(n):
                
                # checking for the starting node  is reachable to intermdiate node same for intermediate to destination node
                if adj[i][k] != float('inf') and adj[k][j] != float('inf'):
                    
                    adj[i][j] = min(adj[i][k],adj[i][k]+adj[k][j])
    
    # return adj        # which gives the distance from the each city to every other city 
                
    # now count the no. of cities with the threshold
    
    #  if any city's share the same no. of neighbouring cities ---> we have to return the city(source) that is having highest index 
    #  for that's why we did the result = source --> which helps return the greatest index --> when there is a tigh break 
    #  here count <= min_count --> encounter another city with the same minimum count --> so we have to return the greatest index element(source)
    
    min_count = float('inf')
    result = -1 
    for source in range(n):
        count = 0 
        
        for destination in range(n):
            
            if adj[source][destination] <= threshold:
                count += 1
            
        if count <= min_count:
            min_count = count
            
            result = source     # when there is a tie break --> this line helps us to return the greatest index 
            
#    {{VVVIMP}result return meaning here --> } We return the city that can reach the smallest number of other cities within the given threshold.

    # We do NOT return the number of reachable cities.

    return result   
n = 4
edges = [[0,1,3],[1,2,1],[1,3,4],[2,3,1]]
threshold = 4
    
print(find_city_with_smallest_number_of_neighbours_at_threshold_frequency(n,edges,threshold))   # 3 

