import hello
import stats_util

# Greet a user
message = hello.greet("Alice")
print(message)  # Output: Hello, Alice!

# Calculate statistics on a dataset
data = [10, 20, 30, 40, 50]
average = stats_util.calculate_mean(data)
print(f"Mean: {average}")  # Output: Mean: 30.0
