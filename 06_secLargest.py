# class Array:
#     @staticmethod
#     def SecLargest(input):
#         n= len(input)
#         secLargest = float('-inf')
#         largest = float('-inf')
#         for i in range(0,n):
#             if input[i]>largest:
#                 secLargest = largest
#                 largest = input[i]
#             if input[i]< largest and input[i]>secLargest:
#                 secLargest=input[i]
#         return secLargest




# input= list(map(int,input("Enter space saperated values: ").split()))
# obj = Array()
# print(obj.SecLargest(input))





class Arrayy:
    def SecLargest(self,input:list)->list:
        n= len(input)
        largest = float('-inf')
        seclargest = float('-inf')
        for i in range(0,n):
            if input[i]>largest:
                seclargest = largest
                largest = input[i]
            if input[i]<largest and input[i]>seclargest:
                seclargest = input[i]
        print("Largest: ",largest)
        print("Second Largest: ",seclargest) # we can return too, instead of printing here.

input = list(map(int,input("Enter the values: ").split()))
obj = Arrayy()
print(obj.SecLargest(input))
            
