# i=10
# while i>=0:
#     if i == 5:
#        i-=1
#        continue
#     print(f"{i}")
#     i-=1
# print("done")

# i=0
# while i<=10:
#     if i%2 == 0:
#         i+=1
#         continue
#     print(f"{i}")
#     i+=1

# set=[1, 4, 9, 16, 25, 36, 49, 64, 81,100]
# x=0
# for i in set:
#     if i == 25 :
#         print(f"{i}is found at idx{x}")
#     x+=1
# else:
#     print(f"loading")
    
# n=int(input("please enter your number\n"))
# for j in range (1,11):
#     print(f"{n*j}")

# n=int(input("ENTER A NUMBER"))
# i=1
# j=0
# while i<=n:
#     j+=i
#     i+=1
# print(f"{j}")

n=int(input("please enter a nummber"))
j=1
for i in range(1,n+1):
    mul=n*i
print(f"factorial of {n} is {mul}")