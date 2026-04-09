"""
CONCEPT: String vs List Comparison
Documents the key differences between Python strings and lists data structures.
Think of understanding when to use text (strings) vs collections (lists).

ANALOGY: String is like a sealed envelope with text - you can read it but can't change
individual letters. List is like a folder of papers - you can add, remove, or modify
any paper in the collection.

KEY DIFFERENCES:
- Mutability: Strings are IMMUTABLE (can't change), Lists are MUTABLE (can change)
- Content: Strings hold only characters, Lists hold any data type
- Operations: Both support indexing, slicing, concatenation, repetition
"""

# Difference B/W String and List :
'''

 * String :
   * String is immutable  # Can't change individual characters: s="hello"; s[0]='H' → ERROR!
   * In String we cannot change the individual characters directly  # Must create new string
   * String supports indexing,slicing,concatenation and repeatation  # s[0], s[1:3], s+"!" , s*2
   * String is sequence of characters  # Ordered collection of chars: "Python" = 'P','y','t','h','o','n'

 * List :
   * List is a collection of elements  # Can hold multiple items: [1, "hi", 3.14, True]
   * elements in the list are stored in order  # Maintains insertion order: [a, b, c]
   * List can store different data type elements together  # Mixed types allowed: [1, "text", 3.14]
   * List supports indexing,slicing,concatenation and repeatation  # L[0], L[1:3], L+[4], L*2
   * List is mutable  # CAN change: L=[1,2,3]; L[0]=99 → [99,2,3] ✓
   * we can change or modify elements in list  # Add: L.append(4), Remove: L.pop(), Modify: L[1]=10

'''