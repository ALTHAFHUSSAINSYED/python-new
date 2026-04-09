'''
🔁 CONCEPT: When to Use while Loop vs for Loop (Daily Life Examples)
=====================================================================
ANALOGY: Think of loops like WAITING vs COUNTING.
- while loop → Waiting for pizza delivery (don't know when it arrives)
- for loop → Reading 10 pages of a book (you know exact count: 10)

DECISION RULE:
FOR LOOP → You know the exact number of iterations (shopping list, 10 plates)
WHILE LOOP → You DON'T know how many times (wait for coffee, roll dice until 6)

EXAMPLES:
while → Coffee brewing, Battery charging, Dice rolling (condition-based)
for → Shopping list, Blowing candles, Washing plates (count-based)
'''

#when to use while and for loop with daily-life examples

'''

🔁 while Loop vs for Loop – Daily Life Edition
🧠 Quick Rule of Thumb

Use	                                for loop	      while loop
You know how many times	              ✅ Yes	        ❌ No
You don’t know how many times         ❌ No	            ✅ Yes
Controlled by condition	              ❌ No	            ✅ Yes
Controlled by count or collection	  ✅ Yes	        ❌ No

'''
# while loop
#🛒 Daily Life Examples for while :
# 🕒 1. Waiting for Your Coffee Machine to Finish
import time
import random

def coffee_ready():
    return random.choice([True, False])

while not coffee_ready():
    print("preparing.....☕")
    time.sleep(3)  # Keep it small for testing!

print("☕ Coffee is ready...!")




#🎲 2. Rolling a Dice Until You Get a 6
import random
roll = 0
while roll != 6:
    roll = random.randint(1, 6)
    print(f"You rolled: {roll}")

#📱 5. Wait Until Battery Is 100%
battery = 65
while battery < 100:
    print(f"Charging... {battery}%")
    battery += 5

#For loop examples of daily life :
#📦 3. Loop Through Items in a Shopping List
shopping_list = ['milk', 'bread', 'eggs']
for item in shopping_list:
    print(f"Buying {item}")

#🎂 4. Blow Candles from 1 to 5
for i in range(1, 6):
    print(f"Blowing candle {i}")

#🧽 6. Wash 10 Plates
for plate in range(10):
    print("Washing plate", plate + 1)

# 🚀 Launching rocket countdown using for loop

import time

for i in range(5, 0, -1):
    print(f"Launching in {i}...")
    time.sleep(3)  # Wait 1 second between prints

print("🚀 Launch!")

