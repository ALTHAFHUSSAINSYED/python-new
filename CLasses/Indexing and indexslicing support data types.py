#Indexing and Index slicing data types below

'''

Data Type	Indexing Supported	Index Slicing  Mutability  Supported Notes
str	              ✅ Yes	           ✅ Yes	  ❌ No    Strings are sequences
list	          ✅ Yes	           ✅ Yes	  ✅ Yes   Lists are mutable sequences
tuple	          ✅ Yes	           ✅ Yes	  ❌ No    Tuples are immutable sequences
range	          ✅ Yes	           ✅ Yes	  ❌ No    Immutable sequence of numbers
bytearray	      ✅ Yes	           ✅ Yes	  ✅ Yes   Mutable sequence of bytes
long range	      ✅ Yes	           ✅ Yes	  ❌ No    Treated same as range in Python 3+
dict	          ✅ Yes (keys)	       ❌ No	  ✅ Yes   Indexing by key only, not by position
int	              ❌ No	               ❌ No	  ❌ No    Not iterable
float	          ❌ No	               ❌ No	  ❌ No    Not iterable
frozenset	      ❌ No	               ❌ No	  ❌ No    Unordered, no indexing
bool	          ❌ No	               ❌ No	  ❌ No    Not iterable
set	              ❌ No	               ❌ No	  ✅ Yes   Unordered, no indexing
NoneType (None)	  ❌ No	               ❌ No	  ❌ No    Not iterable

'''