'''
You are given a  2 digit positive number ‘n’. You have to tell whether a number is great or not. A great number is a number whose sum of digits let (m) and product of digits let(j) when summed together gives the number back. If the number is not great print the number n

m+j=n

Input Description:

You are given a number n;

Output Description:

Print Great if a number is great else print the number n

Sample Input :

59

Sample Output :

Great
'''

n=int(input())
s=0
s1=1
m=n
while(m>0):
  r=m%10
  s=s+r
  s1=s1*r
  m=m//10
if(s+s1==n):
  print("Great")
else:
  print(n)