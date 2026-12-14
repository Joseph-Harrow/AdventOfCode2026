import numpy as np
#Problem 1
#First thoughts:

#Get data from file
#loop algorithm until length greater than start+length
#read password
file= open("seed.txt", "r")
raw_info =  []
for line in file:
    raw_info.append(line[:-1])
seed = raw_info[0][6:]
start = int(raw_info[1][15:])
length = int(raw_info[2][16:])

print(seed,start,length)
def generatePassword(seed,start,length,reverse):
    passString = seed
    n = 1
    while len(passString)<start+length:
        stringclip = passString[n-1:2*n-1]
        passString+=stringclip[::-1]
        n+=1
    if reverse==False:
        return passString[start-1:start+length-1]
    else:
        return passString[start-length:start][::-1]
print(generatePassword(seed,start,length,False))

#Problem 1
#First thoughts:

#Naively, just add 100000000000000 to value but passString will become huge

#At step n, string is length (len(seed) + n(n+1)/2)
#Start n is leftover, next n is copied, final n is the copy reverse
#Middle len(seed)+n(n+1)/2-3n uneeded
#At n=14142135, total length is 99,999,998,250,180
#Hence need 1,749,820 into the next step, or 1,749,820 back from the end of the 14142135 step

# Let N be the smallest n s.t L(n)=(len(seed) + n(n+1)/2)>value+length => n(n+1)>2*value+length-len(seed) => n = ceiling((sqrt(4*(2*value+length-len(seed))))/2)
# L(N-1) will be  len(seed) + N(N-1)/2 long, hence need value-L(N-1) into next step
# Therefore need to find "length" number entries going backwards starting at 2N-value+L(N-1)

# Can repeat the above until the index gets too small!

def lngth(n,seed):
    return len(seed) + n*(n+1)/2

#Generate indices where the string repeats
def repeatIndices(seed,start,length,extra):
    value = start + extra
    for i in range(0,4):
        N = np.ceil(np.sqrt((2*value+length-2*len(seed))))
        rep = 2*N - value +lngth(N-1,seed)
        value = rep
        print(rep)

repeatIndices(seed,start,length,10**14)

#Check multiple indices, flipping the string back and forth depending on the number of indices generated
print(generatePassword(seed,26532968,length,True))
print(generatePassword(seed,13580,length,False))
print(generatePassword(seed,288,length,True))
