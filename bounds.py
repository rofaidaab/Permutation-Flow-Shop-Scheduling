#lower bounds and Johnson's algorithm
def johnson(q):

    a = sorted(
        (j for j in range(len(q))
         if q[j][0] <= q[j][1]),
        key=lambda j: q[j][0]
    )

    b = sorted(
        (j for j in range(len(q))
         if q[j][0] > q[j][1]),
        key=lambda j: -q[j][1]
    )

    return a + b


def bornes(p):

    n, m = len(p), len(p[0])

    # LB1: Job lower bound
    lb_job = max(sum(row) for row in p)# max of the sum of processing times for each job

    # LB2: Improved machine lower bound
    lb_mach = 0

    for i in range(m): # for each machine

        head = min(sum(row[:i]) for row in p) # the minimum sum of processing times for each job on machines before machine i

        tail = min(sum(row[i+1:]) for row in p)

        lb_mach = max(
            lb_mach,
            head + sum(row[i] for row in p) + tail #head + sum of processing times for each job on machine i + tail
        )

    # LB3: Two-machine lower bound
    lb_two = 0

    for u in range(m):
        for v in range(u+1, m):

            lag = [
                sum(row[u+1:v]) for row in p #sum of processing times for each job on machines between machine u and machine v
            ]

            q = [
                [p[j][u] + lag[j],
                 p[j][v] + lag[j]]
                for j in range(n)
            ]

            t1 = t2 = 0 #t1 is the time taken by jobs on machine u, t2 is the time taken by jobs on machine v

            for j in johnson(q):

                t1 += p[j][u] 

                t2 = max(t2, t1 + lag[j]) + p[j][v]

            head = min(sum(row[:u]) for row in p)

            tail = min(sum(row[v+1:]) for row in p)

            lb_two = max(
                lb_two,
                head + t2 + tail
            )

    return lb_job, lb_mach, lb_two