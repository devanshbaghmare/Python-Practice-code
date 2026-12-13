# Write a program to fill in a letter template given below with name and date.
letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''
replaced =letter.replace("<|Name|>","Devansh")
replaced = replaced.replace("<|Date|>","10|10|2026")
print(replaced )

