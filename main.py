def longest_consecutive_ones(n):
    count=0
    max_count=0
    while n!=0:
        n=n&(n<<1)
        count+=1
        max_count=max(max_count,count)

    return max



num=int(input("enter a number"))
print("binary representation:",bin(num)[2:1])

print("longest consecutive :",longest_consecutive_ones(num))