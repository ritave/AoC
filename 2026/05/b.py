commands = input()

ops = []
trace = []

for command in commands.split():
  def bksp(x):
    s = str(x)
    if len(s) == 1:
      return 0
    return int(s[:-1])
  def make_mul(v):
    return lambda x: x * v
  def make_div(v):
    return lambda x: x // v
  def make_swap(old, new):
    def swap(x):
      s = str(x)
      return int(s.replace(old, new, count=-1))
    return swap
  def make_append(v):
    def append(x):
      if x == 0:
        return int(v)
      return int(str(x) + str(v))
    return append

  trace.append(command)
  if command == '[oct]':
    ops.append(lambda x: int(oct(x)[2:]))
  elif command == '[bksp]':
    ops.append(bksp)
  elif command[1] == '*': # [*A]
    ops.append(make_mul(int(command[2])))
  elif command[1] == '/': # [/A]
    ops.append(make_div(int(command[2])))
  elif command[2:4] == '->': # [A->B]
    old = command[1]
    new = command[4]
    ops.append(make_swap(old, new))
  else:
    assert len(command) == 3 and command[1].isdigit()
    ops.append(make_append(command[1]))

def is_noop(v):
  return v > 9999

results = set()
stack = [0]
while stack:
  value = stack.pop()
  if value in results:
    continue

  results.add(value)

  for op in ops:
    new_value = op(value)
    if is_noop(new_value):
      continue
    stack.append(new_value)

print(sum(results))

