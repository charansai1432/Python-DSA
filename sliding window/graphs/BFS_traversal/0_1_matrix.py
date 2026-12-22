
def zero_one_matrix(mat):
    
    rows = len(mat)
    cols = len(mat[0])
    
    distance =[[-1]*cols for _ in range(rows)]
    
    from collections import deque
    queue = deque()
    
    
    directions = [
        (-1,0),
        (1,0),
        (0,1),
        (0,-1)
    ]
    
    for row in range(rows):
        for col in range(cols):
            if mat[row][col] == 0:
                queue.append((row,col))
                
                distance[row][col] = 0 
    
    while queue:
        cur_row, cur_col = queue.popleft()
        
        for dr,dc in directions:
            new_row = dr + cur_row
            new_col = dc + cur_col
            
            if 0<= new_row < rows and 0<= new_col < cols and distance[new_row][new_col] == -1:
                queue.append((new_row,new_col))
                
                distance[new_row][new_col] = distance[cur_row][cur_col] + 1
    return distance
mat = [
    [0,0,0],
    [0,1,0],
    [1,1,1]
]
print(zero_one_matrix(mat))
        