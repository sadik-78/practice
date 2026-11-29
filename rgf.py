# class company: #class 
#     company_name= "----DRAG SAPPLIER'S RANK----" #class variable
#     def __init__(self,name,salary,manager):
#         self.__name=name            #Instance Variable
#         self.__salary=salary
#         self._manager=manager

#     @classmethod                      #class method
#     def change_company_name(cls,name):
#         cls.change_company_name = name
        
#     def get_name(self): #getter method
#         return self.__name

#     def get_salary(self): #getter method
#         return self.__salary

#     def get_manager(self): #getter method
#         return self._manager

#     def set_salary(self,password,salary): #setter method
#         if password == "0121":
#             self.__salary=salary
#             print(f"SALARY:{self.__salary}")
#         else:
#             print("INVALIDE ACCESS")

#     @staticmethod           #static method
#     def promotion(codework):
#         if codework == "001":
#             return "DRAG DEALER RIGHT HAND"
#         else:
#             return None       
# a=company("RAHIM","$10000","SAPPLIERS 1")   #onjects

# company.change_company_name("----MAFIA MEMBER LIST----")
# print(a.change_company_name)
# print(f"NAME:{a.get_name()}")

# role = a.get_manager()
# promotion_role = company.promotion("001")
# if promotion_role:
#     role = promotion_role
#     print(f"ROLE: NOW YOU PROMOTED TO {role}")
# else:
#     print(f"ROLE:{role}")
# a.set_salary("0121","$9999999999")

# class brand:       #accosiation
#     def __init__(self,brands):
#         self.brands=brands

# class student_info:
#     def __init__(self,names,laptops):
#         self.names=names
#         self.laptopsa=laptops

#     def show(self):
#         print(f"{self.names} er ekta laptop ache jar brand holo {self.laptopsa.brands}")
# c1=brand("MACBOOK")
# c2=student_info("fahad",c1)
# c2.show()
