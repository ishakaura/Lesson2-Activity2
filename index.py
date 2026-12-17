
# Expected Calls Program

# Number of calls and their probabilities
calls = [0, 1, 2, 3, 4]
probability = [0.1, 0.2, 0.3, 0.25, 0.15]

# Calculate expected calls
expected_calls = 0

for i in range(len(calls)):
    expected_calls += calls[i] * probability[i]

print("Expected Number of Calls =", expected_calls)
