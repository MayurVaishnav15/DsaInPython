# class Solution:
#     @staticmethod
#     def isArmstrong(n : int ) -> bool:
        
#         nod= len(str(n))
#         total=0
#         chk=n
#         while(chk>0): #123
#             last = chk%10
#             total= total + last**nod
#             chk//=10
#         return True if total == n else False

# n = int(input("Enter a number : "))
# print(Solution.isArmstrong(n))


# class Solution:
    
#     def isArmstrong(self,n : int ) -> bool:
        
#         nod= len(str(n))
#         total=0
#         chk=n
#         while(chk>0): #123
#             last = chk%10
#             total= total + last**nod
#             chk//=10
#         return True if total == n else False

# if __name__ == "__main__":
#     obj = Solution()
#     try:
#         user_input = int(input("Enter a number : "))
#         print(obj.isArmstrong(user_input))
    
#     except ValueError:
#         print("Enter Valid Input")




# class arm:
#     def func(self,input:int):
#         p = len(str(input))
#         chk = input
#         total = 0
#         for i in range(0,p):
#             last = input%10
#             total += last**p
#             input//=10
#         print(total)
#         if total == chk:
#             print("Armstrong Number")
#         else:
#             print("Not")

# obj = arm()
# obj.func(1634)







class Arm:
    def ArmstrongNumber(self, n:int)->str:
        nod = len(str(n))
        chk = n
        total =0
        while(n>0): #123
            last = n%10
            total = total + last**nod
            n//=10
        if (total == chk):
            return 'Armstrong Number'
        else:
            return "Not Armstrong Number"

if __name__ == "__main__":
    obj = Arm()
    input = int(input("Enter your input: "))
    print(obj.ArmstrongNumber(input))
    



















# class Sol:
#     def funC(self,input:int):
#         lengt = len(str(input))
#         total = 0
#         chk=input

#         for i in range(0,lengt):
#             last = input%10
#             total += last**lengt
#             input//=10
#         if(chk==total):
#             print("Armstrong")
#         else:
#             print("Not Armstrong")

# obj1 = Sol()
# obj1.funC(1634)
