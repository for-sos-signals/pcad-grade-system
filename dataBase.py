import pandas as pd 

df = pd.read_csv("studentResults.csv", index_col="ID")
subjects = ["PCAD", "OS", "MATH", "ENGLISH"]

def getStudentAvrg(ID : int):
    scores = round(float(df.loc[ID, subjects].mean()), 2)
    return scores

def viewAllGrades():
    return df.to_string()

def getStudentScores(ID : int):
    return df.loc[ID, :].to_string()

def getStudentRank(ID : int, subject):

    subject = subject.strip().upper()
    if subject in subjects:
        cols = [subject]
    elif subject == "ALL":
        cols = subjects
    else:
        return "No such subject found. Retry."

    averages = df[cols].mean(axis=1)
    ranks = averages.rank(ascending=False, method="min").astype(int)
    rank = int(ranks.loc[ID])
    avrgScore = round(float(averages.loc[ID]), 2)
    totalStudents = len(df)

    return f"Your rank among the class is {rank} with average score of {avrgScore} among {totalStudents}"


def gradeStudent(ID : int, subject, score):
    if ID not in df.index:
        return "No such student"
    subject = subject.strip().upper()
    if subject not in subjects:
        return "No such subject was found."

    try:
        score = int(score)
    except ValueError:
        return "Score must be a number."
    if not 0 <= score <= 100:
        return "Score must be in range 0-100."

    df.loc[ID, subject] = score
    df.to_csv("studentResults.csv")
    return df.loc[ID, :].to_string()
