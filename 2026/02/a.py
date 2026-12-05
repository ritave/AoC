order = "roygbv"
order_doubled = order + order

program = input()
at = "r"
distance = 0

for move in program:
  current_at = order_doubled.find(at)
  desired_at = order_doubled[current_at+1:].find(move)
  delta = desired_at + 1
  distance += delta
  #print(f"move from {at} to {move}, delta: {delta}, total distance: {distance}")
  at = move

print(distance)