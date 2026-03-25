class student:
    def __init__(self,name,reg_no,marks,branch,address,contact):
        self.name = name
        self.reg_no = reg_no
        self.marks = marks
        self.branch = branch
        self.address = address
        self.contact = contact
    def display(self):
        print("Name:", self.name)
        print("Reg_no:", self.reg_no)
        print("Marks:", self.marks)
        print("Branch:", self.branch)
        print("Address:", self.address)
        print("Contact:", self.contact)
s1 = student(
    "Kalpana",
    192323016,
    90,
    "Agricultural Engineering",
    "Tirupati",
    8977013775
)
s2 = student(
    "Bhavya",
    192319042,
    92,
    "Biomedical Engineering",
    "Ananthapur",
    7893111461
)
s3 = student(
    "Sameera",
    192372172,
    85,
    "CSE",
    "Obuladevaracheruvu",
    8092381784
)
s1.display()
s2.display()
s3.display()