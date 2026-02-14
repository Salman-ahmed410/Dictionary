richtownlife_dict = {'affordabillity': 0,'quality of life': 5,'people': 5,'stores': 0,}
print("the original dictionary :" + str(richtownlife_dict))

k = 5

res = 0

for key in richtownlife_dict:
    if richtownlife_dict[key] == k:
        res = res + 1

print("the frequency of k is :" + str(res))        
