from lib.transfer_function import sign

def train(learn_basic_data):
    u = 1
    w1 = w2 = 0
    learn = True
    i = 0
    while learn:
        raw = learn_basic_data[i]
        if(check_one(w1, w2, raw["x"], raw["y"], raw["c"])):
            if matched(w1, w2, learn_basic_data):
                learn = False
                return w1, w2
        else:
            w1 = w1 + u * raw["x"] * raw["c"]
            w2 = w2 + u * raw["y"] * raw["c"]
            i = i + 1
            if i == len(learn_basic_data):
                i = 0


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