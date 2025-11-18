import random

random_number = random.randint(1,5)
tries = 0
max_tries = 5

while tries < max_tries:
    usr_inpt = input("Enter your guess")
    user_input = int(usr_inpt)
    if user_input == random_number:
        print("Random number: ",random_number," | user Input : ",user_input ,"Matched")
        break
    else:
        print("Not Matched")
        tries += 1
if tries == max_tries:
    print("Sorry, you've used all your tries. The number was ",random_number)