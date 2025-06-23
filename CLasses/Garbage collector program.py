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
import gc
class Person:
    def __init__(self,name):
        self.name = name
P1 = Person("Rohit")
del P1
print(gc.collect())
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