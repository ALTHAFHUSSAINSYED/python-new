#regular expression is ued for
#string pattern matching
#string validation or data validation
#generating strings
# text processing which means search and replace the text
#data validation which means check data is in proper format
#Extract information from large text

#pattern matching
pattern = 'and'
word = 'android'
word2 = 'handle'
word3 = 'and'
#pattern matched in all the words above

pattern2 = 'com|org'
s1 = 'www.google.com'
s2 = 'www.python.org'
#pattern2 matched in both s1 nd s2 strings.

pattern3 = '[abcd]'
#this pattern will give the string which contains the four characters in them.

pattern4 = '[abcd]+'
#this pattern will give the strings which contains the same characters more than once

#function used for pattern matching &regular expression
#to use built-in-functions we use modules, we have to import modeule re
#we can import in different ways
#import re
#import re as r -> imported re as r , we can this module in program with the reference of r
#from re import * -> imports everything from the re module

#functions available in re module are :
#compile(pattern,flag = 0) -> used to compile the regular expression and we can this function multiple times after declaration
#validation
# match(pattern,string,flag=0) ->it checks only the beginning of the sentence match
#fullmatch(pattern,string,flag=0) -> it check all the sentence for the match
#search(pattern,string,flag=0) -> it searches the full sentence and just pick only one time of the match.
#findall(pattern,string,flag=0) -> it will find out all the matching strings or sub strings with that pattern
#and it will give list of all matches
#split(pattern,string,maxslip=0,flag =0) -> it will split the string based on the matching

import re
print(re.match('abc','abcdef'))#match

print(re.fullmatch('python','python').group()) # full match

print(re.search('very','python is very easy').span()) # searches for very and give index values of it.

print(re.findall('can','can you can a can as a cancer')) # gives all the can words in the sentence

#Regular expression
#to write regular expression we have
#quantifiers -> it means how much repeatation of the pattern can be allowed.
#quantifiers have some symbols such as :
# + -> 1,more -> pattern 'a+' -> 'aaaa' only a
# pattern [abc]+ anything from a or b or c anytimes
# pattern (abc)+ only abc in sentence eg: abc abc not aabbbcc -> this is invalid
# * -> 0,more -> pattern 'a*' -> '' or 'aaaa'
# ? -> 0,1 -> pattern 'a?' -> '' or 'a' -> not more then one character like pattern '[abc]?', 'abc' -> none
# {m} -> exactly m -> pattern 'a{5}' - > 'aaaaa'
# {m,n} -> from m to n -> n will be infinity iif we give value to n, m=0 -> pattern
# pattern 'a{4,6} -> 'aaaa' or 'aaaaa' or 'aaaaaa'

#combination of all regular expression and qauntifiers

print(re.fullmatch('(abc)?','abc').group())
print(re.findall('[ABC]+',"ABC abc DeaAbcBCfCB"))
print(re.match('(ab)*','abcd').group())

#special characters
#[....] set of possible characters eg: '[a-f] -> any characters b/w a to f '[A-Z][a-z]* -> A'' or Azzrr
#[^...] all characters except in brackets eg : [^a-z] -> should not take except lower case, other are excepted upper case, digits
#. any character except newline -> any one similar character only. '.'+ -> aaa -> new line should not use
# to print only '.' use this -> '\.'+ -> '......'
#^ beginning of a newline [^http.+] -> starting line should start with http eg :- http://www.goggle.com
#$  end of string -> at the end word should be match -> 'com$'
#R|S R or S -> 'com|org' -> study.com | python.org

#write an regular expression to check first name of first letter should be capital and last name first letter should be captial
print(re.fullmatch('[A-Z][a-z]+ [A-Z][a-z]+',"Althaf Hussain").group())

#write an regular expression or pattern for a variable name
print(re.fullmatch('[A-Za-z_][A-Za-z0-9_]*','Word_length').group())

#write an regular expression or pattern for a time
print(re.fullmatch('[012][0-9]:[0-5][0-9]*','23:59').group())

#write an expression or pattern of  domain name.
print(re.fullmatch(r'https://[A-Za-z0-9.-]+\.(com|org)', 'https://WWW.google.com'))
'''
✅ Use r'...' raw string to handle backslashes cleanly.
✅ Literal 'https://' instead of [^https]?:[\\]+ — your original meant "not h/t/t/p/s", which is wrong.
✅ [A-Za-z0-9.-]+ — matches domain like WWW.google
#✅ \. — escape dot before com or org
✅ (com|org) — proper group for domain endings
❌ Removed extra / and . from your original — they were misused
'''
#write an expression or pattern to check the  domain name.
print(re.fullmatch('[A-Za-z]+\.(com|org)$','Google.com'))

#Escape Sequence
#\d -> Digits(0-9)
#\D -> Non=digits[a-zA-z+[...]
#\w -> Alphanumeric [a-zA-z0-9]
#\W -> non-alphanumeric
#\s -> white space  -> \f,\n,\r,\t
#\S -> non-white space
#\A -> starting of a string
#\Z -> end of a string

#print a format of a date with sequence character :
print(re.fullmatch('\d{2}/\d{2}/\d{4}','23/03/2025'))

#write a Escape sequence to check the password strength
print(re.fullmatch('[\w]{8,12}','9912640155aA'))

#write a Escape sequence to check the email
print(re.fullmatch('[\w]+\.?[\w]+@[\w]+\.?(com|org)\Z','althaf.hussainsyed@dxc.com'))

var = 'hello beautiful people'

x = re.findall('pe.{3}e',var)
print(x)
