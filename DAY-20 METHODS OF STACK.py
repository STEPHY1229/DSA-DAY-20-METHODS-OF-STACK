#                                   METHODS OF STACKS

# MONOTONIC - LIFO
'''ASCENDING MONOTONIC
DESCENDING MONOTONIC
ARRANGING THE DATA IN A ASCE/DESC
TIME COMPLEXITY: O(n)'''



# write a code to manipulate a STACK to MONOTONIC INCREASING (ASCENDING) STACK
# write a code to manipulate a STACK to MONOTONIC DECREASING (DESCENDING) STACK
# write a code to find the NEXT BIGGEST NUMBER on its RIGHTSIDE OF EACH ELEMENT
# write a code to find the NEXT BIGGEST NUMBER on its LEFTSIDE OF EACH ELEMENT 
# write a code to print the NEXT BIGGEST NUMBER OF EACH ELEMENT CIRCULAR


# write a code to manipulate a STACK to MONOTONIC INCREASING (ASCENDING) STACK

'''stack=[]
arr=list(map(int,input("Enter Numbers:").split()))
for n in arr:
    while stack and (stack[-1]>n):
        stack.pop()
    stack.append(n)
    
print("MONOTONIC INCREASING (ASCENDING) STACK:",stack)'''

# DRY-RUN
'''DRY-RUN

1. N=4
STACK=[4], NO ITERATION

2. N=5 STACK=[4,5]
STACK[-1]>5 ==> 5>5 CONDITION FALSE
STACK=[4,5]

3. N=2 
5>2 TRUE; 5 POPED
4>2 TRUE; 4 POPED
STACK=[]
APPEND(N)==>STACK=[2]

4. N=10
2>10 CONDITION FALSE
STACK=[2,10]'''


# write a code to manipulate a STACK to MONOTONIC DECREASING (DESCENDING) STACK

'''stack=[]
arr=list(map(int,input("Enter Numbers:").split()))
for n in arr:
    while stack and (stack[-1]<n):
        stack.pop()
    stack.append(n)
    
print("MONOTONIC DECREASING (DESCENDING) STACK:",stack)'''

# DRY-RUN

'''DRY-RUN
1. N=4
ST=[4], NO ITERATION

2. N=5 ST=[4,5]
ST[-1]==> 5<5 CONDITION FALSE
ST=[4,5]

3. N=2
5<2 T; 5 POP
4<2 T; 4 POP
ST=[]
APPEND(N) ==> ST=[2]

4. N=10
2<10 T; 2 POP
ST=[]
APPEND(N) ==> ST[10]'''


# write a code to find the NEXT BIGGEST NUMBER on its RIGHTSIDE OF EACH ELEMENT
# it prints -1 for greater element

'''stack=[]
arr=list(map(int,input("Enter Elements:").split()))
n=len(arr)
res=[-1]*n
for i in range(n-1,-1,-1):
    while stack and stack[-1] <=arr[i]:
        stack.pop()
    if stack:
        res[i]=stack[-1]
    stack.append(arr[i])
    
print("The NEXT BIGGEST ELEMENT IN AN ARRAY IS:",res)'''


# write a code to find the NEXT BIGGEST NUMBER on its LEFTSIDE OF EACH ELEMENT 
# it prints -1 for each greater element

'''stack=[]
arr=list(map(int,input("Enter Elements:").split()))
n=len(arr)
res=[-1]*n
for i in range(n):
    while stack and stack[-1] <=arr[i]:
        stack.pop()
    if stack:
        res[i]=stack[-1]
    stack.append(arr[i])
    
print("The NEXT BIGGEST ELEMENT IN AN ARRAY IS:",res)'''


# write a code to print the NEXT BIGGEST NUMBER OF EACH ELEMENT CIRCULAR

'''stack=[]
arr=list(map(int,input("Enter Elements:").split()))
n=len(arr)
res=[-1]*n
for i in range(2*n-1,-1,-1):
    while stack and stack[-1] <=arr[i%n]:
        stack.pop()
    if i<n:
        if stack:
            res[i]=stack[-1]
    stack.append(arr[i%n])
    
print("The NEXT BIGGEST ELEMENT IN AN ARRAY IS:",res)''' 