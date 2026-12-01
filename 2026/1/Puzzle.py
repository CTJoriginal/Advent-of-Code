import time
import numpy as np
import re
from pprint import pprint
from dataclasses import dataclass

solution_1 = 0
solution_2 = 0

st = time.time()

with open("1/input.txt") as inpt:
    raw = inpt.readlines()
    input = [int(i) for i in raw]
    
    d = {}
    
    for i in input:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    
sort = dict(sorted(d.items(), key=lambda item: item[1], reverse=True)[:3])

solution_1 = 1
for i in sort:
    solution_1 *= i

sort = dict(sorted(d.items(), key=lambda item: item[1], reverse=True)[-3:])

solution_2 = 1
for i in sort:
    solution_2 *= i

time = time.time() - st

print("\n", "=" * 50, sep="")
print(f"Part 1: {solution_1} - {solution_1 == 186276}")
print(f"Part 2: {solution_2} - {solution_2 == 85513235135}")
print("=" * 50,  sep="")
print(f"t: {time:.4f} \n")