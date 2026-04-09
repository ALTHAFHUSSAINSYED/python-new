'''
CONCEPT: Loop Control Statements - break, continue, pass
=========================================================
ANALOGY: Think of a loop like walking through a hallway with doors:
- break: You see a "Emergency Exit" sign and immediately leave the hallway (stop loop)
- continue: You skip a door (skip current iteration) but keep walking to next doors
- pass: You see a door but just acknowledge it and keep walking (do nothing, placeholder)

These three keywords control loop execution flow.
'''

# To break the loops we have three types:

'''
1. BREAK Statement
==================
* Break: Used to break/exit the loop immediately, even if the loop hasn't finished
         all iterations. Once break is executed, loop terminates completely.
'''

# Break Loop Example 1:
for i in range(1, 5):  # Loop should run for i = 1, 2, 3, 4
    if i == 3:  # When i becomes 3
        break  # EXIT the loop immediately! (stops everything)
    print(i)  # This won't execute when i = 3 or after

# Output:
# 1
# 2
# (no output for 3 and 4 because loop breaks when i == 3)

'''
2. CONTINUE Statement
=====================
* Continue: Used to skip the CURRENT iteration only, then continues with the
            remaining iterations. It doesn't exit the loop, just skips one round.
'''

# Continue Loop Example 2:
for i in range(1, 5):  # Loop runs for i = 1, 2, 3, 4
    if i == 3:  # When i becomes 3
        continue  # SKIP the rest of this iteration (don't print 3), go to next iteration
    print(i)  # This won't execute when i = 3, but WILL for i = 4

# Output:
# 1
# 2
# (no output for 3 because continue skips it, but loop continues...)
# 4 ← Loop continues after skipping 3!

'''
3. PASS Statement
=================
* Pass: A null operation or no-op — it literally means "do nothing".
        Used when a statement is syntactically required (Python expects indented code),
        but you don't want to execute any code yet. It's a placeholder.
'''

# Pass Loop Example 3:
for i in range(1, 5):  # Loop runs for i = 1, 2, 3, 4
    if i == 3:  # When i becomes 3
        pass  # Do NOTHING (placeholder) - just continue to next line
    print(i)  # This WILL execute for ALL values including i = 3

# Output:
# 1
# 2
# 3 ← prints 3 also because pass does nothing, allows execution to continue
# 4

# SUMMARY:
# break    → "Stop everything! Exit the loop now!"
# continue → "Skip this one, move to next iteration"
# pass     → "I'm here but doing nothing (placeholder)"