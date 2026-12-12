class LibraryMember:
    def __init__(self,name,member_type,orverdue_days):
        self.name=name
        self.member_type=member_type
        self.__overdue_days=overdue_days
    def get_overdue_days=overdue_days
        return self.__overdue_days
    def calculate_fine(self):
        if self.member_type=="regular"
            return self.get_overdue_days()*5
        elif self.member_type="premium":
            return self.get_overdue_days()*2
    def display(self):
        print("Member name:",self.name)
        print("fine:",self.calculate_fine())
name=input("enter member name:")
member_type=input("enter member type:").Lower()
days=int(input("enter overdue days:"))
member=LibraryMember(name,member_type,days)

