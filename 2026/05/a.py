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

possible_ops = set()

stack = [((), ())]

#breakpoint()
while stack:
  used_ops, tracers = stack.pop()

  possible_ops.add((used_ops, tracers))

  if len(used_ops) == 3:
    continue

  for op, tracer in zip(ops, trace):
    stack.append((used_ops + (op, ), tracers + (tracer, ))) # pyright: ignore[reportArgumentType]

#print([ tracer for _, tracer in possible_ops])

results = set()
for ops, _ in possible_ops:
  v = 0
  for op in ops:
    v = op(v)
  results.add(v)

#print(results)
print(sum(results))

