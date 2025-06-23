import sys

print('hi',85,40.5)
#print statement can have width and seperator as well.
print('hi',85,40.5,sep='-') # print statement with seperator '-'
#note :- whatever the string,integers,decimals are declaring in print statement are known as objects.
# end of line statement
print('hello',end = '\t') # print hello and world on the same line with four spaces b/w.
print('world')
print('hello',end='\n')#print in the new line of world.
print('world')

print('hello world!',sep='*',end = '\n',file=sys.stdout) # to display output on the output system.
print('hello world !',sep = '*',end = '\n',file = sys.stderr) # to display the error in red color.
print('hello world !',sep = ',',end = '\n',file = sys.stdout,flush = True)# used flush when output is struggling to
#print from the buffer state.


#Formatted printing

name = 'Althaf'
age = 25
salary = 72.40

#style 1
print('{}---{}---{}'.format(name,age,salary)) # -> printing by positional arguments

#style 2
print('{1}---{0}---{2}'.format(name,age,salary)) # -> printing by indexes and positional arguments

#style3 using
#placing holder 0,1,2,3.-> index values
# width, precision for float values and flag -> :<,:>,:^,:+,:- means left right centre sentence printing.
# conversion using %d,%x,%f,%o,%s.e.t.c
#print('hello {0fws}'.format(name))
print('hello {0:^15s}'.format(name))
#outpt :-hello     Althaf

#style 4 using by f""
print(f"{name},{age},{salary}")
