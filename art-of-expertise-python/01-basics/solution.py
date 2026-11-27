name = input("Your name: ").strip()
daily_goal = int(input("Daily goal in minutes: "))

print(f"Hi, {name}!")
total_minutes = 0

for day in range(1, 4):
    minutes = int(input(f"Minutes on day {day}: "))
    total_minutes += minutes

goal_minutes = daily_goal * 3
print(f"Total: {total_minutes} / {goal_minutes} minutes")

if total_minutes >= goal_minutes:
    print("Goal reached!")
else:
    minutes_left = goal_minutes - total_minutes
    print(f"{minutes_left} minutes short.")
