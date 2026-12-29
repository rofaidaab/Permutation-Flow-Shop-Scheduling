#gurobipy is a python interface for gurobi
import gurobipy as gp 
from gurobipy import GRB #GRB is a constant class that contains the values of the different types of variables and constraints in Gurobi

from utils import cmax


def milp(p, limit=60): #get the problem dimensions 

    n, m = len(p), len(p[0])
    J, I = range(n), range(m)

    # Create the mathematical model
    md = gp.Model()

    md.Params.OutputFlag = 0
    md.Params.TimeLimit = limit

    # Decision variables
    x = md.addVars(n, n, vtype=GRB.BINARY) #which job is assigned to which position
    C = md.addVars(n, m, lb=0)#the end time of each position on each machine

    #affection constraints
    md.addConstrs(
        x.sum(j, "*") == 1 for j in J
    )

    md.addConstrs(
        x.sum("*", k) == 1 for k in J
    )

    # Scheduling constraints
    for k in J:
        for i in I:
             #time taken by job j on machine i
            d = gp.quicksum(
                p[j][i] * x[j, k] for j in J
            )
            #the end time of job  on machine i(machine availability)
            md.addConstr(
                C[k, i] >= d + (C[k-1, i] if k else 0)
            )
            # job k cannot start on machine i until it has finished on machine i-1 (job precedence)
            if i:
                md.addConstr(
                    C[k, i] >= C[k, i-1] + d
                )

    # Objective function
    md.setObjective(C[n-1, m-1], GRB.MINIMIZE)

    # Solve the model
    md.optimize()

    # Check if a feasible solution exists
    if md.SolCount == 0:
        raise RuntimeError("No feasible solution found.")

    # Retrieve the sequence
    seq = []

    for k in J:
        for j in J:
            if x[j, k].X > 0.5:#X is the value of the variable in the optimal solution
               seq.append(j)
               break

    return (
        cmax(seq, p),#make span of the optimal sequence
        md.ObjBound,#gurobi's lower bound
        md.MIPGap,#relative optimality gap
        md.Runtime,#execution time
        md.Status == GRB.OPTIMAL,#whether the solution is optimal or not
        seq#the optimal sequence
    )