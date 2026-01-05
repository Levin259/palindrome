num1=input("Enter a number: ")

if not num1.isdigit():
    print("Please enter digits only")
else:
    number=int(num1)

original_number=number
reversed_number=0

while number > 0:
    digit=number%10
    reversed_number= reversed_number*10+digit
    number//=10

if original_number==reversed_number:
    print(f"{original_number} is a palindrome")
else:
    print(f"{original_number} is not a palindrome")