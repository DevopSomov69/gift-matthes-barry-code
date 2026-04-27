pizza_type = ['peperomi', 'chieckenranch', 'creamyboy']
friends_pizza = pizza_type[:]
pizza_type.append('four cheezy')
for pizza in pizza_type:
    print(f"{pizza.title()}, yes")
print("Yes, I like it")
print("My favorite pizza:", pizza_type)


friends_pizza.append('russian')
for pizza in friends_pizza:
    print(f"{pizza.title()}, yes")
print("My friends favorite pizza:", friends_pizza)