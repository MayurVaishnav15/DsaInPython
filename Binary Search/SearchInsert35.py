# class SearchInseartPosition:
#     @staticmethod
#     def bs(input:list,target:int):
#         i = 0
#         n =len(input)
#         while(i<=n):
#             if(input[i]>=target):
#                 return i
#             else:
#                 i=i+1
#         return i

# Arr = list(map(int,input("Enter Array: ").split()))
# target = int(input("Enter Target: "))
# obj = SearchInseartPosition()
# print(obj.bs(Arr,target))



# Optimal Binary Search O(logN) time complexity , O(1) Space Complexity
class SearchInseartPosition:
    @staticmethod
    def bs(arr,x):
       n=len(arr)
       floor = -1
       ceil = -1
       low= 0
       high= n-1
       while(low<=high):
           mid = low+(high-low)//2
           if(arr[mid]==x):
               return arr[mid]
           elif(arr[mid]>x):
                ceil= arr[mid]
                high = mid-1
           else:
               floor = arr[mid]
               low = mid + 1
       return [floor,ceil]
               
    
Arr = list(map(int,input("Enter Array: ").split()))
target = int(input("Enter Target: "))
obj = SearchInseartPosition()
print(obj.bs(Arr,target))