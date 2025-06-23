user_input = input("Enter the URL Address : ")
Protocol = user_input[:5]
Domain = user_input[12:18]
page = user_input[22:]
print(f"Protocol = {Protocol}\nDomain = {Domain}\nPage = {page}")

#method 2
user_input1 = input("Enter the URL :")
Protocol = user_input1[0:user_input1.find(":")]
dot = user_input1.find(".")
print(dot)
dot2 = user_input1.find(".",dot+1)
print(dot2)
Domain = user_input1[dot+1:dot2]
Page = user_input1[user_input1.find("/",dot2):]
print(f"Protocol = {Protocol}\nDomain = {Domain}\nPage = {page}")

#method 3
user_input1 = input("Enter the URL :")
Protocol = user_input1.split("://")[0]
Domain = user_input1.split(".")[1]
page = user_input1.split("com")[1]
print(f"Protocol = {Protocol}\nDomain = {Domain}\npage : {page}")
