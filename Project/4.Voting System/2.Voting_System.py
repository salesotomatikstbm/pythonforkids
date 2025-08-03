candidates = ["A", "B", "C"]

print("Welcome to the Voting System!")
print("Candidates:")
for i, candidate in enumerate(candidates, 1):
    print(f"{i}. {candidate}")

votes = [0, 0, 0]

for i in range(5):
    choice = int(input(f"Voter {i+1}, please vote (1/2/3): "))
    if 1 <= choice <= 3:
        votes[choice-1] += 1
    else:
        print("Invalid vote!")

print("\nVoting Results:")
for i, candidate in enumerate(candidates):
    print(f"{candidate}: {votes[i]} votes")

winner_index = votes.index(max(votes))
print(f"The winner is {candidates[winner_index]}!") 
