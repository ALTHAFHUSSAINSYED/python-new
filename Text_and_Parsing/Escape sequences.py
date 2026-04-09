'''
🔤 CONCEPT: Escape Sequences - Special Characters in Strings
=============================================================
ANALOGY: Think of escape sequences like SECRET CODES or keyboard shortcuts in text.
Just like pressing Ctrl+C copies text, \n creates a new line, \t creates a tab space.
The backslash (\) is like saying "Hey Python, the next character has special meaning!"

REAL-WORLD COMPARISON:
- \n → Pressing Enter key on keyboard (new line)
- \t → Pressing Tab key (4 spaces indentation)
- \b → Pressing Backspace key (delete previous character)
- \\ → Typing a literal backslash (C:\Users\file.txt)
- \' → Typing apostrophe in quoted string ("It's working")

KEY ESCAPE SEQUENCES:
✓ \n - New line (move cursor to next line)
✓ \t - Tab (horizontal spacing, usually 4 spaces)
✓ \r - Carriage return (move cursor to line start, overwrite)
✓ \b - Backspace (delete previous character)
✓ \\ - Literal backslash (print actual \ character)
✓ \' - Single quote inside single-quoted string
✓ \" - Double quote inside double-quoted string
✓ \f - Form feed (page break, legacy)
✓ \v - Vertical tab (legacy)
✓ \a - Alert/beep sound
✓ \101 - Octal ASCII code (3 digits) → 'A'
✓ \x41 - Hexadecimal ASCII code → 'A'
'''

#\n -> prints on a new line (newline character - most common escape sequence)
#\r -> carriage return :- it places the strings after the \r to the first place by over writing old first strings.
#     (moves cursor to beginning of line - can overwrite existing text)
#\f -> line feed :- it meant "move to the next page".in modern terminals and editors, it's rarely
# used and often renders differently depending on the environment. (form feed - legacy printer control)
#\b -> backspace :-eliminates the character of before mentioned of \b (deletes previous character)
#\t -> tab : - characters declared after \t will be printed after four spaces. (horizontal tab)
#\v -> vertical :- similar to \f feed .it meant "move to the next page" (vertical tab - legacy)
#\a -> alert :- it gives a beep sound if it runs. (system beep/bell)
#\ -> ignore new line :- just we can as print statement in two line. (line continuation - allows multi-line statements)
#\\ -> to print '\' this symbol in print as a string we have to use '\\' two slashes (literal backslash)
#\' -> quote :- Ajay's -> we can use ' single quote  in the print statement by single quote. (escape single quote)
#\" ->Althaf"Hussain" -> we can use " single quote  in the print statement by double quote (\"). (escape double quote)
#\o -> octal -> AB -> used to alphabets  of asci codes , we have to use only three digits in octa(\o). (octal ASCII code)
#\x -> hexa-decimal -> AB -> used to  get aplhabets of asci codes, (hexadecimal ASCII code)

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