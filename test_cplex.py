from milp import milp
from milp_cplex import milp_cplex

p = [
    [3, 2],
    [2, 4],
    [4, 1]
]

print("GUROBI:", milp(p))
print("CPLEX:", milp_cplex(p))