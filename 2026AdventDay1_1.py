##Day 1, Part 1

#read text with data, split on new line as new element in list
with open(r"C:\Users\amcguire\Desktop\Personal\2026AdventDay1_1.txt","r+") as container_list:
    read_list = container_list.read().splitlines()

dict_count = {}

#loop through list, if it has already been counted, add 1 to the count. If not, add it
for l in read_list:
    if l in dict_count:
        #get existing value for key l, add one, update value in dict
        dict_count.update({l:dict_count.get(l)+1})
    else:
        #create key with value 1 if not in dict
        dict_count.update({l:1})

#reverse=True sorts from biggest to smallest
dict_sort = sorted(dict_count, key=dict_count.get, reverse=True)

answer = int(dict_sort[0]) * int(dict_sort[1]) * int(dict_sort[2])
print("Answer 1:",answer)
#183804900

#Day 1, Part 2

#use len(dict_count) to find length of dict.  Subtract one because index = 0 to find end of list, then subtract one more each for 2nd and 3rd least
answer2 = int(dict_sort[len(dict_count)-1])*int(dict_sort[len(dict_count)-2])*int(dict_sort[len(dict_count)-3])
print("Answer 2:",answer2)
#205555632