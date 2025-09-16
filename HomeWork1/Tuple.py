tuples = ()

row = int(input("Enter row: "))
column = int(input("Enter column: "))

for i in range(row):
    print(f"\nRow {i+1}:")
    inner_list = []
    
    for j in range(column):
        num = float(input(f"Enter number {j+1}: "))
        inner_list.append(num) 
    inner_tuple = tuple(inner_list)
    tuples += (inner_tuple,)

search_num = float(input("\nSearch: "))

print("\nThe numbers are:")
for i in range(len(tuples)):
    
    for j in range(len(tuples[i])):
        print(f"{tuples[i][j]:.1f}", end=' ')
        
    print()

found_position = []
for i in range(len(tuples)):
    
    for j in range(len(tuples[i])):
        if search_num == tuples[i][j]:
            position = f"Row {i}, Col {j}"
            found_position.append(position)
            
print(f"\nNumber {search_num} found at", end=' ')
final = " and ".join(found_position)
print(final)