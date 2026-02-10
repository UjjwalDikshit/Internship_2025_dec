def extract_front_data(front):
    xs = []
    ys = []
    for ind in front:
        xs.append(ind.obj2)  # FLOPs
        ys.append(ind.obj1)  # Error
    return xs, ys


import matplotlib.pyplot as plt


def plot_pareto(xs, ys, title, filename):
    plt.figure()
    plt.scatter(xs, ys)
    plt.xlabel("Objective 1")
    plt.ylabel("Objective 2")
    plt.title(title)
    plt.grid(True)
    plt.savefig(filename)
    plt.show()

