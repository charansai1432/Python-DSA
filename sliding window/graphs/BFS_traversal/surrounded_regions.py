
# 
# change the board 'O' regions to 'X' region 
# 
# The check for the boundaries of the board i.e ( 1st row , 1st col , last row , last col )
# 
#       --> if we have any 'O' region at the boundary --> dont change to the 'X' region 
# 
# if again the region --  'O' is connected too --> dont change to 'X' region.
# 
# other than the boundary and region directly connected to it --> dont change.
# 
#  other than the above --> change remaining to 'X' region 
# 
# 


# Approach  using the BFS/DFS 

# 
#   BFS 
#       1. 1st find all the boundary 'O' region --> ( 1st row , 1st col , last row , last col ) --> insert to the queue.
#       2. after that we have to process the queue.
#       3. we check the 4 directions to each cell -> if 'O' region is present --> insert to the queue.
#       4. after all the process -> check again in the matrix --> if 'O' region left in the matrix ---> change to the 'X" Region 
# 
# 
#       DFS approach is also same as BFS 


# BFS Approach 
def surrounded_regions(board):
    rows = len(board)
    cols = len(board[0])
    
    from collections import deque
    queue = deque()
    visited = set()
    
    directions = [
        (0,1),
        (0,-1),
        (1,0),
        (-1,0)
    ]
    
    # find all the '0' regions at the boundaries  of the board  --> and insert to the queue and mark that places as visited
    
    for row in range(rows):
        for col in range(cols):
            if row == 0 or row == rows - 1 or col == 0 or col == cols - 1:
                if board[row][col] == "O":
                    queue.append((row,col))
                    visited.add((row,col))
                    
    # implement the multi-source BFS Approach --> from the 'O' region 
    
    while queue:
        cur_row, cur_col = queue.popleft()
        for dr,dc in directions:
            new_row = dr + cur_row
            new_col = dc + cur_col 
            
            if 0<= new_row < rows and 0<= new_col < cols and board[new_row][new_col] == "O" and (new_row,new_col) not in visited:
                queue.append((new_row,new_col))
                visited.add((new_row,new_col))
                
    # now check for the 'O' region present in the entire matrix other than boundaries --> if yes --> change the 'o' -> 'X" region 
    
    for row in range(rows):
        for col in range(cols):
            if board[row][col] == "O" and (row,col) not in visited:
                board[row][col] = "X"
    return board
board = [
    ["X","X","X","X"],
    ["X","O","O","X"],
    ["X","X","X","X"],
    ["X","X","X","X"],
]
print(surrounded_regions(board))





# DFS Approach 

def surrounded_region(board):
    
    rows = len(board)
    cols = len(board[0])
    
    directions = [
        (0,1),
        (0,-1),
        (1,0),
        (-1,0)
    ]
    visited = set()
    def dfs(row,col):
        visited.add((row,col))
        for dr,dc in directions:
            new_row = dr + row 
            new_col = dc + col 
            if 0<= new_row < rows and 0<= new_col < cols and board[new_row][new_col] == "O" and (new_row,new_col) not in visited:
                visited.add((new_row,new_col))
                dfs(new_row,new_col)
        
    
    for row in range(rows):
        for col in range(cols):
            if row == 0 or row == rows - 1 or col == 0 or col == cols -1:
                if board[row][col] == "O":
                    dfs(row,col)
                    
    for row in range(rows):
        for col in range(cols):
            if board[row][col] == "O" and (row,col) not in visited:
                board[row][col] = "X"
    return board
board = [
    ["X","X","X","X"],
    ["X","O","X","X"],
    ["X","X","X","X"],
    ["X","X","O","O"],
]
print(surrounded_region(board))