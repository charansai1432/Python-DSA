

#  {{VVIMP}} -- > here in this question we have to find the minimum no. of moves required to move from square(1) to destination(target)

#  if ladder is there --> move to its destination --> and update that in the queue

#  if a snake is present --> move to its destination --> and update the queue

#  -1 means here ---> no snake and ladder is present in this square currently 
#  so we can move peacefully --> but it doesn't guarantee the min_moves (asked in the question )

#  why?
#  if ladder are present --> but here (-1) means no ladders right --> we can reach the destination fastly --> with the minimum_moves
#  so it doesn't cause the min_moves 




# BFS approach 

# We will maintain:
# - queue: Stores the current square and number of moves.
# - visited: Prevents us from visiting the same resolved square repeatedly.
# - target: The final square, n*n.
def snake_and_ladders(board):
    
    n = len(board)
    target = n * n  # destination 
    
    from collections import deque
    queue = deque()
    queue.append((1,0))         # (cur_square,moves to reach this square )
    
    visited = set()         # visited array 
    visited.add(1)
    
    
    # this function helps to find out the next postion of a square from the bottom row to up 
    #  and return the (row,col) for that next square 
    def get_position_next_square(next_square):
        row_from_bottom = (next_square - 1) // n
        col = (next_square - 1) % n

        row = n - 1 - row_from_bottom

        if row_from_bottom % 2 == 1:
            col = n - 1 - col

        return row, col
    
    while queue:
        square , moves = queue.popleft()
        
        # if our cur_square is target(destination) --> return moves 
        if square == target:
            return moves
        
        # after a dice is thrown --> which gives the next_square 
        for dice in range(1,7):
            next_square = square + dice
            
            # if that next_square to greater than the target --> we break --> because target is max value in a board .. bigger than target is impossible so we break that iteration.
            if next_square > target:
                break
            
            # for the next_square we to know the position in a board --> get position function helps to find out the next_square position.
            row,col = get_position_next_square(next_square)
            
            # here the next_square (row,col) gives the  position which if doesn't  the '-1' 
            #  then it is valid next_square
            if board[row][col] != -1:
                next_square = board[row][col]
                
            # after finding the next_square --> we will simple insert into the queue & visited array's
            if next_square not in visited:
                visited.add(next_square)
                queue.append((next_square,moves+1))
                
    return -1       # -1 means ---> no snake and ladder is present in this square currently 
board = [
    [-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],
        [-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]
        ]
print(snake_and_ladders(board))
    
