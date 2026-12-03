import math
#Problem 1
#First thoughts:

#Load forest into matrix, each line in new list
#Check through each line left to right until hitting a tree, then check until another tree in line
#Check the other two corners needed for a square, if trees present then add 1 to squares
#Repeat until end of line, repeat this for each tree in line
#Repeat above for all lines in matrix


raw_forest = open("forest.txt", "r")
forest = []
for line in raw_forest:
    forest.append(line[:-1])

def straightSquares(forest):
    squares = 0
    for y in range(0,len(forest)):
        row_trees = []
        for x in range(0,len(forest[0])):
            if forest[y][x] == "#":
                row_trees.append(x)
        for tree in range(0,len(row_trees)-1):
            topright = row_trees[tree]
            for remaintree in range(tree+1,len(row_trees)):
                topleft = row_trees[remaintree]
                distance = topleft-topright
                if y+distance<len(forest):
                    if forest[y+distance][topright]=="#" and forest[distance+y][topleft]=="#":
                        squares += 1
    return squares

print(straightSquares(forest))
#Problem 2
#First thoughts:

#Create array of all tree positions - can adapt above code
#Loop through all pairs
#Get positions of other two corners, aiming towards bottom 
#check if on board first and if either have already been looped through
#Check if both other positions have trees, if so add to count

def treePositions(forest):
    trees = []
    for y in range(0,len(forest)):
        for x in range(0,len(forest[0])):
            if forest[y][x] == "#":
                trees.append([x,y])
    return trees

def onBoard(x,y):
    if x<0 or y<0:
        return False
    elif x > len(forest) or y > len(forest[0]):
        return False
    else:
        return True

def diagSquares(forest):
    squares = 0
    treeArray = treePositions(forest)

    for i in range(0,len(treeArray)-1):
        firstPos=treeArray[0]
        checkArray = treeArray.copy()
        while len(checkArray)>0:
            secondPos = checkArray[0]
            if firstPos[0]<secondPos[0]:
                thirdPos = [secondPos[0]-secondPos[1]+firstPos[1],secondPos[1]+secondPos[0]-firstPos[0]]
                fourthPos = [firstPos[0]+firstPos[1]-secondPos[1],firstPos[1]+secondPos[0]-firstPos[0]]
            elif firstPos[0]>secondPos[0]:
                thirdPos = [secondPos[0]+secondPos[1]-firstPos[1],secondPos[1]-secondPos[0]+firstPos[0]]
                fourthPos = [firstPos[0]-firstPos[1]+secondPos[1],firstPos[1]-secondPos[0]+firstPos[0]]
            else:
                checkArray.remove(secondPos)
                continue
            if onBoard(thirdPos[0],thirdPos[1]) and onBoard(fourthPos[0],fourthPos[1]):
                if thirdPos in treeArray and fourthPos in treeArray:
                    squares+=1
                    checkArray.remove(fourthPos)
            checkArray.remove(secondPos)
        treeArray.remove(firstPos)   
    return squares

print(diagSquares(forest))