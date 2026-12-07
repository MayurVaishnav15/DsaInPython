# nums = [1,2,3,4,5,6,7,8,5,9,10]
# hashmap=dict()
# n= len(nums)
# for i in range(0,n):
#     hashmap[nums[i]] = hashmap.get(nums[i],0)+1
# print(hashmap[5])




# Goal: Count how many times each number from 'm' appears in 'n'.
# Step 1: Tally all counts in 'n' once using the number itself as the index.
# Step 2: Look up each number from 'm' directly in 'hash_list' (0 if out of range 1–10).
# n = [1,2,4,4,5,6,9,7,8,7,8,2,2,3,1,1,9,10,10,9,10]
# m = [2,23,32,1,9,7,5,3,10,111] 

# hash_list = [0]* 11
# for num in n:
#     hash_list[num] += 1 
# print(hash_list)
# res=[]
# for num in m:
#     if num>10 or num<1:
#         res.append(0)
#     else:
#         res.append(hash_list[num])    #If num is 4, it jumps straight to index 4 of hash_list, grabs the count stored inside that slot (2), and puts 2 into res.
# print(res)


# HASH DICTIONARY / Same as above just optimal hasing code
# nums = [1,2,4,4,5,6,9,7,8,7,8,2,2,3,1,1,9,10,10,9,10]
# m = [2,23,32,1,9,7,5,3,10,111] 
# hash_map = {}
# size = len(nums)
# for i in range(0,size):
#     hash_map[nums[i]] = hash_map.get(nums[i],0)+1
# res_dict = {}
# for i in range(0,len(m)):
#     res_dict[m[i]] = hash_map.get(m[i],0)
# print(res_dict)
# print(hash_map)


# nums = [1,2,4,4,5,6,9,7,8,7,8,2,2,3,1,1,9,10,10,9,10]
# m = [2,23,32,1,9,7,5,3,10,111] 

# hashmap = {}
# for i in range(0,len(nums)):
#     hashmap[nums[i]] = hashmap.get(nums[i],0)+1
# print(hashmap.values())

# res_dict = {}
# for i in range(0,len(m)):
#     res_dict[m[i]] = hashmap.get(m[i],0)
# print(res_dict.values())


# leetcode 387
# class Solution():
#     def firstUniqChar(self, s):
#         count = {}
#         for i in s:
#             count[i] = count.get(i,0)+1
#         print(count)

#         for i in range(0,len(s)):
#             if count[s[i]] == 1:
#                 return i
            
#         return -1

# object = Solution()
# print(object.firstUniqChar('lovelezetcvode'))














# CHARACTER VALUES 
# s= "akswtpxzo"
# q= ["d","a","y","x"]
# hash_list = [0]*27
# for ch in s:
#     ascii_val = ord(ch)
#     index = ascii_val-97
#     hash_list[index]+=1
# dict={}
# for ch in q:
#     ascii_val = ord(ch)
#     index = ascii_val-97
#     dict[ch] = hash_list[index]
# print(dict)









