from lib.formel import train
from lib.visual import show_truth_table, show_step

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

w1, w2 = train(dt)
show_truth_table(dt)
show_step(w1, w2, dt)