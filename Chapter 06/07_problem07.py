#wwrite a program to find out whether a given post is taking about "Dev" or not.
post = input("enter message :")
if "Dev".lower() in post.lower():
    print("the post is talking about Dev")
else:
    print("the post is not talking about Dev")