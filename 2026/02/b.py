order = "roygbv"
order_doubled = order + order

def calculate_distance(start, end):
  current_at = order_doubled.find(at)
  desired_at = order_doubled[current_at+1:].find(end)
  delta = desired_at + 1
  return delta

program = list(input())
at = "r"
total_distance = 0

for index in range(len(program)):
  best_index = None
  best_distance = 0
  for index2, move in enumerate(program[index:]):
    distance = calculate_distance(at, move)
    if distance > best_distance:
      best_index = index + index2
      best_distance = distance

  assert best_index != None

  swap = program[index]
  program[index] = program[best_index]
  program[best_index] = swap

  total_distance += best_distance
  at = program[index]

print(total_distance)