'''
🔍 CONCEPT: Regular Expressions (Regex) - Pattern Matching in Strings
=======================================================================
ANALOGY: Think of regex like a SEARCH FILTER or METAL DETECTOR for text.
Just like a metal detector finds specific metals (gold, silver) in sand,
regex finds specific patterns (emails, phone numbers, dates) in text.

REAL-WORLD COMPARISON:
- Pattern matching → Search bar with filters (find all .pdf files)
- Quantifiers (+, *, ?) → "Find 1 or more", "Find 0 or more", "Find optional"
- Character classes [a-z] → Category filters (find any lowercase letter)
- Special chars (^, $, .) → Position markers (start of line, end of line, any char)
- Validation → Form field checkers (email format, password strength, phone number)

KEY REGEX OPERATIONS:
✓ Pattern matching - Check if string contains pattern
✓ Validation - Verify data format (email, date, phone)
✓ Extraction - Pull specific information from large text
✓ Search and replace - Find and modify text patterns
'''

#regular expression is ued for
#string pattern matching - check if pattern exists in string
#string validation or data validation - verify correct format
#generating strings - create strings matching pattern
# text processing which means search and replace the text
#data validation which means check data is in proper format
#Extract information from large text - find emails, phone numbers, dates

#pattern matching
pattern = 'and'  # Simple string pattern to search for
word = 'android'  # Contains 'and' at beginning
word2 = 'handle'  # Contains 'and' in middle
word3 = 'and'     # Exact match
#pattern matched in all the words above

pattern2 = 'com|org'  # | means OR - match either 'com' or 'org'
s1 = 'www.google.com'  # Ends with .com
s2 = 'www.python.org'  # Ends with .org
#pattern2 matched in both s1 nd s2 strings.

pattern3 = '[abcd]'  # Character class - match any ONE char from [a,b,c,d]
#this pattern will give the string which contains the four characters in them.

pattern4 = '[abcd]+'  # + means 1 or more repetitions
#this pattern will give the strings which contains the same characters more than once

#function used for pattern matching &regular expression
#to use built-in-functions we use modules, we have to import modeule re
#we can import in different ways
#import re                      - Import entire module
#import re as r                 - Import with alias (shorter reference)
#from re import *               - Import all functions directly (not recommended)

#functions available in re module are :
#compile(pattern,flag = 0) -> used to compile the regular expression and we can this function multiple times after declaration
#validation
# match(pattern,string,flag=0) ->it checks only the beginning of the sentence match
#fullmatch(pattern,string,flag=0) -> it check all the sentence for the match
#search(pattern,string,flag=0) -> it searches the full sentence and just pick only one time of the match.
#findall(pattern,string,flag=0) -> it will find out all the matching strings or sub strings with that pattern
#and it will give list of all matches
#split(pattern,string,maxslip=0,flag =0) -> it will split the string based on the matching

import re  # Import regex module

print(re.match('abc','abcdef'))  # Checks if 'abc' at START of string
# Output: <re.Match object> (match found at position 0)

print(re.fullmatch('python','python').group())  # ENTIRE string must match exactly
# .group() extracts matched text - Output: 'python'

print(re.search('very','python is very easy').span())  # Searches ANYWHERE in string
# .span() returns (start_index, end_index) - Output: (10, 14)

print(re.findall('can','can you can a can as a cancer'))  # Find ALL occurrences
# Output: ['can', 'can', 'can', 'can'] - list of all matches

#Regular expression
#to write regular expression we have
#quantifiers -> it means how much repeatation of the pattern can be allowed.
#quantifiers have some symbols such as :
# + -> 1,more -> pattern 'a+' -> 'aaaa' (1 or more 'a')
#    Example: pattern [abc]+ matches 'a', 'aabbcc', 'bca' - any combo of a,b,c (1+ times)
#    Example: pattern (abc)+ matches 'abc', 'abcabc' - entire sequence repeated (NOT 'aabbbcc')
# * -> 0,more -> pattern 'a*' -> '' (empty) or 'aaaa' (0 or more 'a')
# ? -> 0,1 -> pattern 'a?' -> '' or 'a' (0 or 1 occurrence - optional)
#    pattern '[abc]?' matches '', 'a', 'b', or 'c' (not 'abc')
# {m} -> exactly m -> pattern 'a{5}' -> 'aaaaa' (exactly 5 'a's)
# {m,n} -> from m to n -> pattern 'a{4,6}' -> 'aaaa' or 'aaaaa' or 'aaaaaa'
#    If n omitted, n = infinity: 'a{4,}' -> 4 or more 'a's

#combination of all regular expression and qauntifiers

print(re.fullmatch('(abc)?','abc').group())  # ? makes entire 'abc' optional
# Output: 'abc' (pattern found)

print(re.findall('[ABC]+',"ABC abc DeaAbcBCfCB"))  # Find all uppercase sequences
# Output: ['ABC', 'A', 'BC', 'CB'] - finds uppercase letter groups

print(re.match('(ab)*','abcd').group())  # * means 0 or more 'ab' sequences at START
# Output: 'ab' (matches 'ab' at beginning, ignores 'cd')

