#\n -> prints on a new line
#\r -> carriage return :- it places the strings after the \r to the first place by over writing old first strings.
#\f -> line feed :- it meant "move to the next page".in modern terminals and editors, it's rarely
# used and often renders differently depending on the environment.
#\b -> backspace :-eliminates the character of before mentioned of \b
#\t -> tab : - characters declared after \t will be printed after four spaces.
#\v -> vertical :- similar to \f feed .it meant "move to the next page"
#\a -> alert :- it gives a beep sound if it runs.
#\ -> ignore new line :- just we can as print statement in two line.
#\\ -> to print '\' this symbol in print as a string we have to use '\\' two slashes
#\' -> quote :- Ajay's -> we can use ' single quote  in the print statement by single quote.
#\" ->Althaf"Hussain" -> we can use " single quote  in the print statement by double quote (\").
#\o -> octal -> AB -> used to alphabets  of asci codes , we have to use only three digits in octa(\o).
#\x -> hexa-decimal -> AB -> used to  get aplhabets of asci codes,

print("Hello\n""world !")
#output : -
#Hello
#world !

print('Valid\rSo')
#output : -'Solid' depends on the code editor, but in pycharm output is 'So'.
#it places the strings after the \r to the first place by over writing old first strings.

print('Hello \f world')
#output : - Hello  world,  it meant "move to the next page".in modern terminals and editors, it's rarely
# used and often renders differently depending on the environment.
#output : - Hello
#                world

print('Hello\bWorld')
#output : - HellWorld -> backspace -> eliminates the character of before mentioned of \b

print('Hello\tworld')
#output : - world will print after four spaces.

print('Hello\vworld')
#output :- similar to \f feed .

print('Hello\aworld')
#output : - it gives a beep sound if it runs.

print('Hello\
world')
#output :- just we can as print statement in two line as shown above

print('hello\\world')
#output :- hello\world
# to print '\' this symbol in print as a string we have to use '\\' two slashes in the statement.

print('Ajay\'s')
#output :- Ajay's -> we can use ' single quote  in the print statement by single quote (\').

print('Althaf\"Hussain"')
#output :- Althaf"Hussain" -> we can use " single quote  in the print statement by double quote (\").

print('\101\102')
#output : - AB -> used to alphabets  of asci codes , we have to use only three digits in octa(\o).

print('\x41\x42')
#output :- AB -> used to  get aplhabets of asci codes,