rows= int(input('Enter no of rows'))
cols=int(input('Enter no of Columns'))

matrix=[]

print('Enter Matrix elements row wise:')
for i in range(rows):
    row=list(map(int, input().split()))
    matrix.append(row)
    
print('|n Matrix:')
for row in matrix:
    print(row)
    
print('\n Row wise Sum:')
for i in range(rows):
    row_sum=0
    for j in range(cols):
        row_sum+=matrix[i][j]
    print( 'f' rows{i} : {row_sum} )


print('\n Column wise Sum:')
for i in range(cols):
    row_sum=0
    for j in range(cols):
        row_sum+=matrix[i][j]
    print( 'f' column {i} : {row_sum})


key=int(input('\n Enter Value to search:'))
found=false

for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == key:
            print('Value {key} found at position')
            found = true 

if not found:
    print('value{key} is not found')           
            

