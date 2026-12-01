import time
import numpy as np
import re
from pprint import pprint
from dataclasses import dataclass

solution_1 = 0
solution_2 = 0

st = time.time()

@dataclass
class Present:
    ID: int = 0
    shape = []

@dataclass
class Grid:
    size: int = 0
    requirements = []

Presents = []
Grids = []

state = 0
with open("12/input.txt") as inpt:
    p = Present()
    for line in inpt.readlines():
        if line == "\n":
            Presents.append(p)
            p = Present()       
            continue
        if (num := line.replace(":", "")).isdigit() and state == 0:
            p.ID = num
        elif "#" in line or "." in line:
            p.shape.append([0 if ch == "." else 1 for ch in line])
        
        if "x" in line:
            state = 1
        
        if state == 1:
            break

pprint(Presents)

time = time.time() - st

print("\n", "=" * 50, sep="")
print(f"Part 1: {solution_1} - {solution_1 == 7}")
print(f"Part 2: {solution_2} - {solution_2 == 85513235135}")
print("=" * 50,  sep="")
print(f"t: {time:.4f} \n")