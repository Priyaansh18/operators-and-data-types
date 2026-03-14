amount=int(input("amount="))

notes_500=amount//500
amount=amount%500

notes_200=amount//200
amount=amount%200

notes_100=amount//100
amount=amount%100

notes_50=amount//50
amount=amount%50

print("notes of 500:",notes_500)
print("notes of 200:",notes_200)
print("notes of 100:",notes_100)
print("notes of 50:",notes_50)
print("remaining amount:",amount)

cricket_player_name="Virat Kohli"
country="India"
print(len(cricket_player_name))
print(cricket_player_name[0])
print(cricket_player_name[7])
player_info= cricket_player_name + "  " +country
print(player_info)

#slice
print(cricket_player_name[:6])
print(cricket_player_name[:])
print(cricket_player_name[6:])
print(cricket_player_name[-1:])

x=input("Enter a value of x:")
y=input("Enter a value of y:")

#swapping
temp=x
x=y
y=temp

#displaying results after swapping

print("value of x after swapping:",x)
print("value of y after swapping:",y)