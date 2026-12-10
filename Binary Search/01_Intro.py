# class Binary:
#     @staticmethod
#     def bs(input:list,target:int)->int:
#         n = len(input)
#         left = 0
#         right = n-1
        

#         while left<=right:
#             mid = left + (right-left)//2
#             if(input[mid] == target):
#                 return mid
#             elif(input[mid]<target):
#                 left = mid+1
#             else:
#                 right = mid-1
#         return mid


# Arr = list(map(int,input("Enter Array: ").split()))
# target = int(input("Enter target value: "))
# obj = Binary()
# print(obj.bs(Arr,target))




# # Recursive Technique
# class Binary:
#     @staticmethod
#     def bs(input,low,high,target):
#         if(low>high):
#             return 
#         mid = low+(high-low)//2
#         if(input[mid]==target):
#             return mid
#         elif(input[mid]<target):
#             return Binary.bs(input,mid+1,high,target)
#         else:
#             return Binary.bs(input,low,mid-1,target)


# Arr = list(map(int,input("Enter Array: ").split()))
# target = int(input("Enter target value: "))
# obj = Binary()
# print(obj.bs(Arr,0,len(Arr)-1,target))






class RecBinarySearch:
    @staticmethod
    def rbs(inputArr:list,target:int,left,right)->int:
        if left>right:
            return
        mid = left+(right-left)//2
        if inputArr[mid]==target:
            return mid
        elif inputArr[mid]<target:
            return RecBinarySearch.rbs(inputArr,target,mid+1,right)
        else:
            return RecBinarySearch.rbs(inputArr,target,left,mid-1)

ArrInput = list(map(int,input("Enter the Array: ").split()))
target = int(input("Enter Target Value: "))
obj = RecBinarySearch()
print(obj.rbs(ArrInput,target,0,len(ArrInput)-1))  