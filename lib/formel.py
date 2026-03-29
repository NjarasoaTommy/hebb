from lib.transfer_function import sign

def matched(w1, w2, train_data):
    ok = True
    for i in range(len(train_data)):
        data = train_data[i]
        if not check_one(w1, w2, data["x"], data["y"], data["c"]):
            ok = False
            return ok
    return ok

def check_one(w1, w2, x, y, c):
    return sign(w1 * x + w2 * y) == c