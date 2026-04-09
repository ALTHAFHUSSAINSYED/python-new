# Python definition:
'''
CONCEPT: Python Programming Language
=====================================
ANALOGY: Python is like English - simple to understand and widely spoken (used).
While other languages (like C++) are like Latin - powerful but complex.

Python is a high-level, interpreted programming language known for its simplicity,
readability, and versatility. It allows developers to write code with fewer lines
and less complex syntax compared to many other languages. Python is widely used in
various fields such as web development, data science, automation, artificial
intelligence, and more, making it one of the most popular and powerful programming
languages today.
'''

# Total Data Types in Python
'''
CONCEPT: Data Types - The Building Blocks of Programming
=========================================================
ANALOGY: Data types are like containers in a kitchen:
- Integer container stores whole items (apples = 5)
- Float container stores measurable liquids (milk = 2.5 liters)
- String container stores labels (name = "Sugar")
- List container is a shopping cart where you can add/remove items (mutable)
- Tuple container is a sealed package where contents can't change (immutable)

1.) Fundamental Datatypes (Basic building blocks):

    * Integer   → Whole numbers: 5, -10, 0
    * Float     → Decimal numbers: 3.14, -0.5, 2.0
    * Boolean   → True/False values
    * Complex   → Complex numbers: 3+4j

2.) Sequential Datatypes (Ordered collections):

    * Strings    → Text: "Hello" (Immutable - can't change individual characters)
    * Byte       → Raw binary data: b'hello'
    * Byte Array → Mutable byte sequence
    * Range      → Sequence of numbers: range(1,10)

3.) Lists (Collection types):

    * List  → Ordered, changeable collection: [1, 2, 3] (Mutable)
    * Tuple → Ordered, unchangeable collection: (1, 2, 3) (Immutable)

4.) Sets (Unique collections):

    * Set         → Unordered unique items: {1, 2, 3} (Mutable)
    * Frozen Sets → Unchangeable set (Immutable)

5.) Dictionary (Key-Value pairs):

    * Dictionary → Stores data as key:value pairs: {"name": "John", "age": 25}

6.) None Datatype (Represents nothing):

   * None → Special value representing absence of a value (like NULL in other languages)


MUTABILITY CHART (Can it be changed after creation?):
======================================================

Data Type	Mutable or Immutable   Notes
list	   ✅ Mutable	       You can change, append, remove elements [1,2].append(3) ✓
set	       ✅ Mutable	       Can add/remove items {1,2}.add(3) ✓
dictionary ✅ Mutable	       You can change/add/remove key-value pairs {"a":1}["b"]=2 ✓
string	   ❌ Immutable	       "hello"[0] = "H" ❌ not allowed (creates new string instead)
int	       ❌ Immutable	       x = 5 → x = 6 creates a new int object in memory
float	   ❌ Immutable	       Same as int - creates new object when changed
bool	   ❌ Immutable	       True/False are fixed singleton objects
range	   ❌ Immutable	       Acts like a read-only sequence range(5) is fixed
tuple	   ❌ Immutable	       Even if it contains mutable items inside (1,2,3)[0]=5 ❌
frozenset  ❌ Immutable         Like set, but frozen — can't be changed after creation
None	   ❌ Immutable	       Singleton — represents "nothing", always the same object
'''