class _2D_Dimension:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(f"The first dimension is {self.x}. Second dimension is {self.y}")


class _3D_Dimension(_2D_Dimension):
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z
    def show(self):
        print(f"First Dimension is {self.x}.Second Dimension is {self.y}. Third Dimension is {self.z}")



a = _3D_Dimension(1, 2, 3)
a.show()
b = _2D_Dimension(1, 2)
b.show()