colours = ['red','orange','purple','grey','audi']

for colour in colours:
    print(colour)

print('\n')
for colour in colours:
    print(colour.title() + " is a colour")

print('\n')
for colour in colours:
    print(colour.title() + " is a colour")
    print("This is a bright colour : " + colour.title() + '\n')

print("These were all the colours.")

print('\n')
for colour in colours:
    if(colour == "audi"):
        print(colour.title() + " is a car.")
    else:
        print(colour.title() + " is a colour")