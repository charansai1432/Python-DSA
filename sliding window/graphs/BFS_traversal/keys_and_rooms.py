
#   rooms are the index values
#   keys are the actual values

#   0 1 2 3 4  --> index == rooms
#  [1,2,3,4,5] --> values == keys 

#  here each key opens a room in the array 
#  if all rooms are visited we can mark it as True other wise False


# #  BFS appraoch  
# def keys_and_rooms(rooms):
    
#     # BFS approach 
    
#     from collections import deque
#     queue = deque()
#     queue.append(0)
    
#     visited = [False]*len(rooms)
#     visited[0] = True
    
#     while queue:
#         room = queue.popleft()
        
#         for key in rooms[room]:
#             if not visited[key]:
#                 visited[key] = True 
#                 queue.append(key)
#     return all(visited)

    
# print(keys_and_rooms(rooms=[[1],[2],[3],[]]))



# DFS Approach 

def keys_and_rooms(rooms):
    
    visited = [False]*len(rooms)
    def dfs(room):
        visited[room] = True 
        
        for key in rooms[room]:
            if not visited[key]:
                dfs(key)
        
    dfs(0)
    return all(visited)
    
print(keys_and_rooms(rooms=[[1],[2],[3],[]]))