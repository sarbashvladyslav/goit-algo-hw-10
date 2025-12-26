import pulp

model = pulp.LpProblem("Maximize Production", pulp.LpMaximize)

lemonade = pulp.LpVariable('Lemonade', lowBound=0, cat='Integer')
fruit_juice = pulp.LpVariable('Fruit Juice', lowBound=0, cat='Integer')

model += 1 * lemonade + 1 * fruit_juice, "Production"

model += 2 * lemonade + 1 * fruit_juice <= 100  # Water
model += 1 * lemonade <= 50 # Sugar
model += 2 * fruit_juice <= 40  # Fruit puree
model += 1 * lemonade <= 30  # Lemon juice

model.solve()

print("Lemonade:", lemonade.varValue) # Lemonade: 30.0
print("Fruit Juice:", fruit_juice.varValue) # Fruit Juice: 20.0