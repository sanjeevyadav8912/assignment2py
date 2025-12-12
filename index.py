# Define a function that takes two arguments
def calculate_rectangle_area(length, width):
    """
    Calculates and returns the area of a rectangle.
    """
    # Simple calculation
    area = length * width
    return area

# Call the function with specific values
room_length = 10.5
room_width = 7.0

# Store the result in a variable
result_area = calculate_rectangle_area(room_length, room_width)

print(f"A rectangle with a length of {room_length} units and a width of {room_width} units")
print(f"has an area of: {result_area} square units.")