guest = ['Jim', 'Bim', 'Lu']
del guest[0]
print(guest)
guest.append('Nik')
guest.insert(0, 'Bob')
print(guest)
event = f"Hello, {guest[0]}, welcome to my birthday"
print(event.title())
event = f"Hello, {guest[1]}, welcome to my birthday"
print(event.title())
event = f"Hello, {guest[2]}, welcome to my birthday"
print(event.title())
event = f"Hello, {guest[3]}, welcome to my birthday"
print(event.title())
