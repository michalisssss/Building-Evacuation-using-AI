import copy
import sys 

#limits recursions  
sys.setrecursionlimit(10**6) 

def main():
    
    #definition of initial state
    state = [0, 9, 4, 12, 7, 0] 

    #definition of desired state
    goal = [5, 0, 0, 0, 0, 0]

    #user input
    method = input("Enter desired search method (DFS/BFS/BESTFS): ")
    if method not in ['DFS', 'BFS', 'BESTFS']:
        print("Invalid search method. Exiting...\n")
        return

    #search initialization
    find_solution(make_front(state), make_queue(state), [], goal, method)

#creation of front (stores only the initial state)
def make_front(state):
    return [state]

#creation of queue
def make_queue(state):
    return [[state]] #double brackets due to it being a list of lists

def find_solution(front, queue, closed, goal, method):
    
    #if front is empty then the search is completed - no solution found
    if not front:
        print('Error, no solution found...')
    
    #if front's first element is in closed then recursion happens (find_solution is called by itself)
    elif front[0] in closed:
        new_front = copy.deepcopy(front)
        new_front.pop(0)
        new_queue = copy.deepcopy(queue)
        new_queue.pop(0)
        find_solution(new_front, new_queue, closed, goal, method)
    
    #if front's first element is the goal then the search is completed - solution found
    elif front[0] == goal:
        print('Goal Found!\nNumber of steps: ', len(queue), "\nFinal path length: ", len(queue[0]))
        print("Front:", front[0])
        print("Queue:", queue[0])
    
    #if front's first element is not in closed, it gets added to closed
    else:
        #front's first element gets stored in closed
        closed.append(front[0])

        #front's first element has children and they are added in front
        front_copy = copy.deepcopy(front)
        front_children = expand_front(front_copy, method)

        queue_copy = copy.deepcopy(queue)
        queue_children = extend_queue(queue_copy, method)

        closed_copy = copy.deepcopy(closed)

        #Recursion (find_solution is called by itself)
        find_solution(front_children, queue_children, closed_copy, goal, method)


def expand_front(front, method): 

    #DFS algorithm
    if method == 'DFS':        
        if front:
            print("Front:", front, "\n")
            
            #pop the first node of front
            node = front.pop(0)

            #find current node's children
            for child in find_children(node):
                front.insert(0, child) #insert children to the front of the list so as to the last child added will be the first child to be explored

    #BFS algorithm
    elif method == 'BFS':
        if front:
            print("Front:", front, "\n")

            #pop the first node of front
            node = front.pop(0)

            #find current node's children
            for child in find_children(node):    
                front.append(child) #append children to the end of the list so as to completely explore the current depth before moving on to the next one

    #BestFS algorithm
    elif method == 'BESTFS':    
        if front:
            print("Front:", front, "\n")
            
            #pop the first node of front
            node = front.pop(0)

            #find current node's children
            for child in find_children(node):
                front.insert(0, child) #insert children to the front of the list so as to the last child added will be the first child to be explored
            front.sort(key = heuristic)
        
    return front

def extend_queue(queue, method):
    
    #DFS algorithm
    if method=='DFS':
        print("Queue:", queue, "\n")

        #pop first node from queue
        node = queue.pop(0)
        queue_copy = copy.deepcopy(queue)

        #find children of the last node
        children = find_children(node[-1])

        #add child to the front of the queue in the path
        for child in children:
            path = copy.deepcopy(node)
            path.append(child)
            queue_copy.insert(0, path)
    
    #BFS algorithm
    elif method == 'BFS':
        print("Queue:", queue, "\n")

        #pop first node from queue
        node = queue.pop(0)
        queue_copy = copy.deepcopy(queue)

        #find children of the last node in the path
        children = find_children(node[-1])

        #add child to the end of the queue
        for child in children:
            path = copy.deepcopy(node)
            path.append(child)
            queue_copy.append(path)  

    #BestFS algorithm
    elif method == 'BESTFS':
        print("Queue:", queue, "\n")

        #pop first node from queue
        node = queue.pop(0)
        queue_copy = copy.deepcopy(queue)

        #find children of the last node
        children = find_children(node[-1])

        #sort based on heuristic criterion (in reverse order so as to prioritize paths that are closer to the goal)
        children.sort(key=heuristic, reverse=True) 
        
        #add child to the front of the queue in the path
        for child in children:
            path = copy.deepcopy(node)
            path.append(child)
            queue_copy.insert(0, path)

    return queue_copy

