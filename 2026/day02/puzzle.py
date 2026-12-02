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

def solve_1(raw, data = None) -> int:
    # Data are waypoints already in numeric form
    if data == None:
        data = [wayindex(wmrk) for wmrk in raw]
    
    c = len(waymarks)
    d = []
    i_prev = 1
    
    for i in data:
        if i - i_prev <= 0 :
            d.append((i - i_prev) + c)
        else:
            d.append(i - i_prev)
        
        i_prev = i
        
    return sum(d)



def solve_2(raw) -> int:
    data = [wayindex(wmrk) for wmrk in raw]
    order = [1, 6, 5, 4, 3, 2]
    
    
    
    ordered = sorted(data, key = lambda wp: order.index(wp))
    
    return solve_1(None, data=ordered)


if __name__ == "__main__":
    data = (Path(__file__).parent / "input.txt").read_text()

    st = time.time()
    time = time.time() - st
    print("\n", "=" * 50, sep="")
    print(f"Part 1: {solve_1(data)}")
    print(f"Part 2: {solve_2(data)}")
    print("=" * 50,  sep="")
    print(f"t: {time:.4f} \n")