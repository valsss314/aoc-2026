with open("files/input_day5.txt", "r") as file:
    content = file.read()

content = content.strip('\n')
content = content.split(' ')

possible_numbers = set()

combinations = []

# 1 button press:
for i in range(len(content)):
    combinations.append([content[i]])

# 2 button presses:
for i in range(len(content)):
    for j in range(len(content)):
        combinations.append([content[i], content[j]])

# 3 button presses:
for i in range(len(content)):
    for j in range(len(content)):
        for k in range(len(content)):
            combinations.append([content[i], content[j], content[k]])

def append_number(num, digit):
    if num == 0:
        return digit
    else:
        return (int)((str)(num) + (str)(digit))

def multiply(num, digit):
    return num * digit

def divide(num, digit):
    return num // digit

def transform(num, first_digit, second_digit):
    num_string = (str)(num)
    res_string = ""
    for i in range(len(num_string)):
        if num_string[i] == str(first_digit):
            res_string += str(second_digit)
        else:
            res_string += num_string[i]
    return (int)(res_string)

def bksp(num):
    if len((str)(num)) == 1:
        return 0
    return (int)((str)(num)[:len((str)(num)) - 1])


for combination in combinations:
    curr_num = 0
    for i in range(len(combination)):
        operation = combination[i]
        if len(operation) == 3:
            curr_num = append_number(curr_num, (int)(operation[1]))
        if operation[1] == '*':
            curr_num = multiply(curr_num, (int)(operation[2]))
        if operation[1] == '/':
            curr_num = divide(curr_num, (int)(operation[2]))
        if operation[2] == '-':
            curr_num = transform(curr_num, (int)(operation[1]), (int)(operation[4]))
        if operation == "[oct]":
            curr_num = (int)((str)(oct(curr_num))[2:])
        if operation == "[bksp]":
            curr_num = bksp(curr_num)
    possible_numbers.add(curr_num)

print(sum(possible_numbers))