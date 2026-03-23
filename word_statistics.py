import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QFileDialog
from tr import tr

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")

        button = QPushButton("Press Me!")
        button.setCheckable(True)
        button.clicked.connect(self.the_button_was_clicked)

        # Set the central widget of the Window.
        self.setCentralWidget(button)

    def the_button_was_clicked(self):
        fileName = QFileDialog.getOpenFileName(self,
                                               "Open Text File", 'D:\/')

        with open(fileName[0]) as f:
            lines = f.readlines()
            unique = 0
            for line in lines:
                words = line.split(' ')
                words_counted = []
                for word in words:
                    if not word in words_counted:
                        unique += 1

            print("Unique words: ", unique)



app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()