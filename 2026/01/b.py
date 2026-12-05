import sys
from collections import Counter

counter = Counter()

for line in sys.stdin:
  counter[int(line)] += 1

result = 1
for key, _ in counter.most_common()[::-1][:3]:
  result *= key

print(result)