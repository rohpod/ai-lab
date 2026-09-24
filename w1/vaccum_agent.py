# ---- Simple Reflex Agent: no goal check, just reacts, fixed steps ----
A, B, loc = "Dirty", "Dirty", "A"
print("Simple Reflex Agent")
for _ in range(4):
    status = A if loc == "A" else B
    print(f"Loc={loc} Status={status}")
    if status == "Dirty":
        print("Suck")
        if loc == "A":
            A = "Clean"
        else:
            B = "Clean"
    else:
        print("Move")
        loc = "B" if loc == "A" else "A"

# ---- Goal-Based Agent: stops when goal (both clean) is met ----
A, B, loc = "Dirty", "Dirty", "A"
print("\nGoal-Based Agent")
while not (A == "Clean" and B == "Clean"):
    status = A if loc == "A" else B
    print(f"Loc={loc} Status={status}")
    if status == "Dirty":
        print("Suck")
        if loc == "A":
            A = "Clean"
        else:
            B = "Clean"
    else:
        print("Move")
        loc = "B" if loc == "A" else "A"
print("Goal reached — stop")
