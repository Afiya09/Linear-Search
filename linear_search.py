#linear Search
def liner_search(arr,x):
    for i in range(0,len(arr)):
        if arr[i]==x:
            return i
    return -1

#driver code
arr=[10,50,30,18,7,99]
x=18

#function call
result=liner_search(arr,x)
if result==-1:
    print("The element is not found ")
else:
    print("the element is found in this array at index",result)
