#time table for collage 

from constraint import Problem, AllDifferentConstraint
from tabulate import tabulate
import random

# only 4 period per day and saturday & sunday leave

classes = ["aerospace", "mechanical", "biotechnology"]
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
periods_per_day = 4  

courses = {
    "aerospace": {"Math": {"teacher": "Dr.arjun", "periods": 3},
                "Physics": {"teacher": "Dr.barathi", "periods": 3},
                "Chemistry": {"teacher": "Dr.chandru", "periods": 3},
                "English": {"teacher": "Dr.dharun", "periods": 2}},
    "mechanical": {"Math": {"teacher": "Dr.elisa", "periods": 3},
                "Physics": {"teacher": "Dr.fathima", "periods": 3},
                "workshop": {"teacher": "Dr.gaurav", "periods": 3},
                "English": {"teacher": "Dr.harshith", "periods": 2}},
    "biotechnology": {"Math": {"teacher": "Dr.arjun", "periods": 2},
                "English": {"teacher": "Dr.dharun", "periods": 2},
                "Biology": {"teacher": "Dr.gaurav", "periods": 3}}
}

teacher_unavailable = {
    "Dr.arjun": ["Mon-P1"], "Prof B": [], "Prof C": ["Wed-P2"], "Prof D": [],
    "Dr.elisa": [], "Prof F": [], "Prof G": [], "Prof H": []
}



def make_all_slots():
    return [f"{d}-P{p+1}" for d in days for p in range(periods_per_day)]

all_slots = make_all_slots()

# slot avaiable for teachers
teacher_slots = {t: [s for s in all_slots if s not in teacher_unavailable[t]] for t in teacher_unavailable}


# Generate timetable for each class

for cls in classes:
    print(f"\nGenerating timetable for {cls} ")
    cls_courses = courses[cls]
    problem = Problem()

    # Add variables
    for course_name, info in cls_courses.items():
        teacher = info["teacher"]
        slots_available = teacher_slots.get(teacher, all_slots)
        for i in range(info["periods"]):
            var_name = f"{course_name}_{i+1}"
            problem.addVariable(var_name, slots_available)

    # Constraint: All periods for a class must be unique
    problem.addConstraint(AllDifferentConstraint())

    # Solve
    solution = problem.getSolution()

    if not solution:
        # If no perfect solution exists, assign random slots
        print(f"No perfect solution for {cls}. Assigning randomly")
        timetable = {d: ["Free"] * periods_per_day for d in days}
        for course_name, info in cls_courses.items():
            teacher = info["teacher"]
            slots_available = teacher_slots.get(teacher, all_slots)
            assigned_slots = random.sample(slots_available, info["periods"])
            for slot in assigned_slots:
                day, period = slot.split("-")
                period_index = int(period[1]) - 1
                if timetable[day][period_index] == "Free":
                    timetable[day][period_index] = f"{course_name} ({teacher})"
    else:
        # solution
        timetable = {d: ["Free"] * periods_per_day for d in days}
        for key, slot in solution.items():
            course_name = key.split("_")[0]
            teacher = cls_courses[course_name]["teacher"]
            day, period = slot.split("-")
            period_index = int(period[1]) - 1
            timetable[day][period_index] = f"{course_name} ({teacher})"

    # timetable in tabulated form
    table_data = []
    for p in range(periods_per_day):
        row = [f"P{p+1}"]
        for d in days:
            row.append(timetable[d][p])
        table_data.append(row)

    # sheet format
    print(f"\nTimetable for {cls} ")
    print(tabulate(table_data, headers=["Period"] + days, tablefmt="grid"))

print("\nAll timetables generated successfully! Created by a student :)")

#p1(period 1) between 9:00a.m to 10:30a.m
#p2(period 2) between 10:40a.m to 12:20a.m
#p3(period 3) between 01:00p.m to 2:30p.m
#p4(period 4) between 02:40p.m to 4:00p.m