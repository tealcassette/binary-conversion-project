#okay so using .split() and a for loop, we convert the binary number to a list
#then, we go through each element of the list(0-len(list)) (for digit in list) and if it's a 1, we add 2^(num) to 
##decimal 
##and liek for that we'll also have a variable num that'll increase by 1 each time

binary = input("Enter your binary number: ")

num_list = [int(digit) for digit in binary]

num = 0

decimal = 0

for digit in reversed(num_list):
    if digit == 1:
        decimal += 2**num
    num += 1

print(f"{binary} in a decimal base is {decimal}")


