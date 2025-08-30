def phone_format(n):                                                                                                                                  
    string = "".join(str(num) for num in n)
    first = f'({string[:3]}) {string[3:6]}-{string[6:10]}'

    return first

print(phone_format([0, 9, 5, 7, 7, 8, 0, 4, 3, 6]))