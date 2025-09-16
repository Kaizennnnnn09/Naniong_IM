list = []

row = int(input("Enter row: "))
column = int(input("Enter column: "))

for x in range(row):
    print(f"\nRow {x+1}:")
    inner_list = []
    
    for y in range(column): 
        num = float(input(f"Enter number {y+1}: "))
        inner_list.append(num) 
    
    list.append(inner_list)

num = float(input("\nSearch: "))

print("\nThe numbers are:")
for x in range(len(list)):
    
    for y in range(len(list[x])):
        print(f"{list[x][y]:.1f}", end=' ')
        
    print()

found_position = []
for x in range(len(list)):
    
    for y in range(len(list[x])):
        if num == list[x][y]:
            position = f"Row {x}, Col {y}"
            found_position.append(position)
            

print(f"\nNumber {num} found at", end=' ')
final = " and ".join(found_position)
print(final)