dict = {}

row = int(input("Enter row: "))
column = int(input("Enter column: "))

for x in range(row):
    print(f"Row {x+1}")
    
    for y in range(column):
        num_value = float(input(f"Enter number {y+1}: "))
        dict[(x, y)] = num_value

search_number = float(input("\nSearch number: "))

print("\nThe numbers are:")
for x in range(row):              
    for y in range(column):      
        print(f"{dict[(x, y)]}",end=' ')
    print()  

found_position = []
print(f"Number {search_number} found at",end=' ')

for x in range(row):
    for y in range(column):
        if search_number == dict[(x, y)]:
            position = f"Row {x}, Col {y}"
            found_position.append(position)
            
final = " and ".join(found_position)
print(final)