class student:
    def __init__(self , name:"str", rollNumber : "int" , id):
        self.name = name
        self.rollNumber = rollNumber    
        self.id = id

   
s1 = student("hassan",208,45667)
    
print(s1.__dict__)
    