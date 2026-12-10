

def dikjstra_implementation(adj,src):
    
    import heapq
    n = len(adj)
    import heapq
    heap = [(0,src)]
    
    distance = [float('inf')]*n 
    distance[src] = 0
    while heap:
        cur_distance , node = heapq.heappop(heap)
        
        if cur_distance > distance[node]:
            continue
        
        for neighbour , weight in adj[node]:
            new_distance_neighbour = distance[node] + weight
            
            if new_distance_neighbour < distance[neighbour]:
                distance[neighbour] = new_distance_neighbour
                
                heapq.heappush(heap,(new_distance_neighbour,neighbour))
    return distance
adj = [
    [(1,2),(2,4)],
    [(0,2),(3,3)],
    [(0,4),(3,1),(4,5)],
    [(1,3),(2,1),(4,2)],
    [(2,5),(3,2)]
]
print(dikjstra_implementation(adj,0))