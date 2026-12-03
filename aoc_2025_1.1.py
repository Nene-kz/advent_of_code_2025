### libraries needed
import numpy as np
import pandas as pd

### loading the input file
# input_file = np.load(r'I:\Python\Advent_of_code_input\aoc_input_2025_1.txt')

starting_point = 50
count = 0

with open (r'I:\Python\Advent_of_code_input\aoc_input_2025_1.txt' , 'r') as f:
    for line in f:
        steps = int(line[1:])
        left_to_go = steps % 100
        if line.startswith('R'):
            if left_to_go <= 99 - starting_point:
                position = starting_point + left_to_go
            elif left_to_go == 100 - starting_point:
                position = 0
                count += 1
            elif left_to_go > 100 - starting_point:
                position = left_to_go - (100 - starting_point)

        if line.startswith('L'):
            if left_to_go < starting_point:
                position = starting_point - left_to_go
            elif left_to_go == starting_point:
                position = 0
                count += 1
            elif left_to_go > starting_point:
                position = 100 - (left_to_go - starting_point)
    
        starting_point = position
    # print(position)

print(position)
print(count)

