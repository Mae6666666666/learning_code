scores = []

for i in range(12):
    score = int(input(f"Enter score {i+1}: "))
    scores.append(score)


distinction = 0
merit = 0
passed = 0
fail = 0

for score in scores:
    if score >= 70:
        distinction += 1
    elif score >= 55:
        merit += 1
    elif score >= 40:
        passed += 1
    else:
        fail += 1

highest = max(scores)
lowest = min(scores)

# Output results
print("\nResults:")
print("Distinction:", distinction)
print("Merit:", merit)
print("Pass:", passed)
print("Fail:", fail)
print("Highest score:", highest)
print("Lowest score:", lowest)