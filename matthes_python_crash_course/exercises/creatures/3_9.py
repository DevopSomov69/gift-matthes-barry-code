guest = ['Jim', 'Bim', 'Lu']
print(guest)
pooped_guest = guest.pop()
event = f"Hello, {pooped_guest}, you Looser"
print(event.title())
event_no_loser = f"Hello, {guest}, welcome to my birthday"
print(event_no_loser.title())
count_guests = len(guest)
print(count_guests)