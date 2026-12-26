
#  the word ladder is a question ---> where we have to find out the in the min_steps we can reach to the endword from the startword 

#  to reach that endword --> we change only 'char' in the startword each word --> the new word has to be present in the wordlist 

# then only we can increment the steps + 1 

#  in the queue we store the new_word,steps in the queue

# here the steps count from the startword itself.



def word_ladder(startword,endword,wordlist):
    
    from collections import deque
    queue = deque()
    queue.append((startword,1))         # (start_word,steps)

    #  if the endword not in the wordlist --> return 0 
    if endword not in wordlist:
        return 0 
    
    
    #  make the wordlist into a word_set --> set which helps in fast lookup's.
    word_set = set(wordlist)
    
    # we have to remove the startword/newword --> immediately after finding the in the word_set --> which helps in again pointing to the same word in the wordlist to track
    word_set.discard(startword)
    
    while queue:
        word,steps = queue.popleft()
        
        #  we will return the steps ... when we find the word match to the endword 
        if word == endword:
            return steps
        
        #  this helps generating the new word from the "entire alphabets" by changing the only 1 char at a time.
        for i in range(len(word)):
            for char in "abcdefghijklmnopqrstuvwxyz":
                new_word = word[:i] + char + word[i+1:]
                
                # if new_word is present in the word_set--> immmediately remove from the word_set
                if new_word in word_set:
                    word_set.discard(new_word)
                    
                    # push that new_word into the queue--> by incrementing the steps by '1'
                    queue.append((new_word,steps+1))
                    
    return 0        # return 0 --> means when we did have any possible words from the starting word ---> that match's in the word_list --> so steps formard is '0' ==> so return 0 
startword = "hit"
endword =  "cog"
wordlist = ["hot","dot","dog","lot","log","cog"]

print(word_ladder(startword,endword,wordlist))