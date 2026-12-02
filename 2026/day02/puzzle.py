import time
import numpy as np
import re
from pprint import pprint
from dataclasses import dataclass

from pathlib import Path

solution_1 = 0
solution_2 = 0

waymarks = "roygbv"

def wayindex(waymark):
    return waymarks.index(waymark) + 1 # Convert letters to numeric equivalent




def solve_1(inpt) -> int:
    raw = inpt.readline()
    input = [wayindex(wmrk) for wmrk in raw]
    
    c = len(input)
    
    d = []
    
    i_prev = 1
    
    for i in input:
        if i - i_prev <= 0 :
            d.append(c + (i - i_prev))
        else:
            d.append(i - i_prev)
        
        i_prev = i
        
    print(input)
    print(d)
    
    return sum(d)



def solve_2(inpt) -> int:
    return 0


if __name__ == "__main__":
    data = (Path(__file__).parent / "input.txt").read_text()

    st = time.time()
    time = time.time() - st
    print("\n", "=" * 50, sep="")
    print(f"Part 1: {solve_1(data)}")
    print(f"Part 2: {solve_2(data)}")
    print("=" * 50,  sep="")
    print(f"t: {time:.4f} \n")