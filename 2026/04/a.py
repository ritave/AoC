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

result = 0

for barcode in sys.stdin:
  result += solve(barcode[:-1])

print(result)
