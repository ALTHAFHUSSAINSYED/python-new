'''
CONCEPT: Iterables and Iterators in Python
===========================================
ANALOGY: Think of a playlist and a music player:
- Iterable (playlist) = Collection of songs you CAN play through
- Iterator (music player) = Device that plays songs ONE AT A TIME and remembers which song is next

Iterable: Any Python object that can be looped over (has __iter__() method)
         Examples: list, tuple, string, set, dict
         
Iterator: Object that keeps track of position and returns next value (has __iter__() and __next__())
         You get an iterator by calling iter() on an iterable
         
Key Difference:
- Iterable: "I have items you can loop through" (the collection)
- Iterator: "I'm currently at item #3, next is item #4" (the position tracker)
'''

# iterable and iterator.

'''
* iterable : -> An iterable is any Python object that can be looped over
                (like in a for loop).It must have a method called __iter__() that
                returns an iterator.
                Examples of iterables: list, tuple, string, set, dict, etc.
                ex : fruits = ['apple', 'banana', 'cherry']  # This is an iterable


* python object -> An object in Python is basically a piece of data with built-in behavior —
                   it knows what it can do and how to do it.
                   A number like 10 → is an object
                   A string like "hello" → is an object
                   A list like [1, 2, 3] → is an object
                   Even a function or a class → also objects
                   "An iterable is any Python object that can return an iterator
                   (using __iter__())",
                   we mean:
                   That "thing" (e.g., list, string, tuple) must be an object that has
                   a special built-in method called __iter__().
                   If it has that method, then Python says: ✅ "Yes, this object is iterable!"
                   ex : fruits = ['apple', 'banana', 'cherry']
                        print(type(fruits))
                        This will print:
                        <class 'list'>
                        That means fruits is an object of the class list.
                        Term	              Meaning
                        Python object	      Anything created in Python (data,
                                              structure, function, etc.)
                        Iterable object	      A Python object that has a method
                                              called __iter__() and can be looped through


* iterator : -> An iterator is an object that keeps track of where you are during
                iteration and returns the next value when you ask for it.
                It has two main methods:
                *__iter__() – returns the iterator object itself.
                *__next__() – returns the next item or raises StopIteration if there
                are no more items.
                .You get an iterator by calling iter() on an iterable.
                ex:fruits = ['apple', 'banana', 'cherry']
                   fruits_iterator = iter(fruits)   # This is an iterator
                   print(next(it))  # Output: apple

Iterable : ->	An object that can return an iterator using __iter__()
Iterator : -> 	An object that can be used to get values one at a time using __next__()

'''

Fruits = ["Apple", "Banana", "Mango", "PAPAYA"]  # iterable - list of fruits (collection)
# ANALOGY: Playlist with 4 songs
# Fruits is an iterable because it has __iter__() method

Fruit_iterator = iter(Fruits)  # iterator - call iter() to get iterator from iterable
# iterator must have iter() and next() both methods
# ANALOGY: Music player ready to play the playlist, starting at song #1

print(next(Fruit_iterator))  # next() function to move from one element to other
# Returns "Apple" (first item), iterator now points to second item
# ANALOGY: Playing song #1, player advances to song #2

print(next(Fruit_iterator))  # Returns "Banana" (second item), advances to third
# ANALOGY: Playing song #2, player advances to song #3

print(next(Fruit_iterator))  # Returns "Mango" (third item), advances to fourth
# ANALOGY: Playing song #3, player advances to song #4

print(next(Fruit_iterator))  # Returns "PAPAYA" (fourth item), iterator exhausted
# ANALOGY: Playing song #4, playlist finished
# Next call to next() would raise StopIteration exception (no more items)

# Example of iterator and iterable  of for loop:

Fruits = ["Apple", "Banana", "Mango", "PAPAYA"]  # iterable - the collection
# ANALOGY: Playlist (the song collection)

for item in Fruits:  # for loop creates iterator automatically (hidden)
    # Python internally calls: Fruit_iterator = iter(Fruits)
    # Then repeatedly calls: item = next(Fruit_iterator)
    # ANALOGY: Music player automatically playing through entire playlist
    print(item)  # prints each fruit one by one
    # Equivalent to calling next() repeatedly until StopIteration

'''
*In the above for loop example program The iterator is hidden — Python automatically 
calls iter(fruits) behind the scenes.

*That iterator object goes through the list one item at a time using 
its __next__() method.

*So even though we don't see it, the for loop is doing this in the background:
    fruits_iterator = iter(Fruits)  # Create iterator
    while True:
        try:
            item = next(fruits_iterator)  # Get next item
            print(item)  # Process item
        except StopIteration:  # No more items
            break  # Exit loop

hasattr() means -> has attribute -> It's a built-in Python function used to check whether 
                           an object has a specific attribute (like a method or variable). 

'''
print(hasattr(Fruits, '__iter__'))  # Output: True
# Checks if Fruits list has __iter__() method
# True means it's an iterable (can be looped over)
# ANALOGY: Checking if device can play playlists (has play button)

# Key Takeaways:
# 1. Iterable = Collection that CAN be iterated (list, tuple, string, etc.)
# 2. Iterator = Object that DOES the iteration (tracks position, returns next item)
# 3. iter() converts iterable to iterator
# 4. next() gets next item from iterator
# 5. for loop uses iterator automatically behind the scenes

