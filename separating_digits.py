#prompt user to enter five digits
number = int(input("Enter five digits: "))

#create a variable to store each of the number
remainder = ""

#divide the number by 10 to extract the remainder and the save it to the #variable you want store the numbers into. Divide the number by 10 again.

divided_number = number % 10
remainder = str(divided_number) + " " + remainder 
number = number // 10


divided_number = number % 10
remainder = str(divided_number) + " " + remainder
number = number // 10

divided_number = number % 10
remainder = str(divided_number) + " " + remainder
number = number // 10

divided_number = number % 10
remainder = str(divided_number) + " " + remainder
number = number // 10

print(remainder)










