def book():
 d = {1: "panchtantra", 2:"atomic habits", 3: "can you hurt me ", 4:"adventure", 5:"ikigai" }
 print("available books: ")
 num = int(input("\n enter the books: "))
 if num in d:
    print("book name",d[num] )
 else :
    print("invalid number")
book()
