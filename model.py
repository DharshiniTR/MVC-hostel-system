
class Student:
    def __init__(self,stud_id,name,phno,roomno):
        self.stud_id=stud_id
        self.name=name
        self.phno=phno
        self.roomno=roomno

class Outpass:
    def __init__(self,no,leave,returning,reason):
        self.no=no
    
        self.leave=leave
        self.returning=returning
        self.status="pending"
        self.reason=reason



