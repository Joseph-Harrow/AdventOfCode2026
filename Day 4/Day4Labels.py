#Problem 1
#First thoughts:

#Check length 1 sequence, then 2, 3 etc up to full length of string
#Pair string with repeated index ie. ??bg?v?? with 12312312 for length 3 case
#Run from start and for non-? char assign to that index
#If index already assigned and not equal, break and go to next length

raw_labels= open("Labels.txt", "r")
labels = []
ConcatLabel = ""
for line in raw_labels:
    labels.append(line[:-1])
    ConcatLabel+=line[:-1]

def minLength(label):
    #Loop through lengths to check, starting with 1
    for checkLength in range(1,len(label)+1):
        printDict=dict.fromkeys(list(range(1,checkLength+1)), "")
        #Loop through characters in label string
        for labelIndex in range(0,len(label)):
            #Skip if "?"
            if label[labelIndex]!="?":
                #Assign current colour to printDict index if empty, break loop if non-empty and non-equal
                if printDict[(labelIndex % checkLength)+1] == "":
                    printDict[(labelIndex % checkLength)+1] = label[labelIndex]
                elif printDict[(labelIndex % checkLength)+1] != label[labelIndex]:
                    break
        else:
            #If loop doesn't break then got to the end and this length works, return
            return checkLength

lengthSum = 0
for label in labels:
    lengthSum += minLength(label)

print("sum: "+str(lengthSum))

#Problem 2
#First thoughts:

#Concatenate lines and run back through minLength

print("Concatenated: "+ str(minLength(ConcatLabel)))