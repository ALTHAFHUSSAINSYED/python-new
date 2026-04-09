"""
CONCEPT: Indexing and Slicing Support Matrix
Reference table showing which Python data types support indexing and slicing operations.
Think of this as a compatibility chart for accessing elements by position.

ANALOGY: Like a feature comparison chart for cars - which models have GPS (indexing),
sunroof (slicing), or can be modified (mutability). Some data types support these
features, others don't.

KEY INSIGHTS:
- Sequences (str, list, tuple, range) support both indexing and slicing
- Unordered types (set, frozenset) have NO indexing (no concept of "first" item)
- Dictionaries use keys for access, not numeric positions
- Scalar types (int, float, bool) are not collections, so no indexing
"""

#Indexing and Index slicing data types below

'''

Data Type	Indexing Supported	Index Slicing  Mutability  Supported Notes
str	              ✅ Yes	           ✅ Yes	  ❌ No    Strings are sequences (s[0], s[1:3] work)
list	          ✅ Yes	           ✅ Yes	  ✅ Yes   Lists are mutable sequences (L[0]=99 allowed)
tuple	          ✅ Yes	           ✅ Yes	  ❌ No    Tuples are immutable sequences (t[0] works, t[0]=99 fails)
range	          ✅ Yes	           ✅ Yes	  ❌ No    Immutable sequence of numbers (r[0], r[1:5] work)
bytearray	      ✅ Yes	           ✅ Yes	  ✅ Yes   Mutable sequence of bytes (ba[0]=65 allowed)
long range	      ✅ Yes	           ✅ Yes	  ❌ No    Treated same as range in Python 3+
dict	          ✅ Yes (keys)	       ❌ No	  ✅ Yes   Indexing by key only (d['key']), not position (d[0] fails unless 0 is a key)
int	              ❌ No	               ❌ No	  ❌ No    Not iterable (42[0] makes no sense)
float	          ❌ No	               ❌ No	  ❌ No    Not iterable (3.14[0] invalid)
frozenset	      ❌ No	               ❌ No	  ❌ No    Unordered, no indexing (no "first" element)
bool	          ❌ No	               ❌ No	  ❌ No    Not iterable (True[0] invalid)
set	              ❌ No	               ❌ No	  ✅ Yes   Unordered, no indexing (can add/remove but not access by position)
NoneType (None)	  ❌ No	               ❌ No	  ❌ No    Not iterable (None[0] invalid)

'''