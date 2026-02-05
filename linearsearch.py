n=int(input("enter total number of elements : "))
arr=[]
for i in range(n):
    arr.append(int(input()))

key=int(input('enter the number to be searched : '))
for i in range(n):
    if arr[i]==key:
        print('number found at index',i)
        break
else:
    print('number not found')