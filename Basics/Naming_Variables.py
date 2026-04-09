# There are three different types of variable naming conventions in Python
'''
CONCEPT: Variable Naming Conventions
=====================================
ANALOGY: Naming variables is like naming people. Different cultures have different 
naming styles - some capitalize first names, some use full names, some use nicknames.
Similarly, programming has different naming styles for different purposes.

* Camel Case → In this the Variable should contain second word's first letter
  as a capital letter (first letter is lowercase)
  ex: wordNew = 10, userName = "John", totalCount = 5
  USE CASE: Commonly used for variable names and function names

* Pascal Case → In this the variable should contain First Word's first letter and Second
  word's first letter as capital letters (both words start with capital)
  ex: WordNew = 10, UserName = "John", TotalCount = 5
  USE CASE: Commonly used for class names in Python

* Snake_Case → In this the variable should contain all the characters or letters
  as small letters only, with underscores separating words
  ex: word_new = 10, user_name = "John", total_count = 5
  USE CASE: This is the RECOMMENDED style in Python (PEP 8) for variable and function names

Note: Naming Rules in Python (What is NOT ALLOWED):
===============================================
- Giving NUMBER as a starting letter of the variable is not valid
  ex: 6name = "ALTHAF" → ❌ Variable not valid (starts with number)

- Giving any SPECIAL CHARACTER as a starting letter of the variable is not valid
  ex: @althaf = "ALTHAF" → ❌ Variable not valid (starts with special character)

- Giving SPACE between the letters of the variable is not valid
  ex: Althaf Hussain = "ALTHAF" → ❌ Variable not valid (contains space)

VALID Examples:
- name = "ALTHAF" → ✓ Valid
- _name = "ALTHAF" → ✓ Valid (can start with underscore)
- name6 = "ALTHAF" → ✓ Valid (can contain number, but not at start)
- name_surname = "ALTHAF" → ✓ Valid (snake_case - recommended!)

'''