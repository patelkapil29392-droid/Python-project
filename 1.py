
def add_contact(contact,contnum):#CONTACT ADD
    for i in l:
        if i['name'].casefold().replace(" ","")==contact.casefold().replace(" ","")  and i['mobileno']==contactnum:
          print('CONTACT IS EXSIST')
          return 
    d={'name':contact,'mobileno':contnum}
    l.append(d)
    print('CONTACT NUMBER ARE SAVED SUCCESSFULLY!')

def display_contacts():# CONTACT DISPLAY
    if l==[]:
        print(' NO CONTACT IS HERE ')
    else:
        print('CONTACTS ARE')
       
        print(l)

def delete_contact(contact): # CONTACT DELETE
    length=len(l)
    if l==[]:
        print(' NO CONTACT IS HERE ')
    else: 
       
        for i in l:
            if i['name'].casefold().replace(" ","")==contact.casefold().replace(" ",""):
                l.remove(i) 
        if len(l)!=length: 
          print('CONTACT ARE SUCCESSFULLY DELETED!')
        else:
          print('CONTACT NOT EXSIST') 
    

def modify_contact(contact,contactnum):
    length=len(l)
    if l==[]:
        print(' NO CONTACT IS HERE ')
    else:
        for i in l:
          if i['name'].casefold().replace(" ","")==contact.casefold().replace(" ",""): 
            i['mobileno']=contactnum
            print('CONTACT ARE SUCCESSFULLY MODIFIED!')
          else:
            print('CONTACT NOT EXSIST') 
              
def search_contact(contact):
    if l==[]:
        print(' LIST IS EMPTY')
    else:
        for i in l:
            if i['name'].casefold().replace(" ","")==contact.casefold().replace(" ",""):
                print(i)
            else:
                print('CONTACT NOT EXSIST')



l=[]
d={}


choice =100
while(choice!=0):
    print('''-----THIS IS A CONTACT BOOK-----
          ENTER 1. ADD CONTACT
          ENTER 2. FOR VIEW CONTACT 
          ENTER 3. FOR DELETE CONTACT 
          ENTER 4. FOR MODIFY THE CONTACT 
          ENTER 5. FOR SEACH  THE CONTACT
          ENTER 0. FOR EXIT  THE CONTACT BOOK ''')
    try:
         a=int(input(' ENTER THE CHOICE '))
    except ValueError:
        print('ENTER VALID CHOICE')
    else:
     if a==1:
    
        contact=input('enter  contact name ')
        contactnum=int(input('enter  contact number '))
     
        add_contact(contact,contactnum)
        
     elif a==2:
        display_contacts()

     elif a==3:
            contact=input('enter  contact name to be deleted ')
            delete_contact(contact)
     elif a==4:
        contact=input('enter  contact name to be modified ')
        contactnum=int(input('enter  contact number '))
        modify_contact(contact,contactnum)
     elif a==5:
        contact=input('enter  contact name to be searched ')
        search_contact(contact)
     elif a==0:
        exit(0)
     else:
        print('INVALID INPUT')
    

        