#find_children function
def find_children(state):
    
    #list to store children
    children=[]
    
    #deepcopy creation for each floor so as to the modifications of one floor's state does not affect other floors' states
    floor1_state = copy.deepcopy(state)
    floor2_state = copy.deepcopy(state)
    floor3_state = copy.deepcopy(state)
    floor4_state = copy.deepcopy(state)
    floor5_state = copy.deepcopy(state)
    
    #finding children
    floor1_child = go_to_floor1(floor1_state)
    if floor1_child != None: 
        children.append(floor1_child) #if there is a child, append the list

    floor2_child = go_to_floor2(floor2_state)
    if floor2_child != None: 
        children.append(floor2_child) #if there is a child, append the list

    floor3_child = go_to_floor3(floor3_state)
    if floor3_child != None: 
        children.append(floor3_child) #if there is a child, append the list

    floor4_child = go_to_floor4(floor4_state) 
    if floor4_child != None: 
        children.append(floor4_child) #if there is a child, append the list

    floor5_child = go_to_floor5(floor5_state)
    if floor5_child != None:
        children.append(floor5_child) #if there is a child, append the list

    return children #return list of children

#transition operators
def go_to_floor1(state):
    if state[5] < 8 and state[1] > 0: #if elevator isn't full and there are people on the first floor
        if state[1] > 8 - state[5]:
            new_state = [1] + [state[1] + state[5] - 8] + [state[2]] + [state[3]] + [state[4]] + [8]
        else:
            new_state = [1] + [0] + [state[2]] + [state[3]] + [state[4]] + [state[1] + state[5]]
        return new_state
  
def go_to_floor2(state):
    if state[5] < 8 and state[2] > 0: #if elevator isn't full and there are people on the second floor
        if state[2] > 8 - state[5]:
            new_state = [2] + [state[1]] + [state[2] + state[5] - 8] + [state[3]] + [state[4]] + [8]
        else:
            new_state = [2] + [state[1]] + [0] + [state[3]] + [state[4]] + [state[2] + state[5]]
        return new_state
  
def go_to_floor3(state):
    if state[5] < 8 and state[3] > 0: #if elevator isn't full and there are people on the third floor
        if state[3] > 8 - state[5]:
            new_state = [3] + [state[1]] + [state[2]] + [state[3] + state[5] - 8] + [state[4]] + [8]
        else:
            new_state = [3] + [state[1]] + [state[2]] + [0] + [state[4]] + [state[3] + state[5]]
        return new_state
 
def go_to_floor4(state):
    if state[5] < 8 and state[4] > 0: #if elevator isn't full and there are people on the fourth floor
        if state[4] > 8 - state[5]:
            new_state = [4] + [state[1]] + [state[2]] + [state[3]] + [state[4] + state[5] - 8] + [8]
        else:
            new_state = [4] + [state[1]] + [state[2]] + [state[3]] + [0] + [state[4] + state[5]]
        return new_state
    
def go_to_floor5(state):
    if state[5] == 8 or state[1] == state[2] == state[3] == state[4] == 0: #if elevator is full or there aren't people on any floor
        new_state = [5] + [state[1]] + [state[2]] + [state[3]] + [state[4]] + [0]
    else:
        new_state = None
    return new_state

#heuristic criterion of BestFS - how many people are left
def heuristic(state):
    return state[1] + state[2] + state[3] + state[4]
               
if __name__ == "__main__":
    main()