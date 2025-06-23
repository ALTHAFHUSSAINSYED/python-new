# To break the loops we have three types such as :
'''

# * Break : - it used to break the loop,it means we can exit from the loop immediately
              even if the loop not ends by the help of 'break' keyword.
'''

# Break Loop Eg_1 :-
for i in range(1,5):
    if i == 3 :
        break
    print(i)
#output : -
# 1
# 2
# no output loop will stop because i == 3 then the loop will break.

'''
# * Continue : - it is used to skip the current iteration and then continues the execution
                 the remaining iterations with the help of 'continue' keyword.                
'''

# Continue Loop Eg_2 :-
for i in range(1,5):
    if i==3 :
        continue
    print(i)
#output :-
# 1
# 2
# No output for third iteration because condition (i == 3) meets, so this output will skip
# and executes the next iterations so we got next output '4'
# 4

'''
# * Pass : - pass is a null operation or no-op — it literally means "do nothing".
             It's used when a statement is syntactically required, but you don't want 
             to execute any code.

'''
# Pass Loop :-

for i in range(1,5):
    if i==3 :
        pass
    print(i)

#Output :-
# 1
# 2
# 3 -> it prints 3 also because pass keyword do nothing it will not skip or stop's the
#      iteration,if the condition (i == 3)meets,it will execute and the allows to execute
#      next line of code which is print(i).
# 4