#special characters
#[....] set of possible characters
#  Example: '[a-f]' -> any single char between a to f
#  Example: '[A-Z][a-z]*' -> Capitalized word (Uppercase start + 0 or more lowercase)
#[^...] all characters EXCEPT in brackets (^ inside [] means NOT)
#  Example: [^a-z] -> NOT lowercase (accepts uppercase, digits, symbols)
#. any character except newline -> any ONE character
#  Example: '.'+ -> matches 'aaa', '123', 'xyz' (any chars except newline)
#  To match literal dot: '\.'+ -> matches '......'
#^ beginning of a string/line
#  Example: '^http.+' -> string must START with 'http'
#  Usage: '^http://www.goggle.com' checks if URL starts with http
#$ end of string/line
#  Example: 'com$' -> string must END with 'com'
#R|S R or S (alternation - OR operator)
#  Example: 'com|org' -> matches either 'com' or 'org'

#write an regular expression to check first name of first letter should be capital and last name first letter should be captial
print(re.fullmatch('[A-Z][a-z]+ [A-Z][a-z]+',"Althaf Hussain").group())
# Pattern breakdown: [A-Z][a-z]+ (Capitalized word) + space + [A-Z][a-z]+ (Another capitalized word)
# Output: 'Althaf Hussain'

#write an regular expression or pattern for a variable name (Python variable rules)
print(re.fullmatch('[A-Za-z_][A-Za-z0-9_]*','Word_length').group())
# Pattern: First char [A-Za-z_] (letter or underscore), then [A-Za-z0-9_]* (letters, digits, underscores)
# Valid: 'my_var', '_private', 'count123' | Invalid: '9var' (starts with digit)

#write an regular expression or pattern for a time (24-hour format HH:MM)
print(re.fullmatch('[012][0-9]:[0-5][0-9]*','23:59').group())
# Pattern: [012] (0,1,2) + [0-9] (any digit) + colon + [0-5] (0-5) + [0-9]* (any digit)
# Matches: 00:00 to 29:59 (accepts invalid 24:00-29:59 - needs refinement)

#write an expression or pattern of domain name.
print(re.fullmatch(r'https://[A-Za-z0-9.-]+\.(com|org)', 'https://WWW.google.com'))
'''
✅ Use r'...' raw string to handle backslashes cleanly.
✅ Literal 'https://' instead of [^https]?:[\\]+ — your original meant "not h/t/t/p/s", which is wrong.
✅ [A-Za-z0-9.-]+ — matches domain like WWW.google
✅ \. — escape dot before com or org (matches literal '.')
✅ (com|org) — proper group for domain endings
❌ Removed extra / and . from your original — they were misused
'''
#write an expression or pattern to check the domain name.
print(re.fullmatch('[A-Za-z]+\.(com|org)$','Google.com'))
# Pattern: letters + literal dot + (com or org) + end of string
# Output: <re.Match object> or None

#Escape Sequence Characters (special meaning in regex)
#\d -> Digits (0-9) - shorthand for [0-9]
#\D -> Non-digits - everything EXCEPT numbers [^0-9]
#\w -> Alphanumeric (word characters) - [a-zA-Z0-9_] (letters, digits, underscore)
#\W -> Non-alphanumeric - symbols, spaces [^a-zA-Z0-9_]
#\s -> White space - spaces, tabs, newlines [\f,\n,\r,\t, ]
#\S -> Non-white space - everything except spaces
#\A -> Starting of a string (same as ^)
#\Z -> End of a string (same as $)

#print a format of a date with escape sequence characters:
print(re.fullmatch('\d{2}/\d{2}/\d{4}','23/03/2025'))
# Pattern: 2 digits / 2 digits / 4 digits (DD/MM/YYYY format)
# Output: <re.Match object> (matches '23/03/2025')

#write a Escape sequence to check the password strength (8-12 characters, alphanumeric)
print(re.fullmatch('[\w]{8,12}','9912640155aA'))
# Pattern: 8 to 12 word characters (letters, digits, underscore)
# Output: <re.Match object> (12 chars, valid)

#write a Escape sequence to check the email format
print(re.fullmatch('[\w]+\.?[\w]+@[\w]+\.?(com|org)\Z','althaf.hussainsyed@dxc.com'))
# Pattern breakdown:
# [\w]+ -> 1+ word chars (username part before @)
# \.? -> optional dot
# [\w]+ -> more word chars
# @ -> literal @ symbol
# [\w]+ -> domain name
# \.? -> optional dot
# (com|org) -> top-level domain
# \Z -> end of string
# Output: <re.Match object> (valid email format)

var = 'hello beautiful people'  # Test string

x = re.findall('pe.{3}e',var)  # Find 'pe' + any 3 chars + 'e'
# Pattern: 'pe' + . (any char) {3} (exactly 3 times) + 'e'
# Matches: 'people' (pe + opl + e)
print(x)  # Output: ['people']

# EXAMPLE PATTERNS:
# Phone: r'\d{3}-\d{3}-\d{4}' → 123-456-7890
# Email: r'[\w.-]+@[\w.-]+\.[\w]{2,}' → user@example.com
# URL: r'https?://[\w.-]+' → http://site.com or https://site.com
# Zip Code: r'\d{5}(-\d{4})?' → 12345 or 12345-6789
