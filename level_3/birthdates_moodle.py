# Given two arrays:

# names → list of student names

# birthdates → list of dates in "dd/mm" format

# Write a program that prints the names of students who were born between july to dec (both months inclusive).

# Hint: Use split() to extract day and month.

# names = ["Anu", "Bala", "Cathy", "David", "Esha", "Ram"]
# birthdates = ["12/08", "05/02", "23/11", "10/06", "15/09", "20/03"]

def born(names,birthdates):
    result = []
    for i in range(len(birthdates)):
        date,month = birthdates[i].split("/")
        if int(month)>=7 and int(month)<=12:
            result.append(names[i])
    return(result)        

names = ["Anu", "Bala", "Cathy", "David", "Esha", "Ram"]
birthdates = ["12/08", "05/02", "23/11", "10/06", "15/09", "20/03"]
print(born(names,birthdates))            