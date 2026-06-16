class vector:
    def __init__(self):
        self.x: float
        self.y: float

class point:
    def __init__(self):
        self.x: float
        self.y: float

    def addVector(self, v: vector):
        self.x += v.x
        self.y += v.y

def main():
    p = point()
    p.x = 1.0
    p.y = 2.0

    v = vector()
    v.x = 3.0
    v.y = 4.0

    # Add the vector to the point three times
    p.addVector(v)
    p.addVector(v)
    p.addVector(v)

    print(f"New point coordinates: ({p.x}, {p.y})")

if __name__ == "__main__":
    main()
