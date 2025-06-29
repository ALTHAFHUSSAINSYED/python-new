'''
#writing a list slicing :

#nested list
l1 = [2,4,6,8,10,12,14]
l1[4] = [5,True]
print(l1[4][1])

l2 = [2,4,6,8,10,12,14]
l2[0] = 5
print(l2)

l3 = [2,4,6,8,10,12,14]
l3[-4:-2] =[5,8,9]
print(l3)

#append
l4 = [2,10,14,18,22]
l4[5:5] = [6,8]
print(l4)
print(l4.index(8))

l5 = [2,10,14,18,22]
l5[3:0:-1] = [6,8] # error will get  attempt to assign sequence of size 2 to extended slice of size 3
#l5[3:0:-1] = [6,8,4] # correct values.
print(l5)

#membership
#in, not in
'''

l1 = [[1,2],3]
l1+[4]
l1.extend([5,6,7])
print(l1)
print([1,2] in l1)

# list comparision

l1 = [2]
l2 = [1,2,3,4]
l3 = [1,2,1]
print(l2>l1)
#in list comparision will be done by comparing individual element
#l1 > l2 > l3 -> l1 has a starting number 2,where as other two lists l2 and l3 has 1
#So,l1 has greatest than l2 and l3

