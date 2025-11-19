import sys
if len(sys.argv) == 5:
    script_name = sys.argv[0]
    name=sys.argv[1]
    engine=sys.argv[2]
    seating=sys.argv[3]
    price=sys.argv[4]
else:
    script_name = sys.argv[0]
    name="scorpio"
    engine="500"
    seating="4"
    price="20000"
print("Car specification sheet:")
print("Name:",name)
print("Engine:",engine) 
print("Seating Capacity:",seating)
print("Price:",price)
