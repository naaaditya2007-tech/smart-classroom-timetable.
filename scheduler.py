from ortools.sat.python import cp_model

from ortools.sat.python import cp_model

# Define data
teachers = ["Prof. A", "Prof. B", "Prof. C"]
subjects = ["Math", "Physics", "CS"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
slots = ["9-10", "10-11", "11-12"]

model = cp_model.CpModel()

# Variables: timetable[day][slot] = subject index
timetable = {}
for d in days:
    for s in slots:
        timetable[(d, s)] = model.NewIntVar(0, len(subjects)-1, f"{d}_{s}")

# Constraint: no subject clash in the same day slots
for d in days:
    model.AddAllDifferent([timetable[(d, s)] for s in slots])

# Solve
solver = cp_model.CpSolver()
status = solver.Solve(model)

if status == cp_model.OPTIMAL:
    for d in days:
        print(f"\n{d}:")
        for s in slots:
            sub_index = solver.Value(timetable[(d, s)])
            print(f"  {s}: {subjects[sub_index]} by {teachers[sub_index]}")
