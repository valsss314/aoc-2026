with open("files/input_day4.txt", "r") as file:
    content = file.read()

content = content.strip()
arr = content.split('\n')

combined_string = ''.join(arr)

def calcMin(string):
    for period_len in range(1, len(string) + 1):
        colors = [None for _ in range(period_len)]
        possible_prefix = string[:period_len]

        valid = True
        for i in range(len(string)):
            j = i % period_len
            if possible_prefix[j] == '?' and string[i] != '?':
                if colors[j] is None:
                    colors[j] = string[i]
                elif colors[j] != string[i]:
                    valid = False
                    break
            if string[i] == '?' or possible_prefix[j] == string[i] or colors[j] == string[i]:
                continue
            valid = False
            if not valid:
                break
        if valid:
            # print(string, period_len)
            return period_len


res = 0
for string in arr:
    # print(string)
    res += calcMin(string)

print(res)
print(calcMin(combined_string))