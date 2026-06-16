class vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __sub__(self, other):
        return vector(self.x - other.x, self.y - other.y)
class point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def addVector(self, v: vector):
        self.x += v.x
        self.y += v.y

def main():
    p1 = point(5.0, 7.0)
    p2 = point(2.0, 3.0)

    # Subtract the two points to get a vector
    v = vector(p1.x - p2.x, p1.y - p2.y)

    print(f"Vector from p2 to p1: ({v.x}, {v.y})")

if __name__ == "__main__":
    main()