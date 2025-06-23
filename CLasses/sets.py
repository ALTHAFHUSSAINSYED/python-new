# Sets :

'''

# Sets -> Set is nothing but an unordered collection of items.
  *In the Set every element should must be unique.(there will be no duplicates)
  * Set is mutable, but elements inside the set can't be changed. and we can take [] inside
    a set,because list is a mutable,if we want to change a value in set,we can remove the it and
    we can add a new element,because set is mutable,but element inside it are immutable.
    Set2 = {21,89,72,84,20}
    Set2[0] = 31 # not possible because elements inside set are immutable.
    print(Set2)
  * Frozen Set is immutable -> values cannot be changed.
  * Set declared by using {} each element should be separated by ','
  eg :- Set creation :
        Set = {'Ram', 2, 1, True, 0} #it contains duplicates such as 1 and True
        print(Set)                   # where True = 1, So it prints only '1'.
  eg :- Creation of Empty set :
        Set = set() # empty set.
        print(type(Set))
'''
'''
# Add a single value to existing set :
Set = {24, 2, 32, 44, 0}
Set.add(29) # add takes only argument of value.
print(Set)
# To add multiple values or arguments to existing strings :
Set1 = {32,46,78,29}
Set1.update([78,30,35,24])
print(Set1)
# To remove argument or value from existing set :
Set2 = {21,89,72,84,20}
Set2.discard(89) # need to give existing value of set only not index value.
print(Set2)
Set2 = {21,89,72,84,20}
Set2[0] = 31
print(Set2) # not possible because elements inside set are immutable.
'''
# set operations :
'''
# set operations -> There are of three types of set operations such as.
                    * union sets -> | -> used to combine two sets and remove duplicates.
                    * intersection sets -> & -> used to print common elements of two sets.
                    * differential sets -> - -> used to subtract common elements of two sets.
'''
# union sets :
set1 = {1,2,3,4,5}
set2 ={4,5,6,7,8}
union = set1 | set2 # removes duplicate elements and combines two sets
print(union)
#output : {1, 2, 3, 4, 5, 6, 7, 8}

#Intersection sets :
set3 = {1,2,3,4,5}
set4 = {4,5,6,7,8}
intersect = set3 & set4 # prints only duplicate(common) elements
print(intersect)
#output : {4, 5}

#Difference sets :
set5 = {1,2,3,4,5,6,7}
set6 = {6,7}
difference = set5 - set6 # subtracts common elements and prints remaining elements.
print(difference)
#output : {1, 2, 3, 4, 5}

# Set comparison :

'''
# Set Comparisons -> These are used to compare two or more sets with each other.
                     There are of three types such as :
                     * .issubset() -> prints true if all the elements of subset present in superset.
                     * .issuperset() -> print true if all the elements of superset present in subset.
                     * .isdisjoint() ->
'''
# .issubset()
set7 = {1,2,3,"a","b"}
set8 = {2,"a","c"}
is_subset = set8.issubset(set7) # Subset asks: Am I fully in the other set?
print(is_subset)
# output : False -> because one of the element of subset is not presented in superset.

#issuperset()
set9 = {2,3,4,"x","z"}
set10 = {"x","z",5}
is_superset = set9.issuperset(set10) # 📦 Superset asks: Do I fully contain the other set?
print(is_superset)
# output : False -> because one of the element of subset is not presented in superset.

#isdisjoint()
set11 = {1,"a","c"}
set12 = {"b","f",2}
is_disjoint = set12.isdisjoint(set11)
print(is_disjoint)
#output : True -> print true if there are no common elements when compared to both sets.

