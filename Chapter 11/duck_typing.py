class PDF:
    def open(self):
        print("Opening PDF file")

class Browser:
    def open(self):
        print("Opening website")

class MusicPlayer:
    def open(self):
        print("Opening music player")


def start_application(app):
    app.open()
start_application(PDF())
start_application(Browser())
start_application(MusicPlayer())