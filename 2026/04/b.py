import sys

def solve(barcode):
  for size in range(1, len(barcode)+1):
    possible = [None for _ in range(size)]
    for index, value in enumerate(barcode):
      if value == '?':
        continue
      possible_index = index % size
      if possible[possible_index] == None:
        possible[possible_index] = value
      elif possible[possible_index] != value:
        break
    else:
      return size
  assert False, barcode

barcode = ''
for line in sys.stdin:
  barcode += line[:-1]

print(solve(barcode))
