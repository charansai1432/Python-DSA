def pacificAtlantic(heights):

        rows = len(heights)
        cols = len(heights[0])

        pacific = [[False] * cols for _ in range(rows)]
        atlantic = [[False] * cols for _ in range(rows)]

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        def dfs(row, col, visited):

            visited[row][col] = True

            for dr, dc in directions:

                new_row = row + dr
                new_col = col + dc

                if (0 <= new_row < rows and
                    0 <= new_col < cols and
                    not visited[new_row][new_col] and
                    heights[new_row][new_col] >= heights[row][col]):

                    dfs(new_row, new_col, visited)

        # Pacific Ocean: top row and left column
        for col in range(cols):
            if not pacific[0][col]:
                dfs(0, col, pacific)

        for row in range(rows):
            if not pacific[row][0]:
                dfs(row, 0, pacific)

        # Atlantic Ocean: bottom row and right column
        for col in range(cols):
            if not atlantic[rows - 1][col]:
                dfs(rows - 1, col, atlantic)

        for row in range(rows):
            if not atlantic[row][cols - 1]:
                dfs(row, cols - 1, atlantic)

        # Find cells reachable from both oceans
        result = []

        for row in range(rows):
            for col in range(cols):

                if pacific[row][col] and atlantic[row][col]:
                    result.append([row, col])

        return result
heights =  [
    [1,2,2],
    [3,2,3],
    [2,4,5]
]
print(pacificAtlantic(heights))



# practising again to remember the logic 

def pacific_atlantic_water_flow(heights):
    rows = len(heights)
    cols = len(heights[0])
    
    
    #  here the pacific and atlantic acts as a visited array okk 
    pacific = set()
    atlantic = set()
    
    
    # explore the all 4 directions for a current cell 
    directions = [
        (0,1),
        (0,-1),
        (1,0),
        (-1,0)
    ]
    
    def dfs(row,col,visited):
        visited.add((row,col))
        
        for dr,dc in directions:
            new_row = dr  + row
            new_col = dc + col 
            
            # checking a valid current cell --> that validates the given condition --> if valid we will again the corresponding neighbour of that and continues till the end.
            if 0<= new_row < rows and 0<= new_col < cols and (new_row,new_col) not in visited and heights[new_row][new_col] >= heights[row][col]:
                dfs(new_row,new_col,visited)
    
    
    # pacific flow --> col is fixed --> so row(1st) is moving to right side 
    for row in range(rows):
        if (row,0) not in pacific:
            dfs(row,0,pacific)
            
    # pacific flow --> row is fixed --> so col(left) is moving towards down 
    
    for col in range(cols):
        if (0,col) not in pacific:
            dfs(0,col,pacific)
            
    # atlantic flow --> last col is fixed --> so last(row) is moving 
    
    for row in range(rows):
        if (row,cols - 1 ) not in atlantic:
            dfs(row,cols - 1 , atlantic)
            
    # atlantic flow --> last row is fixed --> so last(col) is moving (towards down)
    
    for col in range(cols):
        if (rows -1 , col) not in atlantic:
            dfs(rows-1,col,atlantic)
            
    result = []
    
    # checking where this two atlantic and pacific water flow meet or mix there we have to return the index
    
    for row in range(rows):
        for col in range(cols):
            if (row,col) in pacific and (row,col) in atlantic:
                result.append([row,col])
    return result
heights= [
    [1,2,2],
    [3,2,3],
    [2,4,5]
]
print(pacific_atlantic_water_flow(heights))