import dataBase as db


def makeMember(memberID, memberName):
    memberID = memberID.strip().upper()
    if memberID[0] == "S":
        return student(memberID, memberName)
    elif memberID[0] == "T":
        return teacher(memberID, memberName)
    else:
        return None

def ask(conn, text):
    conn.sendall(text.encode('utf-8'))
    return conn.recv(1024).decode('utf-8').strip()

def toNumberID(memberID):
    memberID = memberID.strip().upper()
    if memberID[0] == "S":
        memberID = memberID[1:]
    return int(memberID)

class members:
    def __init__(self, memberID, memberName, role):
        self.memberID = memberID.strip().upper()
        self.memberName = memberName.strip()
        self.role = role
        self.canChangeGrade = False
        self.canGrade = False

    def run(self, conn):
        result = ""
        while True:
            choice = ask(conn, result + self.menu() + "Choose option: ")
            print(repr(choice))
            try:
                match choice:
                    case "1":
                        if self.canGrade:
                            sid = toNumberID(ask(conn, "Student ID:"))
                        else:
                            sid = toNumberID(self.memberID)
                        result = db.getStudentScores(sid)
                    case "2":
                        if self.canGrade:
                            result = db.viewAllGrades()
                        else:
                            subject = ask(conn, "Subject (PCAD, OS, MATH, ENGLISH, ALL): ")
                            result = db.getStudentRank(toNumberID(self.memberID), subject)
                    case "3" | "4":
                        if not self.canGrade:
                            result = "Permission denied"
                        else:
                            sid = toNumberID(ask(conn, "Student ID: "))
                            if sid not in db.df.index:
                                result = "No such student"
                            else:
                                subject = ask(conn, "Subject: ")
                                
                                score = ask(conn, "Score: ")
                                result = db.gradeStudent(sid, subject, score)
                    case "0":
                        conn.sendall("Bye.")
                        return 
                    case _:
                        result = "No such option"
            except (ValueError, KeyError):
                result = "Invalid or unknown student ID"
            result  += "\n"



    def menu(self):
        text = f"""\n=={self.memberName} {self.role}==\n
                1. Check Grade\n
                0. Exit\n 
              """
        return text 

class teacher(members):
    def __init__(self, memberID, memberName):
        super().__init__(memberID, memberName, "teacher")
        self.canGrade = True
        self.canChangeGrade = True
    def menu(self):
        text = f"""\n=== Teacher Menu: {self.memberName}(ID: {self.memberID}) ===
                1. View student grade.
                2. View all grades.
                3. Grade a student.
                4. Edit student's grade.
                0. Exit.
              """
        return text

class student(members):
    def __init__(self, memberID, memberName):
        super().__init__(memberID, memberName, "student")

    def menu(self):
        text = f"""\n === Student Menu: {self.memberName}({self.memberID})
                1. View my grade
                2. View my rank in Class
                0. Exit.
        """
        return text 

