
#  here it is a question ==> we have to find the minimum cost between the src and dst and maintaing the 'k' stops

# as heap we gives the smallest cost flight 1st right from the src to destination 

#  in simple words ... we want the shortest/cheaper price from the src to dst by  maintaing the 'k' stops between the src and dst 

# here the weights are +ve , directed , cycle present , cheaper flights/i.e shortest path between src and dst --> dijsktra algo 

# here we maintain a initial heap with a values of (cost,node,flights_taken)

#  here the actual question is --> we have to find the shortest path b/w the src and dst.

#  


def cheapest_flights_within_k_stops(n,flights,src,dst,k):
    
    #  create a adjacecny list from a edge list 
    adj = [[] for _ in range(n)]
    
    for edges in flights:
        u = edges[0]
        v = edges[1]
        weight = edges[2]
        adj[u].append((v,weight))
        
    
    import heapq 
    heap = [(0,src,0)]      # [cost,node,flights_taken]
    
    best = [[float('inf')]*(k+2) for _ in range(n)]     # here the best matrix(2D array) 
    # which maintain's the from this node/city how many flights_taken and then 
    
    best[src][0] = 0
    
    while heap:
        cost, node, flight_taken = heapq.heappop(heap)
        
        if cost > best[node][flight_taken]:
            continue
        
        if node == dst:
            return cost 
        
        if flight_taken == k + 1:       # if the filghts_taken is equal to k + 1 --> here the maximum flights that can be allowed b/w the src and dst is k + 1 --> here is the stops b/w src and dst.
            continue
        
        for neighbour , price in adj[node]:  
            new_cost = price + cost             # for every neighbour we are calculating the cost of each flight 
            new_flight = flight_taken + 1           # and also increasing the flight_taken by 1 --> at every intermediate stop
            
            if new_cost < best[neighbour][new_flight]:
                best[neighbour][new_flight] = new_cost
                heapq.heappush(heap,(new_cost,neighbour,new_flight))
                
    return -1       # if there is connection b/w the src and dst --> return -1 
n = 3
flights = [[0,1,100],[1,2,100],[0,2,500]]
src = 0
dst = 2
k = 1
print(cheapest_flights_within_k_stops(n,flights,src,dst,k))