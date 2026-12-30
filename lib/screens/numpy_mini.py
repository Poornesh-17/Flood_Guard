
import numpy as np

# TASK 1: Employee Skill Data

employees = np.array([
    [85, 78, 92, 70],
    [72, 90, 65, 85],
    [95, 68, 88, 75],
    [60, 85, 55, 90],
    [88, 92, 80, 65],
    [75, 70, 95, 80],
    [68, 88, 72, 95],
    [90, 82, 85, 88]
])

names = np.array(["E01", "E02", "E03", "E04",
                  "E05", "E06", "E07", "E08"])

roles = np.array(["Data Analyst", "ML Engineer",
                  "Technical Trainer"])

print("TASK 1: EMPLOYEE SKILL MATRIX")
print(employees)
print("Shape:", employees.shape)
print("Employees:", employees.shape[0])
print("Skills:", employees.shape[1])

flat = employees.flatten()
print("Flattened Array:", flat)
print("Reshaped Array:\n", flat.reshape(8, 4))

print("First Employee Python:", employees[0, 0])
print("Last Employee Communication:", employees[7, 3])


# TASK 2: JOB ROLE SUITABILITY

weights = np.array([
    [0.30, 0.35, 0.20],
    [0.40, 0.10, 0.15],
    [0.20, 0.45, 0.25],
    [0.10, 0.10, 0.40]
])

suitability = employees @ weights

print("\nTASK 2: JOB ROLE WEIGHTS")
print(weights)

print("Suitability Matrix:")
print(np.round(suitability, 2))
print("Shape:", suitability.shape)


# TASK 3: BONUS SYSTEM

bonus = np.array([3, 5, 2])

updated = suitability + bonus

print("\nTASK 3: BONUS")
print("Bonus:", bonus)
print("Updated Suitability:")
print(np.round(updated, 2))


# TASK 4: TRAINING SIMULATION

training = np.zeros((8, 4))
training[:, 2] = 10

improved = np.clip(employees + training, 0, 100)

trained_scores = improved @ weights

print("\nTASK 4: TRAINING")
print("Revised Employee Matrix:")
print(improved)

print("Suitability After Training:")
print(np.round(trained_scores, 2))

print("Improvement:")
print(np.round(trained_scores - suitability, 2))


# TASK 5: RANDOM SIMULATION

np.random.seed(42)

random_points = np.random.rand(8, 4) * 5

random_employees = np.clip(employees + random_points, 0, 100)

random_scores = random_employees @ weights

print("\nTASK 5: RANDOM SIMULATION")
print("Random Performance Points:")
print(np.round(random_points, 2))

print("Suitability After Random Simulation:")
print(np.round(random_scores, 2))

# Normal distribution
normal_points = np.random.randn(8, 4) * 2

normal_employees = np.clip(employees + normal_points, 0, 100)

print("Normal Simulation Suitability:")
print(np.round(normal_employees @ weights, 2))


# TASK 6: E03 EVALUATION

e03 = employees[2]
ml_weights = weights[:, 1]

score = np.dot(e03, ml_weights)

print("\nTASK 6: E03 EVALUATION")
print("E03 Skills:", e03)
print("ML Engineer Weights:", ml_weights)
print("E03 Suitability Score:", score)
print("Verification:", np.isclose(score, suitability[2, 1]))


# TASK 7: BUSINESS INSIGHTS

print("\nTASK 7: BUSINESS INSIGHTS")

print("\nHighest Scoring Employee for Each Role:")

for i in range(3):
    index = np.argmax(suitability[:, i])
    print(roles[i], ":", names[index],
          "Score:", suitability[index, i])

print("\nBest Role for Each Employee:")

for i in range(8):
    index = np.argmax(suitability[i])
    print(names[i], ":", roles[index],
          "Score:", suitability[i, index])

average = np.mean(employees, axis=0)

print("\nAverage Skill Scores:")
print(average)

print("Skill Needing Improvement:",
      ["Python", "SQL", "ML", "Communication"][np.argmin(average)])

qualified = np.any(suitability >= 85, axis=1)

print("Employees Scoring At Least 85:", names[qualified])
print("Total Qualified Employees:", np.sum(qualified))

improvement = np.mean(trained_scores - suitability, axis=0)

print("\nAverage Role Improvement:")
print(improvement)

print("Role Benefiting Most:",
      roles[np.argmax(improvement)])

print("\nPROJECT COMPLETED")
