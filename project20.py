def get_integer(prompt):
    """Safely get an integer from the user."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")

def generate_squares(start, end):
    """Generate list of squares between start and end (inclusive)."""
    return [num ** 2 for num in range(start, end + 1)]

def separate_odd_even(numbers):
    """Separate numbers into odd and even lists."""
    even = [n for n in numbers if n % 2 == 0]
    odd = [n for n in numbers if n % 2 != 0]
    return even, odd

# --- Main Program ---
start = get_integer("Enter start of range: ")
end = get_integer("Enter end of range: ")

# Ensure start <= end
if start > end:
    start, end = end, start  # Swap if user entered in reverse

squares = generate_squares(start, end)
even_squares, odd_squares = separate_odd_even(squares)

print(f"\nSquares between {start} and {end}: {squares}")
print(f"Even squares: {even_squares}")
print(f"Odd squares: {odd_squares}")