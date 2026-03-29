from lib.formel import train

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