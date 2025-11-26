from datetime import datetime

#hotel is a dictionary of room numbers and availability

hotel={101:["Available",""],102:["Available",""],103:["Available",""],104:["Available",""],105:["Available",""],201:["Available",""],202:["Available",""],203:["Available",""],204:["Available",""]}

#defing mainmenu function
def mainmenu():
    while True:
        print("------------------------------------------------------------")
        print("Welcome To Shree Krishna Hotel")
        print("1.Available rooms")
        print("2.Book a room")
        print("3.Return a room")
        print("0.exit")
        print("------------------------------------------------------------")
        num=int(input("enter a number from the menu to know its details: "))   #num is the input to invoke the function
        print("------------------------------------------------------------")
        if num==1:
            print(" ")
            available()
        elif num==2:
            print(" ")
            booking()
        elif num==3:
            print(" ")
            returnroom()
        else:
            exit()
# defining available function
def available():
    for key in hotel:     #invoking keys from hotel dictinary
        print(key,"\t", hotel[key][0])

#defining booking function
def booking():
    #inputting the details of the customer
    name=input("name of the head: ")   
    id1=input("Adhaar No.: ")
    pho=input("phone number: ")
    room=int(input("Enter the room no. you want to allot"))
    user_input=input("Enter a date (YYYY-MM-DD): ")
    user_date = datetime.strptime(user_input, '%Y-%m-%d').date()
    hotel[room][0]=name
    hotel[room][1]=user_date

#defining returnroom function
def returnroom():
    #inputting return date from the user
    room=int(input("Enter the room no. you want to return"))
    
    if hotel[room][0]== "Available":
        print("Wrong Room")
    
    else:
        today = datetime.now().date()
        bill = ((today - hotel[room][1]).days + 1) * 2300
        print("Room Returned")
        print("You need to pay Rs.", bill)
        hotel[room][0]= "Available"
        hotel[room][1]= ""

mainmenu()
