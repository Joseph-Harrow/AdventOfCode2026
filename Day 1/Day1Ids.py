from functools import reduce

raw_ids = open("ids.txt", "r")
valuesDict = {}

for line in raw_ids:
    id_num = int(line.strip())
    
    if valuesDict.get(id_num)==None:
        valuesDict[id_num]=1
    else:
        valuesDict[id_num]+=1

sorted_by_values = dict(sorted(valuesDict.items(), key=lambda item: item[1]))
top_three_values = list(sorted_by_values.keys())[-3:]
top_values_product = reduce(lambda x,y: x*y, top_three_values)

print(top_values_product)

bottom_three_values = list(sorted_by_values.keys())[:3]
bottom_values_product = reduce(lambda x,y: x*y, bottom_three_values)

print(bottom_values_product)