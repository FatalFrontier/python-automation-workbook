" doctring "


#def add(number1, number2):
#    total_sum = number1
#    for _ in range(number2):
#        total_sum = total_sum + 1
#    return total_sum


def add(number1, number2):
    total_sum = number1
    for _ in range(number2 - 1):
        total_sum = total_sum + number1
    return total_sum

print(add(int(input('>')),int(input('>'))))
