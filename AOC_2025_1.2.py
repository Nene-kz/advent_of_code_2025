import pandas as pd
import numpy as np


starting_position = 50
count = 0

with open (r'D:\Negar\AOC\AOC_2025\AOC_2025_1_input.txt') as f:
    for line in f:
        steps = int(line[1:])
        left_to_go =  steps % 100
        if line.startswith ('R'):
            # zero_already_passed = int((starting_position + steps)/100 )
            zero_already_passed = int(steps/100 )
            zero_passed_again = int( (starting_position + left_to_go) / 100)
            starting_position = (starting_position + left_to_go) % 100

        if line.startswith ('L'):
            if steps == starting_position:
                zero_already_passed = 1
                zero_passed_again=0
                starting_position = 0
            
            elif  steps > starting_position:
                zero_already_passed = int(steps/100)
                if starting_position == 0:
                    zero_passed_again  = 0
                    if left_to_go > 0:
                        starting_position = 100 - left_to_go

                elif left_to_go >  starting_position:
                    zero_passed_again = 1
                    starting_position = 100 - ( left_to_go - starting_position) 
                elif left_to_go == starting_position:
                    zero_passed_again = 1
                    starting_position = 0
                elif left_to_go < starting_position:
                    zero_passed_again = 0
                    starting_position = starting_position - left_to_go
            
            elif steps < starting_position: 
                zero_already_passed = 0
                zero_passed_again = 0
                starting_position = starting_position - left_to_go

        count += (zero_already_passed + zero_passed_again) 
    

print(count)
            
