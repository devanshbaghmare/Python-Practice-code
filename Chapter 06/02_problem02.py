'''write a program to find out whether astudent has passed or failed if it requires a total
of 40% and at least 33% in each subject to passed or failed if it requires a take marks as an input from the user
'''
name = input("enter your name :")
sub1marks= int(input("enter your marks :"))
sub2marks= int(input("enter your marks :"))
sub3marks= int(input("enter your marks :"))

percentage = (sub1marks+sub2marks+sub3marks)/3
if(sub1marks>=33 and sub2marks>=33 and sub3marks>=33 and percentage>=40):
    print(f"{name} ! you are pass in each subject with {percentage : .2f}%")
else:
    print(f"{name} ! you are pass in each subject with {percentage : .2f}%")