# Define n1Grade & n2Grade
n1Grade = 00
n2Grade = 00

# Semester Goal
s1Grade = 00

# Exam1 = 5Semester - 2(N1 + N2)
e1Grade = 5 * s1Grade - 2 * (n1Grade + n2Grade)

def midterm_message():
    # Print Results
    print(f"You will need to score {e1Grade} on the Midterm to earn {s1Grade} this semester.")

midterm_message()