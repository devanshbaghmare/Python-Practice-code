class Father():
    def work(self):
        print("father is working")

class Mother():
    def cook(self):
        print("mother is cooking")

class child(Father,Mother):
    pass

d = child()
d.work()
d.cook()