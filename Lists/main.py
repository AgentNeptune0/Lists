#Creating a 1D list
numbers = [2,4,6,8,10]
print(numbers)
numbers.append(5)
print(numbers)
print(numbers[4])
length = len(numbers)
print(length)

#Creating a 2D list
matrix = [
  [3,5,7,11],
  [13,17,19,23],
  [29,31,37,41]  
]

print(matrix)
#Printing the first and third rows from matrix
print(matrix[0])
print(matrix[2])

#Printing individual items from a 2D list.The first square bracket is for the row, and the second one is for the column
print(matrix[1][2])

#Printing the number of rows in a 2D list
print(len(matrix))

#Number of columns in a list
print(len(matrix[1])) 

#Adding a new item to a 2D list
matrix.append([43,47,53,59])
print(matrix)

#For loop to print each individual item from a 2D list
for row in matrix:
    print(row)
    for item in row:
        print(item)

#The user has to ask for an item 
list_2D = []
row = int(input("How many rows do you want?"))
columns = int(input("How many columns do you want?"))
for i in range(row):
    temp=[]
    for j in range(columns):
        num1 = int(input(f"Enter data for row {i} and column {j}"))
        temp.append(num1)
    print(temp)
    list_2D.append(temp)    
print(list_2D)
