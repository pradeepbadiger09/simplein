import sys

# Check correct number of arguments
if len(sys.argv) != 4:
    print("Usage: python simple_interest.py <principal> <rate> <time>")
    sys.exit()

# Read inputs from command-line
principal = float(sys.argv[1])
rate = float(sys.argv[2])
time = float(sys.argv[3])

# Calculate Simple Interest
simple_interest = (principal * rate * time) / 100

# Print result
print("Simple Interest:", simple_interest)
