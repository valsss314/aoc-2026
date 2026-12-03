from collections import defaultdict

with open("files/input_day2.txt", "r") as file:
    content = file.read()

content = content.strip()

repeat = "roygbv"
idx_mapping = defaultdict(int)
for i in range(len(repeat)):
    idx_mapping[repeat[i]] = i

repeat_twice = repeat + repeat

def construct_greedy(string):
    freq_dict = defaultdict(int)
    set_remaining = set(string)
    res = ""
    for i in range(len(string)):
        freq_dict[string[i]] += 1

    prev_char = 'r'
    while len(set_remaining) > 0:
        order_string = repeat_twice[idx_mapping[prev_char] + 1: idx_mapping[prev_char] + len(repeat)]
        order_string += prev_char
        for j in range(len(order_string) - 1, -1, -1):
            if order_string[j] in set_remaining and freq_dict[order_string[j]] > 0:
                res += order_string[j]
                prev_char = order_string[j]
                freq_dict[order_string[j]] -= 1
                if freq_dict[order_string[j]] == 0:
                    set_remaining.remove(order_string[j])
                break

    return res

def find_dist(content):
    dist_dict = defaultdict(int)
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

    return res

optimal_string = construct_greedy(content)
print(find_dist(optimal_string))