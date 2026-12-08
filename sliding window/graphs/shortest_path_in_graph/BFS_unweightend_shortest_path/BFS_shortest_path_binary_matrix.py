

# here '0'  means a valid path 
#  '1' means not a valid path 


#  in question they were given a adjacency matrix --> grid 

def BFS_shortest_path_binary_matrix(grid):
    
    n = len(grid)
    
    visited = set()             # which is used the mark the cuurent cell position as marked 
    from collections import deque
    queue = deque()
    
    path_length = 1         # including the first cell 
    
    queue.append((0,0))
    visited.add((0,0))
    
    if grid[0][0] == 1 or grid[n-1][n-1] == 1:      #  at  starting we are checking whether neighter of the starting or ending postion of an matrix/grid is == '1' there is "No" valid path in a binary matrix 
        return -1 
    
    directions = [                                  # here we have to check in the '8' directions for every valid cur_row 
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1), (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]
    
    while queue:
        for _ in range(len(queue)):                 # here we are traversing level by level in a grid --> after every level we are increasing the path_length by '1' in a valid position 
            cur_row , cur_col = queue.popleft()
            
            if cur_row == n- 1 and cur_col == n - 1:        # this meand we have reached the last position in the matrix(n * n ) postion --> so at that last position --> we have to return the path _lenght 
                return path_length 
            
            for dr , dc in directions:
                new_row = cur_row + dr 
                new_col = cur_col + dc 
                
                if 0 <= new_row < n and 0 <= new_col < n  and grid[new_row][new_col] == 0 and (new_row,new_col) not in visited:
                    queue.append((new_row,new_col))
                    visited.add((new_row,new_col))
                    
                    
        path_length += 1
    return -1               # indicates that there is no valid path we find out even though the 1st and last position are valid --> there is no valid path 

    
grid = [
    [0,1],
    [1,0]
]
print(BFS_shortest_path_binary_matrix(grid))