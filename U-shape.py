s = float(input("Enter total width (s): "))
q = float(input("Enter inner width (q): "))
g = float(input("Enter left height (g): "))
w = float(input("Enter right height (w): "))

thickness = (s - q) / 2

area_u = (g * thickness) + (w * thickness) + (q * thickness)
print(f"Area of the U-shape: {area_u}")