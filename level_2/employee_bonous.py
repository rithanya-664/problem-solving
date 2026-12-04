'''
A company calculates an employee's bonus based on their performance rating and years of service.

If the rating is 5 and service is at least 5 years → 20% bonus
If the rating is 4 and service is at least 3 years → 15% bonus
If the rating is 3 → 10% bonus
Otherwise → 5% bonus
'''

rating= int(input())
years = int(input())
if rating==5 and years<=5:
    print("20%_bonous")
elif rating==4 and years<=3:
    print("15%_bonous")
elif rating==3:
    print("10%_bonous")
else:
    print("5%_bonous")            
    