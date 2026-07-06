#input we need from the user
#total rent
#total food order for snacking
#electicty unit spend
#charge per unit
#person living in room/flat


#output
#total amount you have to pay

rent =int(input("Enter your hotel/flat rent:"))
food = int(input("Enter the amount of food ordered :"))
electricity = int(input("Enter the total of electricity unit spend:"))
charge = int(input("Enter the  charge per unit:"))
persons = int(input("Enter the number of persons living in the room/flat:"))

total_bill = electricity * charge

output = ("food + rent + total_bill")//persons


print("Each person will  pay:", output)