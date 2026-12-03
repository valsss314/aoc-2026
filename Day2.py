from collections import defaultdict

with open("files/input_day2.txt", "r") as file:
    content = file.read()

dist_dict = defaultdict(int)
repeat = "roygbv"

for i in range(len(repeat)):
    dist_dict[repeat[i]] = i

res = 0

prev_char = ''
for i in range(len(content)):
    if content[i] == '\n':
        continue
    if prev_char == '':
        if dist_dict[content[i]] == 0:
            res += len(repeat)
        else:
            res += dist_dict[content[i]]
        prev_char = content[i]
        continue
    curr_char = content[i]
    if curr_char == prev_char:
        res += len(repeat)
    else:
        res += dist_dict[curr_char] - dist_dict[prev_char]
        if dist_dict[curr_char] < dist_dict[prev_char]:
            res += len(repeat)
    prev_char = curr_char

print(res)