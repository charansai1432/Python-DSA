#  the network delay time is a question --> we have to find the minimum time such that every node can able get the signal 

# 
# i.e minimum means --> maximum right 
# 

#  here we will find the minimim time taken for signal to reach every node is max(every time of nodes)

#  if a node is unreachable/doesn't get any signal --> return -1


def network_delay_time(edges,n,k):
    import heapq 
    heap = [(0,k)]
    distance = [float('inf')]*(n+1)
    
    distance[k] = 0 
    
    # creating a adj list 
    adj = [[] for _ in range(n+1)]
    
    for edge in edges:
        u = edge[0]
        v = edge[1]
        weight = edge[2]
        
        adj[u].append((v,weight))
        
    while heap:
        cur_distance , node = heapq.heappop(heap)
        
        if cur_distance > distance[node]:
            continue
        
        for neighbour , weight in adj[node]:
            new_distance = distance[node] + weight
            
            if new_distance < distance[neighbour]:
                distance[neighbour] = new_distance 
                heapq.heappush(heap,(new_distance,neighbour))
        
    answer = max(distance[1:])
    
    
    # edge case if a node is not reahable / signal is not send to any of the node in the given edges then return -1 
    
    if answer == float('inf'):
        return -1 
    return answer
edges = [
    [1,2,2],
    [1,3,5],
    [2,3,1],
    [3,4,2]
]
n = 4 
k = 1 
print(network_delay_time(edges,n,k))
           