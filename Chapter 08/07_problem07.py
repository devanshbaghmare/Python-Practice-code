#write a python function to remove a given worls from a list and strip it at the same time 
def strip_and_remove(list):

   list.remove(" arya ")
   clean = [word.strip() for word in list]
   return clean


list = [" devansh "," arya ", " Raj "]
print(strip_and_remove(list))
