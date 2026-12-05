import sys

data = []

for line in sys.stdin:
  data.append(line[:-1])

height = len(data)
assert len(data) > 0
width = len(data[0])
total_squares = 0

def is_tree(data, y, x):
  return y >= 0 and y < len(data) and x >= 0 and x < len(data[0]) and data[y][x] == '#'

for start_y in range(len(data) - 1):
  for start_x in range(len(data[start_y]) - 1):
    if data[start_y][start_x] != '#':
      continue

    for edge_len in range(1, height):
      if (is_tree(data, start_y+edge_len, start_x) and
          is_tree(data, start_y, start_x+edge_len) and
          is_tree(data, start_y+edge_len, start_x+edge_len)):
        total_squares += 1
        #print((start_y, start_x), (start_y+edge_len, start_x), (start_y, start_x+edge_len), (start_y+edge_len, start_x+edge_len))

      for offset in range(1, edge_len):
        if (is_tree(data, start_y+edge_len-offset, start_x-offset) and
            is_tree(data, start_y+offset, start_x+edge_len-offset) and
            is_tree(data, start_y+edge_len, start_x+(edge_len - offset*2))):
          total_squares += 1

print(total_squares)
