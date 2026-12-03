
import time
import numpy as np
from scipy import signal
from pathlib import Path

def solve_1(raw) -> int:
    forest = []
    for row in raw.split("\n"):
        forest.append([0 if spot == "." else 1 for spot in row]) 
    
    forest = np.array(forest)
    shape = forest.shape[0]
    solution = []
    
    for s in range(2, shape + 1):
        kernel = np.zeros((s, s))
        sh = s - 1
        kernel[0, 0] = 1
        kernel[sh, 0] = 1
        kernel[0, sh] = 1
        kernel[sh, sh] = 1

        result = signal.convolve2d(forest, kernel, "same")
        solution.append(len(result[result==4]))
        
    return sum(solution)
    
def solve_2(raw) -> int:
    return 0


if __name__ == "__main__":
    data = (Path(__file__).parent / "input.txt").read_text()
    print("Data:")
    st = time.time()
    print("\n", "=" * 50, sep="")
    print(f"Part 1: {solve_1(data)}")
    print(f"Part 2: {solve_2(data)}")
    print("=" * 50,  sep="")
    time = time.time() - st
    print(f"t: {time:.4f} \n")