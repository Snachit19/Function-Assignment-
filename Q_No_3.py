def calculate_sum(start,end):
    sum = 0
    for i in range(start,end+1):
        sum += i
    print(sum)
x = int(input("Enter the first numnber:"))
y = int(input("Enter the second number:"))
calculate_sum(x,y)