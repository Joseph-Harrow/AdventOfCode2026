import z3
#Problem 1
#First thoughts:

#Parse instructions, storing the point described, type of description, and relative points (if needed)
#Loop through all instructions, starrting with SHOVEL and adding dependencies until all are found
#Loop through all needed points, solving via other known points
#Repeat until SHOVEL found
file = "instructions.txt"
raw_instructions = open(file, "r")

#Get all instructions
def parseRaw(raw):
    points = []
    instructs = []
    type = []
    data = []
    for line in raw:
        pre, post = line.split("is")
        points.append(pre.strip())
        instructs.append(post.strip())
    for element in instructs:
        if element[0]=="a":
            x, y = element[3:].split(",")
            type.append("coords")
            data.append([int(x),int(y)])
        elif element[0]=="-" or element[0]=="+":
            type.append("relative")
            shift, point = element.split("from")
            xshift,yshift = shift.strip().split(",")
            data.append([[int(xshift),int(yshift)],point.strip()])
        else:
            type.append("between")
            point1, point2 = element[8:].split(" and ")
            data.append([point1, point2])
    instructions = dict(zip(points,[list(x) for x in zip(type, data)]))
    return instructions

#Get all points on which target depends
def getDependencies(instructions, target):
    dependencies = [target]
    nextDepends = [target]

    while len(nextDepends)>0:
        if instructions[nextDepends[0]][0] == "relative":
            nextDepends.append(instructions[nextDepends[0]][1][1])
            dependencies.append(instructions[nextDepends[0]][1][1])
        elif instructions[nextDepends[0]][0] == "between":
            nextDepends.append( instructions[nextDepends[0]][1][0])
            nextDepends.append( instructions[nextDepends[0]][1][1])
            dependencies.append( instructions[nextDepends[0]][1][0])
            dependencies.append( instructions[nextDepends[0]][1][1])
        nextDepends.remove(nextDepends[0])
    return dependencies

#Find coordinates of point by looping through and solving all dependencies
def findShovel(dependencies, instructions, target):
    coords = dict(zip(dependencies,[[] for x in dependencies]))
    while coords[target]==[]:
        for element in dependencies:
            if coords[element]==[]:
                if instructions[element][0]=="coords":
                    coords[element]=instructions[element][1]
                elif instructions[element][0]=="relative":
                    if coords[instructions[element][1][1]]!=[]:
                        coords[element]=[coords[instructions[element][1][1]][0]+instructions[element][1][0][0],coords[instructions[element][1][1]][1]+instructions[element][1][0][1]]
                else:
                    if coords[instructions[element][1][0]]!=[] and coords[instructions[element][1][1]]!=[]:
                        coords[element]=[(coords[instructions[element][1][0]][0]+coords[instructions[element][1][1]][0])/2,(coords[instructions[element][1][0]][1]+coords[instructions[element][1][1]][1])/2]
    return coords[target]

print("For SHOVEL:")
parsed = parseRaw(raw_instructions)
dependencies = getDependencies(parsed, "SHOVEL")
print(findShovel(dependencies,parsed,"SHOVEL"))

#Problem 2
#First thoughts:

#Find all points referenced in instructions, including those not in first position
#Add reverse methods for those only in second positions
#Add handling for multiple methods for one point?

#Get all labelled points
def findAllPoints():
    allpoints = []
    instructs = []
    extraPoints = []
    foundPoints = parseRaw(open(file, "r"))
    for line in open(file, "r"):
        pre, post = line.split("is")
        allpoints.append(pre.strip())
        instructs.append(post.strip())
        for element in instructs:
            if element[0]=="a":
                continue
            elif element[0]=="-" or element[0]=="+":
                point = element.split("from")[1].strip()
                allpoints.append(point)
            else:
                point1, point2 = element[8:].split(" and ")
                allpoints.append(point1)
                allpoints.append(point2)
    for x in allpoints:
        if x not in extraPoints:
            extraPoints.append(x)
    return extraPoints

#Get all relations reading instructions forward
def parseRawForward(raw):
    points = {}
    for line in raw:
        point, element = line.split("is")
        point=point.strip()
        if point not in points:
            points.update({point:[]})
        element=element.strip()
        if element[0]=="a":
            x, y = element[3:].split(",")
            points[point].append(["coords",[int(x),int(y)]])
        elif element[0]=="-" or element[0]=="+":
            shift, relpoint = element.split("from")
            xshift,yshift = shift.strip().split(",")
            points[point].append(["relative",[[int(xshift),int(yshift)],relpoint.strip()]])
        else:
            point1, point2 = element[8:].split(" and ")
            points[point].append(["between",[point1, point2]])
    return points

#Get all potential extra relations going backwards (there will be duplicates)
def parseReverse(extrapoints, raw):
    points = {}
    for point in extrapoints:
        points.update({point:[]})
    for line in raw:
        firstpoint, element = line.split("is")
        firstpoint=firstpoint.strip()
        element=element.strip()
        if element[0]=="a":
            continue
        elif element[0]=="-" or element[0]=="+":
            shift, relpoint = element.split("from")
            if relpoint.strip() in points:
                xshift,yshift = shift.strip().split(",")
                points[relpoint.strip()].append(["relative",[[-int(xshift),-int(yshift)],firstpoint]])
        else:
            point1, point2 = element[8:].split(" and ")
            if point1 in points:
                points[point1].append(["beyond",[point2, firstpoint]])
            if point2 in points:
                points[point2].append(["beyond",[point1, firstpoint]])
    return points

extra = findAllPoints()
parsedForward = parseRawForward(open(file, "r"))
parsedExtra = parseReverse(extra,open(file, "r"))
fullInstructs = parsedExtra | parsedForward

#Use z3 to solve all simultaneous constraints, and get target coordinate
def findShovelMulti(dependencies, instructions, target):
    vectordict = {}
    s = z3.Solver()
    for element in dependencies:
        vectordict.update({element:[z3.Real(element+"x"),z3.Real(element+"y")]})
        s.add(vectordict[element][0]>0)
        s.add(vectordict[element][1]>0)
    for element in dependencies:
        for instruct in instructions[element]:
            if instruct[0]=="relative":
                s.add(vectordict[element][0]==vectordict[instruct[1][1]][0]+instruct[1][0][0])
                s.add(vectordict[element][1]==vectordict[instruct[1][1]][1]+instruct[1][0][1])
            elif instruct[0]=="between":
                s.add(2*vectordict[element][0]==(vectordict[instruct[1][0]][0]+vectordict[instruct[1][1]][0]))
                s.add(2*vectordict[element][1]==(vectordict[instruct[1][0]][1]+vectordict[instruct[1][1]][1]))
            elif instruct[0]=="beyond":
                s.add(vectordict[element][0]==(-vectordict[instruct[1][0]][0]+2*vectordict[instruct[1][1]][0]))
                s.add(vectordict[element][1]==(-vectordict[instruct[1][0]][1]+2*vectordict[instruct[1][1]][1]))
            elif instruct[0] == "coords":
                s.add(vectordict[element][0]==instruct[1][0])
                s.add(vectordict[element][1]==instruct[1][1])
    if s.check() == z3.sat:
        m = s.model()
        x = m.eval(vectordict[target][0]).as_long()
        y = m.eval(vectordict[target][1]).as_long()
        coord = f'{x},{y}'
        print("For " + target + ":")
        print(coord)
    else:
        print("No solution")

findShovelMulti(extra,fullInstructs,"X")