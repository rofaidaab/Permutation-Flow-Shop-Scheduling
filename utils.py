import random

#to generates a random instance of n jobs and m machines
def instance(n, m, seed=1):
    r = random.Random(seed)

    return [
        [r.randint(1, 99) for _ in range(m)]
        for _ in range(n)
    ]

#to calculate the completion times table for a given sequence and processing times
def completion(seq, p):
    C = [0] * len(p[0])
    table = []

    for j in seq:
        prev = 0

        for i in range(len(C)):
            C[i] = max(C[i], prev) + p[j][i]
            prev = C[i]

        table.append(C[:])

    return table

#returns the end time of the last job in the last machine
def cmax(seq, p):
    return completion(seq, p)[-1][-1] #-1 for the last job, -1 for the last machine