 class person:
     def __init__(self,name,age):
         self.age = age 
         self.__name = name 
 p1 = person("Rachit", 40)
  print(p1.__name)
 print(p1.age)


