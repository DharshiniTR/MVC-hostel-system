import model
from controller import Controller
from view import View

v=View()
c=Controller(model,v)
while True:
    v.show("============================choose category=========================================")
    
    v.show("1.students")
    v.show("2.warden")
    
    v.show("3.exit")
    choice=v.ask("choose between 1 and 3:")
    if choice=="1":
        v.show("===========================student category=======================================")
        
        v.show("A.request outpass")
        v.show("B.check outpass status")
        st=v.ask("choose any one A or B:").upper()
        if st=="A":
            stud_id=v.ask("enter stud id:")
            leave=v.ask("enter leave date in DD-MM-YYYY format:")
            returning=v.ask("enter return date in DD-MM-YYYY format:")
            reason=v.ask("enter the reason for req outpass:")
            c.request(stud_id,leave,returning,reason)
           
        elif st=="B":
            stud_id=v.ask("enter stud id to check status:")
            c.view_status(stud_id)

    elif choice=="2":
        v.show("===========================warden category==========================================")
       
        v.show("A.add students")
        v.show("B.view students")
        v.show("C.approve outpass")
        wd=v.ask("choose A or B or C:").upper()
        if wd=="A":
            stud_id=v.ask("enter stud_id")
            name=v.ask("enter student name:")
            phno=v.ask("enter ph no:")
            roomno=v.ask("enter roomno:")
            c.add_student(stud_id,name,phno,roomno)
        
        elif wd=="C":
            stud_id=v.ask("enter stud id:")
            c.approve(stud_id)
        elif wd=="B":
            c.show_students()

    elif choice=="3":
        exit()
