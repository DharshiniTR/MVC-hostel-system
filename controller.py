from datetime import datetime
class Controller:
    def __init__(self,model,view):
        self.model=model
        self.view=view
        self.entry={}
        self.requests={}

    def add_student(self,stud_id,name,phno,roomno):
        if stud_id in self.entry:
            self.view.show("student data already EXISTS")
            return
        s=self.model.Student(stud_id,name,phno,roomno)
        self.entry[stud_id]=s
        self.view.show("student added successfully")

    def show_students(self):
        if not self.entry:
            self.view.show("no student details")
            return
        self.view.show("student details:")
        for s in self.entry.values():
            self.view.show(f"{s.stud_id} {s.name} {s.phno} {s.roomno}")

    def view_status(self,stud_id):
        if stud_id not in self.requests:
            self.view.show("no student request processed")
            return
        v=self.requests[stud_id].status
        self.view.show(f"{stud_id} outpass is {v}")



    def request(self,stud_id,leave,returning,reason):
        if stud_id in self.requests:
            old=self.requests[stud_id]
            if old.status in ("pending","accepted"):
                self.view.show("already requested"+old.status)
                return
        if stud_id not in self.entry:
            self.view.show("student data not found")
            return
        if reason=="":
            self.view.show("reason cannot be empty")
            return
        o=self.model.Outpass(stud_id,leave,returning,reason)
        self.requests[stud_id]=o
        self.view.show("outpass request sent")

    def approve(self,stud_id):
        o=self.requests[stud_id]
        self.view.show(o.reason)
        if o.status!="pending":
            self.view.show("already checked")
            return
        if o.status=="pending":
            l=datetime.strptime(o.leave,"%d-%m-%Y")
            r=datetime.strptime(o.returning,"%d-%m-%Y")
            if 0<=(r-l).days<=2:
                o.status="accepted"
                self.view.show("outpass approved")
            else:
                o.status="rejected"
                self.view.show("outpass not approved permission is not allowed for more than 2 days")
    




