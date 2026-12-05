import sys

data = []

for line in sys.stdin:
  data.append(line[:-1])

height = len(data)
assert len(data) > 0
width = len(data[0])
total_squares = 0

for start_y in range(len(data) - 1):
  for start_x in range(len(data[start_y]) - 1):
    if data[start_y][start_x] != '#':
      continue

    for edge_len in range(1, min(height - start_y, width - start_x)):
      if (data[start_y+edge_len][start_x] == '#' and
          data[start_y][start_x+edge_len] == '#' and
          data[start_y+edge_len][start_x+edge_len] == '#'):
        total_squares += 1
        #print((start_y, start_x), (start_y+edge_len, start_x), (start_y, start_x+edge_len), (start_y+edge_len, start_x+edge_len))

print(total_squares)
