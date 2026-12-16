

#  here path with a minimum effort is a question we have to find the minimum effort of a hikker to reach destination with minimum efforts 
# 
#  here a grid is given --> starting position is (0,0)
#  and destination postion is --> (m-1,n-1)

#  here for every position we will check the '4' directions (up,down,left,right)
# here minium effort means --> maximum 


#  we have to return the answer when we reached the destination (m-1,n-1) 
# 
#  Here {VVIMP} for each valid position --> we calculate the height difference of each cell and compare with the old effort ..
#  if the old effort is small --> we will return it 
#  other wise if the new_effort is small we will store it in the distance array and heap and return it 


def path_with_minimum_effort(heights):
    import heapq 
    heap = [(0,0,0)]        #[(cur_effort,position)]

    rows = len(heights)
    cols = len(heights[0])
    
    distance = [ [float('inf')]*cols for _ in range(rows)]

    print("empty distance array ",distance)
    
    distance[0][0] = 0
    
    #directions for every posotion 
    directions = [
        (0,1),
        (0,-1),
        (1,0),
        (-1,0)
    ]
    
    while heap:
        cur_effort  , row , col = heapq.heappop(heap)
        
        if cur_effort > distance[row][col]:
            continue
        
        if row == rows - 1 and col == cols - 1:
            return cur_effort
        
        for dr,dc in directions:
            new_row = dr + row
            new_col = dc + col
            
            if 0 <= new_row < rows and 0 <= new_col < cols:
                
                height_difference = abs(heights[row][col] - heights[new_row][new_col])
                
                new_effort = max(cur_effort,height_difference)
                
                if new_effort < distance[new_row][new_col]:
                    distance[new_row][new_col] = new_effort
                    
                    heapq.heappush(heap,(new_effort,new_row,new_col))
                    
                    
                    
    return 0 

heights = [
    [1,2,2],
    [3,8,2],
    [5,3,5]
]
print(path_with_minimum_effort(heights))
        
        