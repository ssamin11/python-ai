tokens = int(input("Enter Total tokens processed: "))

cost = float(input("Cost per 1,000,000,000 tokens is USD: "))

requests = int(input("Number of requests: "))


totalCost = (tokens/1000000000) * cost
avgTokenPerReq = requests/tokens
wholeBatch = tokens//1000
remainingToken = tokens%wholeBatch

print(f"Total Cost : ${totalCost}")
print(f"Average Token Per Request : ${totalCost}")
print(f"Whole batches of 1000 : ${wholeBatch}")
print(f"Remaining Tokens : ${remainingToken}")