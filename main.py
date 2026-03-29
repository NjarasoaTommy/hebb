from lib.formel import matched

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

print(matched(2, 0, dt))