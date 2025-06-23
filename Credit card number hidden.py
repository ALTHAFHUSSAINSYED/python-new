user_input = input("Enter the credit card number =")
card_part1 = user_input[:4]
card_part2 = user_input[5:9]
card_part3 = user_input[10:14]
card_part4 = user_input[14:19]
print(card_part1.replace("6146","XXXX"),card_part2.replace("6826","XXXX"),card_part3.replace("7279","XXXX"),card_part4)

#method 2
User_input2 = input("Enter the credit card number =")
lastdigits = user_input[15:19]
four = "X" * 4 + " "
print(four * 3+lastdigits)
