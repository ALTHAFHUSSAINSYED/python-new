'''
🗑️ CONCEPT: Automatic Garbage Collection in Python
====================================================
ANALOGY: Think of garbage collection like a SMART TRASH COLLECTOR in your house.
When you throw away trash (delete objects), the collector automatically comes
and removes it without you having to call them. Python's GC works the same way!

REAL-WORLD COMPARISON:
- Memory → Your house with limited space
- Objects → Furniture and items taking up space
- Garbage Collector → Automatic cleaning service
- del statement → Throwing items in the trash bin
- gc.collect() → Calling the cleaning service immediately

HOW IT WORKS:
1. When you create an object, Python allocates memory
2. Python tracks how many variables reference each object (Reference Counting)
3. When no variables reference an object (count = 0), it becomes "garbage"
4. Python's garbage collector automatically removes it and frees memory
5. You don't need to manually free memory like in C/C++!

WHY PYTHON IS CALLED:
- Dynamically Typed → Variable types determined at runtime (no int x declaration needed)
- Robust → Strong memory management + exception handling prevents crashes

GARBAGE COLLECTION TECHNIQUES:
- Reference Counting → Count how many variables point to an object
- Cyclic GC → Detects circular references (A→B→A) and removes them
'''

# What is Automatic Memory Management (Garbage Collection) in Python?

'''

✅ In Python, you don't need to manually free up memory.
✅ Garbage Collection automatically cleans up memory that is no longer being used.

🧠 How it works:
When an object is no longer referenced (no variable is pointing to it),
Python automatically deletes it from memory.
This frees up RAM without you having to do anything.
This process is called Garbage Collection, and it runs automatically.

'''

# 🔥 Simple Example:
import gc  # Import garbage collector module
class Person:  # Define a Person class
    def __init__(self,name):  # Constructor to initialize name
        self.name = name  # Store name as instance variable
P1 = Person("Rohit")  # Create Person object (allocates memory)
del P1  # Delete P1 reference (object becomes garbage)
print(gc.collect())  # Manually trigger garbage collection (returns count of collected objects)
#✅ The object (p1) is created in memory when you call Person("John").
#✅ When you delete p1, the object (not the class) becomes unreferenced and
# Python can clean it from memory.

#interview point of view questions:
'''
Why Python is dynamically :
Python is called dynamically typed because variables don't require an explicit data type 
declaration — the type is decided at runtime.

Why Python is Robust :
It is called robust because it has strong memory management, excellent error handling 
(using exceptions), and a clean, simple syntax that reduces common programming errors.

Python memory management :
In Python, memory management is automatic.
Python uses a technique called Reference Counting + Garbage Collector.
If an object’s reference count becomes 0, it becomes garbage and gets collected.
gc.collect() can be used manually but usually automatic.
When an object is no longer referenced by any variable, the garbage collector 
automatically frees up the memory.This prevents memory leaks and makes Python 
applications more stable without the need for manual memory handling like in C or C++.
Garbage Collection happens on objects, NOT on classes.

'''