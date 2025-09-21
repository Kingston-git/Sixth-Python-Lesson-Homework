def analyze_time(n):
    print("The number entered by the user is", n)

    print("First loop: O(n)")
    print("Second loop: O(log n)")
    print("Third loop: O(1)")

    print("Total Time Complexity: O(n)\n")

# Test with different inputs
analyze_time(10)
analyze_time(20)

print("\nWith any 'n' entered, the time complexity remains the same in Big-O notation.")
