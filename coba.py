from algos import benchmark

for n, ti, ts in benchmark([2, 4, 8, 16, 32, 64]):
    print(n, round(ti, 6), round(ts, 6))