#  Create a class with a class attribute a; create an object from it and set ‘aʼ directly using
# ‘object.a = 0ʼ. Does this change the class attribute?

class Demo:
    a = 4



o = Demo()
print(o.a)
o.a = 0
print(o.a)
print(Demo.a)#the answer is no it is not change class attribute in fact it is create new instance attribute