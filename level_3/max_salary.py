# emp_name = ["a","b","c","d"]
# salary = [25000,40000,30000,45000]
# a = salary[0]
# c=0
# for i in range(len(salary)):
#     if salary[i]>0:
#         a= salary[i]
#         c=i
# print(emp_name[c])    


def max_sal(salary,emp_names):
    a= salary[0]
    c=0
    for i in range(len(salary)):
        if salary[i]>a:
            a = salary[i]
            c=i
    return(emp_names[c])
z = ["a","b","c","d"]
y = [25000,40000,30000,45000]
print(max_sal(y,z))
  