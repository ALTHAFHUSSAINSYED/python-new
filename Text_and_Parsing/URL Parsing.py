"""
CONCEPT: URL Parser - Extract Protocol, Domain, and Page Components
Demonstrates three approaches to parse a URL into its constituent parts.
Think of dissecting a web address to identify its building blocks.

ANALOGY: Like breaking down a home address - "123 Main St, CityName, State 12345"
has street (123 Main St), city (CityName), state (State), and ZIP (12345). Similarly,
"https://www.google.com/search" has protocol (https), domain (google), page (/search).

EXAMPLE: Input "https://www.google.com/search" →
         Protocol: https
         Domain: google
         Page: /search
"""

# METHOD 1: Fixed index slicing (HARDCODED - only works for specific URL format!)
user_input = input("Enter the URL Address : ")  # Get URL (e.g., "https://www.google.com/page")
Protocol = user_input[:5]  # Extract first 5 chars: "https" (ASSUMES https://)
Domain = user_input[12:18]  # Extract chars 12-18 (HARDCODED position - fragile!)
page = user_input[22:]  # Extract from char 22 onwards (HARDCODED - breaks easily!)
print(f"Protocol = {Protocol}\nDomain = {Domain}\nPage = {page}")

#method 2 - Dynamic parsing using find() (BETTER - works with any URL!)
user_input1 = input("Enter the URL :")  # Get URL
Protocol = user_input1[0:user_input1.find(":")]  # Find first ":" to extract protocol
dot = user_input1.find(".")  # Find first dot position (after www)
print(dot)  # Debug: print dot position
dot2 = user_input1.find(".",dot+1)  # Find second dot position (after domain)
print(dot2)  # Debug: print second dot position
Domain = user_input1[dot+1:dot2]  # Extract between first and second dots
Page = user_input1[user_input1.find("/",dot2):]  # Find "/" after domain, extract rest
print(f"Protocol = {Protocol}\nDomain = {Domain}\nPage = {page}")  # BUG: uses 'page' from method 1!

#method 3 - Using split() (CLEANEST approach!)
user_input1 = input("Enter the URL :")  # Get URL (e.g., "https://www.google.com/search")
Protocol = user_input1.split("://")[0]  # Split by "://" and take first part: "https"
Domain = user_input1.split(".")[1]  # Split by "." and take second part: "google"
page = user_input1.split("com")[1]  # Split by "com" and take second part: "/search"
print(f"Protocol = {Protocol}\nDomain = {Domain}\npage : {page}")
