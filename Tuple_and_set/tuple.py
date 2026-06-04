def display_coordinates(coords):
    if not isinstance(coords, tuple):
        print("Invalid input")
        return

    if len(coords) != 2:
        print("Coordinates must contain X and Y values")
        return

    x, y = coords

    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        print("Coordinates must be numbers")
        return

    print(f"Coordinates: X = {x}, Y = {y}")

coordinates = (10, 20)

display_coordinates(coordinates)