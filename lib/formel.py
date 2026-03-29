from lib.transfer_function import sign

def matched(w1, w2, train_data):
    print(train_data)
    ok = True
    for i in range(len(train_data)):
        data = train_data[i]
        print(data)
        res = data["x"] * w1 + data["y"] * w2
        if sign(res) != data["c"]:
            ok = False
            return ok
    return ok