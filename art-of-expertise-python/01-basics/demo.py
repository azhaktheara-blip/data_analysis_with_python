name = "Alex"
goal_minutes = 50
total_minutes = 0

# Each pass through the loop adds one practice session to the total.
for minutes in (15, 20, 25):
    total_minutes += minutes

print(f"{name} practiced for {total_minutes} minutes.")

if total_minutes >= goal_minutes:
    print("Goal reached!")
else:
    minutes_left = goal_minutes - total_minutes
    print(f"{minutes_left} minutes short.")
