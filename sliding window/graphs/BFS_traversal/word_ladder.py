

def word_ladder(startword,endword,wordlist):
    
    from collections import deque
    queue = deque()
    queue.append((startword,1))
    
    if endword not in wordlist:
        return 0 
    
    word_set = set(wordlist)
    
    word_set.discard(startword)
    
    while queue:
        word,steps = queue.popleft()
        
        if word == endword:
            return steps
        for i in range(len(word)):
            for char in "abcdefghijklmnopqrstuvwxyz":
                new_word = word[:i] + char + word[i+1:]
                
                if new_word in word_set:
                    word_set.discard(new_word)
                    queue.append((new_word,steps+1))
    return 0
startword = "hit"
endword =  "cog"
wordlist = ["hot","dot","dog","lot","log","cog"]

print(word_ladder(startword,endword,wordlist))