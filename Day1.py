from collections import defaultdict
import heapq

with open("./files/input_day1.txt", "r") as file:
    content = file.read()

arr = content.split('\n')
freq_dict = defaultdict(int)

for element in arr:
    if len(element) == 0:
        continue
    freq_dict[(int)(element)] += 1

heap = []

for key, value in freq_dict.items():
    if len(heap) < 3:
        heapq.heappush(heap, (-value, key))
    else:
        if -value > heap[0][0]:
            heapq.heappop(heap)
            heapq.heappush(heap, (-value, key))

res = 1
for item in heap:
    res *= item[1]

print(res)