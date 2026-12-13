#2. Write a program to accept marks of 6 students and display them in a sorted manner.
marks = []
for i in range(6):
    mark = int(input("enter your mark :"))
    marks.append(mark)
print(marks)
marks.sort()
print(marks)