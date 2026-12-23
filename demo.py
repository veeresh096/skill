def move(arr):
    j=0
    for i in range (len(arr)):
        if arr[i]<0:
            arr[i],arr[j]=arr[j],arr[i]
            j+=1
    return arr
arr=[-1,-34,23,56,78,-12]


print("Elements before Moving Negative values to One side: ")
for num in arr:
    print (num, end=" ")
print()
ans=move(arr)
print("Elements after Moving Negative values to One side: ")

for num in ans:
    print (num, end=" ")
print()
