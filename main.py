from lib.formel import train
from lib.visual import show_truth_table

dt = [
    {
        'x' : 1, 
        'y' : 1, 
        'c' : 1, 
    },
    {
        'x' : 1, 
        'y' : -1, 
        'c' : 1, 
    },
    {
        'x' : -1, 
        'y' : 1, 
        'c' : -1, 
    },
    {
        'x' : -1, 
        'y' : -1, 
        'c' : -1, 
    }
]

print(train(dt))
show_truth_table(dt)