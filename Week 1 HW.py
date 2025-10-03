# bootcamp_tasks.py

# 1. Program to count vowels in a word
def count_vowels():
    word = input("Enter a word: ").lower()
    vowels = 'aeiou'
    count = 0
    for char in word:
        if char in vowels:
            count += 1
    print("Number of vowels:", count)

# 2. Iterate through animal list and print names in all caps
def print_animals_caps():
    animals = ['tiger', 'elephant', 'monkey', 'zebra', 'panther']
    for animal in animals:
        print(animal.upper())

# 3. Print numbers from 1 to 20 with odd/even status
def print_odd_even():
    for num in range(1, 21):
        if num % 2 == 0:
            print(f"{num} is even")
        else:
            print(f"{num} is odd")

# 4. Check if a string is a palindrome
def check_palindrome():
    s = input("Enter a string: ")
    if s == s[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")

# 5. Function to sum two integers taken as input
def sum_of_integers():
    a = int(input("Enter first integer: "))
    b = int(input("Enter second integer: "))
    print("Sum:", a + b)



# count_vowels()
# print_animals_caps()
# print_odd_even()
# check_palindrome()
# sum_of_integers()
