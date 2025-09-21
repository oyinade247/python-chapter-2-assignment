#create a variable to save a secret number
favorite_number = 7

#prompt user to guess the secret number
guess = int(input("Guess a number (1-10): " ))

#check if the user guess the number correctly or not and print the output
if(guess == favorite_number):
	print("That's my favorite number")

else:
	print("Nice try,guess again!")