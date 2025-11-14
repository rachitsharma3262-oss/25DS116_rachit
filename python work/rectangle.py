class rectangle :
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def _area(self):
        return self.length*self.width

result = rectangle(4,5)
print(result.area())

