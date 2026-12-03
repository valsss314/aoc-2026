with open("files/input_day3.txt", "r") as file:
    content = file.read()

arr = content.split('\n')
m, n = len(arr), len(arr[0])

grid = [[0 for _ in range(n)] for _ in range(m)]

for i in range(m):
    curr_row = arr[i]
    for j in range(len(curr_row)):
        if arr[i][j] == '#':
            grid[i][j] = 1

def pure_square():
    res = 0
    for row_start in range(m):
        for row_end in range(row_start + 1, m):
            for col_start in range(n):
                for col_end in range(col_start + 1, n):
                    if row_end - row_start != col_end - col_start:
                        continue
                    if grid[row_start][col_start] == 1 and grid[row_start][col_end] == 1 and grid[row_end][col_start] == 1 and grid[row_end][col_end] == 1:
                        res += 1
    return res

def rotated_square():
    res = 0
    for row_1 in range(m):
        for row_2 in range(row_1 + 1, m):
            for col_1 in range(n):
                for col_2 in range(col_1 + 1, n):
                    if row_1 == row_2 and col_1 == col_2:
                        continue
                    delta_row = row_2 - row_1
                    delta_col = col_2 - col_1

                    left_bottom_corner_x = row_1 + delta_col
                    left_bottom_corner_y = col_1 - delta_row

                    right_bottom_corner_x = row_2 + delta_col
                    right_bottom_corner_y = col_2 - delta_row

                    if left_bottom_corner_x < 0 or left_bottom_corner_x >= m:
                        continue
                    if left_bottom_corner_y < 0 or left_bottom_corner_y >= n:
                        continue
                    if right_bottom_corner_x < 0 or right_bottom_corner_x >= m:
                        continue   
                    if right_bottom_corner_y < 0 or right_bottom_corner_y >= n:
                        continue

                    if grid[row_1][col_1] == 1 and grid[row_2][col_2] == 1 and grid[left_bottom_corner_x][left_bottom_corner_y] == 1 and grid[right_bottom_corner_x][right_bottom_corner_y] == 1:
                        # print(
                        #     (row_1, col_1),
                        #     (row_2, col_2),
                        #     (left_bottom_corner_x, left_bottom_corner_y),
                        #     (right_bottom_corner_x, right_bottom_corner_y)
                        # )
                        res += 1
    return res
                    

part_1 = pure_square()
part_2 = rotated_square()

print(part_1 + part_2)