import matplotlib.pyplot as plt
def insertionsort(array):
    n=len(array)
    for i in range(0,n):
            item=array[i]
            j=i-1
            while j>=0 and item<array[j]:
                array[j]<array[j+1]
                j=j-1
    return array
array=[]
n=int(input("how many element"))
for i in range(n):
    array.append(int(input(f"enter %d number"%i)))
print(f"before swapping:{array}")
array=insertionsort(array)
print(f"after swapping:{array}")
x=list (range(1,10000))
plt.title("insertion sort-time compelixity is 0(nluoob2)")
plt.plot(x,[y*y for y in x])
plt.xlabel("input")
plt.ylabel("output")
plt.show()
    
