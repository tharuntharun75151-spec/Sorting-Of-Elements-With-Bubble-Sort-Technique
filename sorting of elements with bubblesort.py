def BubbleSort(arr):
    n=len(arr)
    for i in range(n-1,-1,-1):
        for j in range(i+1):
            if arr[i]<arr[j]:
                arr[i],arr[j]=arr[j],arr[i]
    return arr
arr=list(map(int,input().split())) 
print(BubbleSort(arr))