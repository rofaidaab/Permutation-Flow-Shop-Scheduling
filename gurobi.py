"""Flow shop de permutation Fm|prmu|Cmax : modele MILP (Gurobi), bornes, heuristiques."""
import math, random, time
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import gurobipy as gp
from gurobipy import GRB

def instance(n, m, seed=1):
    r = random.Random(seed)
    return [[r.randint(1, 99) for _ in range(m)] for _ in range(n)]   # p[j][i]

def completion(seq, p): #to calculate the completion times table for a given sequence and processing times
    C = [0] * len(p[0])
    table = []

    for j in seq:
        prev = 0

        for i in range(len(C)):
            C[i] = max(C[i], prev) + p[j][i]
            prev = C[i]

        table.append(C[:])

    return table

def cmax(seq, p):#to calculate the end time of the last job in the last machine  
    return completion(seq, p)[-1][-1] # -1 give the last line of the table and the last element of this line

def milp(p, limit=60):
    n, m = len(p), len(p[0])
    J, I = range(n), range(m)

    md = gp.Model() #create a mathrematical model
    md.Params.OutputFlag = 0# turn off the output of the optimization
    md.Params.TimeLimit = 60 #limit the time of the optimization

    x = md.addVars(n, n, vtype=GRB.BINARY)   # x[j,k]=1 : tache j en position k
    C = md.addVars(n, m, lb=0)               # C[k,i] : fin de la position k sur machine i

    md.addConstrs(x.sum(j, "*") == 1 for j in J)#each job is assigned to exactly one position
    md.addConstrs(x.sum("*", k) == 1 for k in J)#each position is assigned to exactly one job

    for k in J:
        for i in I:
            d = gp.quicksum(p[j][i] * x[j, k] for j in J)

            md.addConstr(C[k, i] >= d + (C[k-1, i] if k else 0))
            if i: md.addConstr(C[k, i] >= C[k, i-1] + d)
    md.setObjective(C[n-1, m-1], GRB.MINIMIZE)
    md.optimize()
    seq = [next(j for j in J if x[j, k].X > 0.5) for k in J]
    return cmax(seq, p), md.ObjBound, md.MIPGap, md.Runtime, md.Status == GRB.OPTIMAL, seq

def bornes(p):
    n, m = len(p), len(p[0])
    lb_job = max(sum(row) for row in p)
    lb_mach = 0
    for i in range(m):
        head = min(sum(row[:i]) for row in p)
        tail = min(sum(row[i+1:]) for row in p)
        lb_mach = max(lb_mach, head + sum(row[i] for row in p) + tail)
    # borne a deux machines (Johnson avec decalages)
    lb_two = 0
    for u in range(m):
        for v in range(u+1, m):
            lag = [sum(row[u+1:v]) for row in p]
            q = [[p[j][u] + lag[j], p[j][v] + lag[j]] for j in range(n)]
            t1 = t2 = 0
            for j in johnson(q):
                t1 += p[j][u]; t2 = max(t2, t1 + lag[j]) + p[j][v]
            head = min(sum(row[:u]) for row in p)
            tail = min(sum(row[v+1:]) for row in p)
            lb_two = max(lb_two, head + t2 + tail)
    return lb_job, lb_mach, lb_two

def johnson(q):
    a = sorted((j for j in range(len(q)) if q[j][0] <= q[j][1]), key=lambda j: q[j][0])
    b = sorted((j for j in range(len(q)) if q[j][0] > q[j][1]), key=lambda j: -q[j][1])
    return a + b

def meilleure_insertion(seq, j, p):
    return min((seq[:k] + [j] + seq[k:] for k in range(len(seq)+1)), key=lambda s: cmax(s, p))

def neh(p):
    seq = []
    for j in sorted(range(len(p)), key=lambda j: -sum(p[j])):
        seq = meilleure_insertion(seq, j, p)
    return seq

def recuit(p, iters=20000, T0=20.0, alpha=0.9995, seed=0):
    r = random.Random(seed); s = neh(p); c = cmax(s, p); best, cb = s[:], c; T = T0
    for _ in range(iters):
        t = s[:]; j = t.pop(r.randrange(len(t))); t.insert(r.randrange(len(t)+1), j)
        ct = cmax(t, p)
        if ct <= c or r.random() < math.exp((c - ct) / T):
            s, c = t, ct
            if c < cb: best, cb = s[:], c
        T = max(T * alpha, 0.5)
    return best

def gantt(seq, p, fichier):
    table = completion(seq, p)
    fig, ax = plt.subplots(figsize=(10, 3))
    for k, j in enumerate(seq):
        for i in range(len(p[0])):
            d = table[k][i] - p[j][i]
            ax.barh(i, p[j][i], left=d, color=plt.cm.tab10(j % 10), edgecolor="black")
            ax.text(d + p[j][i]/2, i, f"J{j+1}", ha="center", va="center")
    ax.set_yticks(range(len(p[0])), [f"M{i+1}" for i in range(len(p[0]))]); ax.invert_yaxis()
    ax.set_xlabel("temps"); ax.set_title(f"Cmax = {cmax(seq, p)}")
    plt.tight_layout(); plt.savefig(fichier, dpi=150); plt.close()

EXEMPLE = [[3, 4, 2], [2, 1, 5], [4, 3, 1], [1, 5, 3]]

if __name__ == "__main__":
    obj, lb, gap, t, opt, seq = milp(EXEMPLE)
    print("EXEMPLE :", [j+1 for j in seq], "Cmax =", obj, "bornes =", bornes(EXEMPLE))
    print("Table des fins :", completion(seq, EXEMPLE))
    gantt(seq, EXEMPLE, "gantt_exemple.png")
    print("\n n  m | MILP  LB_grb  gap%  temps(s) | LB1  LB2  LB3 | NEH  RS  t_RS")
    for n in (5, 8, 10, 12, 15, 20, 25, 30, 40):
        p = instance(n, 5)
        a = time.time(); h = cmax(neh(p), p); 
        a = time.time(); s = cmax(recuit(p), p); ts = time.time() - a
        try:
            obj, lb, gap, t, opt, _ = milp(p)
            res = f"{obj:5d} {lb:7.1f} {100*gap:5.1f} {t:9.2f}"
        except gp.GurobiError as e:
            res = f"licence limitee ({e})"
        l = bornes(p)
        print(f"{n:2d}  5 | {res} | {l[0]} {l[1]} {l[2]} | {h} {s} {ts:.2f}", flush=True)