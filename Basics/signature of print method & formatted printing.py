'''
CONCEPT: Print Function Signature and Formatted Printing
=========================================================
ANALOGY: The print() function is like a customizable printer. You can:
- Change what separates items (sep) → like choosing different dividers
- Change what comes at the end (end) → like choosing to continue on same line or new line
- Choose where to print (file) → like choosing which printer to use
- Control formatting → like choosing font styles and alignments

print() signature: print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)
'''

import sys  # Import sys module to access stdout (standard output) and stderr (standard error)

print('hi', 85, 40.5)  # Basic print: outputs 'hi 85 40.5' with default space separator
# print statement can have width and separator as well
print('hi', 85, 40.5, sep='-')  # print with custom separator '-' → outputs: hi-85-40.5
# note: whatever the strings, integers, decimals are declaring in print statement are known as objects

# end of line statement control
print('hello', end='\t')  # print 'hello' and DON'T go to new line, add tab character (\t = 4 spaces)
print('world')  # prints 'world' on SAME line after 'hello' → output: hello    world
print('hello', end='\n')  # print 'hello' with newline at end (\n = default behavior)
print('world')  # prints 'world' on NEW line → output: hello (newline) world

print('hello world!', sep='*', end='\n', file=sys.stdout)  # Display output to standard output (console)
print('hello world !', sep='*', end='\n', file=sys.stderr)  # Display to standard error (shows in red in some terminals)
print('hello world !', sep=',', end='\n', file=sys.stdout, flush=True)  # flush=True immediately outputs from buffer
# used flush when output is struggling to print from the buffer state (forces immediate display)


# Formatted Printing - Different Styles
'''
CONCEPT: String Formatting Methods
===================================
ANALOGY: Like filling out a form where you have blanks to fill in:
"My name is _____ and I am _____ years old" → "My name is John and I am 25 years old"
'''

name = 'Althaf'  # String variable
age = 25  # Integer variable
salary = 72.40  # Float variable

# Style 1: Positional arguments using .format()
print('{}---{}---{}'.format(name, age, salary))  # → prints: Althaf---25---72.4
# Empty braces {} are replaced by arguments in order

# Style 2: Index-based formatting using .format()
print('{1}---{0}---{2}'.format(name, age, salary))  # → prints: 25---Althaf---72.4
# {1} gets 2nd argument (age), {0} gets 1st (name), {2} gets 3rd (salary)

# Style 3: Advanced formatting with placeholders
# Syntax: {index:flag width type}
# flag: < (left), > (right), ^ (center)
# width: number of characters
# type: s (string), d (decimal), f (float), x (hex), o (octal)
# print('hello {0fws}'.format(name))  # INCORRECT SYNTAX (commented out)
print('hello {0:^15s}'.format(name))  # → prints: 'hello     Althaf    ' (centers 'Althaf' in 15 characters)
# {0:^15s} means: argument 0, centered (^), width 15, string type (s)
# output: hello     Althaf     (Althaf centered in 15 char space)

# Style 4: f-strings (formatted string literals - Python 3.6+) - RECOMMENDED!
print(f"{name},{age},{salary}")  # → prints: Althaf,25,72.4
# f-string allows direct variable insertion inside {} (most readable and modern way!)
