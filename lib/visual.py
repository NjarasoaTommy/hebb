from lib.transfer_function import sign
def show_truth_table(data):
    print("e1", "\t", "e2", "\t", "c")

    for i in range(len(data)):
        print(data[i]["x"], "\t", data[i]["y"], "\t", data[i]["c"])

def show_step(w1, w2, data):
    print("Func :", w1, "* e1 +", w2, "* e2")
    print("===================================================================")
    for i in range(len(data)):
        row = data[i]
        res = w1 * row["x"] + w2 * row["y"]
        print(w1, "*", row["x"], "+", w2, "*", row["y"], "=", res, "==> sign(", res, ") =", sign(res), "<------------------>", row["c"], "(attendu)")