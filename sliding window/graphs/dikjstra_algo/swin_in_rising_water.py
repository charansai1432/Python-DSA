

def swim_in_rising_water(grid):
    n = len(grid)
    rows = len(grid)
    cols = len(grid[0])
    distance = [[float('inf')]*cols for _ in range(rows)]
    
    distance[0][0] = grid[0][0]
    
    import heapq
    heap = [(grid[0][0], 0, 0)]
    
    directions = [
        (0,1),
        (0,-1),
        (1,0),
        (-1,0)
    ]
    while heap:
        cur_time, row, col = heapq.heappop(heap)
        
        if cur_time > distance[row][col]:
            continue
        
        if row == rows - 1 and col == cols - 1:
            return cur_time
        
        for dr,dc in directions:
            new_row = dr + row
            new_col = dc + col 
            
            if 0<= new_row < rows and 0 <= new_col < cols:
                
                next_time = max(cur_time,grid[new_row][new_col])
                
                if next_time < distance[new_row][new_col]:
                    
                    distance[new_row][new_col] = next_time
                    
                    heapq.heappush(heap,(next_time,new_row,new_col))
    return -1 
grid = [
    [0, 2, 1],
    [3, 5, 2],
    [4, 6, 7]
]
print(swim_in_rising_water(grid))