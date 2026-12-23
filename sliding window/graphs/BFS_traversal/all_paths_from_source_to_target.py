



#  DFS Approach 


def all_paths_from_source_to_target(graph):
    
    n = len(graph)
    path = []           # path list which acts as visited array 
    result = []
    destination = n - 1
    def dfs(node):
        path.append(node)
        if node == destination:     # once we reach the destination return all the paths 
            result.append(path.copy())
        else:
            for neighbour in graph[node]:       # if we have a neighbour to a node --> call the dfs function --> and there we again add the neighbour to the path list(which makes that neighbour/node mark's as visited)
                dfs(neighbour)
        path.pop()                  # back-track logic 
        
    dfs(0)      # '0' is a node --> where we start's a node --> (0)
    
    return result
    
    
print(all_paths_from_source_to_target(graph=[
    [1,2],
    [3],
    [3],
    []
]))