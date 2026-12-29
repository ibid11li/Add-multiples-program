def multiples(num):
    i = 1
    list_num =[]
    while i <= 20:
        list_num.append(num * i)
        i = i + 1
    
    return list_num

try:
    number = int(input("Enter your number: "))
    print(multiples(number))
except ValueError:
    print("Please enter a whole number.")




