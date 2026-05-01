from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from functools import partial
import time
import random

#  Final simple summary
# QVBoxLayout → vertical stack 
# QHBoxLayout → horizontal row 
# QGridLayout → table 
# QFormLayout → label + input 
# QStackedLayout → one view at a time 


import sys

class Hangman(QWidget):
    def __init__(self):
        super().__init__()
        main_layout=QVBoxLayout()
        self.attempts=str(5)
        self.secret=str(random.randint(1000,9999))
        self.qtimer = QTimer()
        self.qtimer.timeout.connect(self.update_timer)
        self.qtimer.start(1000) 
        self.timer_label = QLabel("30")
        self.timer_label.setAlignment(Qt.AlignCenter)
        self.timer_label.setFont(QFont("Arial", 18))

        main_layout.addWidget(self.timer_label)

        self.current = ["_","_","_","_"]

        self.setWindowTitle("Number Guessing Game (PyQt)")
        self.setGeometry(500,500,500,500)
        self.setStyleSheet("""
        QPushButton{
                font-size:16px;
                background-color:#0a8f0a;
                border-radius:12px;
                color:white;
                padding:10px                                     
                           }
        QPushButton:hover{
                background-color:#087808  }
        QWidget{
                background-color:#f7f7f7
                color:white
                           }
""")

        #Top layout
        self.heading=QLabel("Guess the number")
        self.time=30
        self.start_time=time.time()
        self.heading.setAlignment(Qt.AlignCenter)
        self.heading.setFont(QFont("Arial",15))
        # main_layout.addWidget(self.qtimer)
        main_layout.addWidget(self.heading)
        
        #Middle layout
        middle_layout=QHBoxLayout()
        self.chances=QLabel(self.attempts)
        self.label=QLabel(" ".join(self.current))
        self.label.setFont(QFont("Arial",28))
        self.label.setAlignment(Qt.AlignCenter)
        self.chanceslabel=QLabel("Attempts left : ")
        self.chanceslabel.setFont(QFont("Arial",15))
        self.chances.setAlignment(Qt.AlignCenter)
        self.chances.setFont(QFont("Arial",15))
        middle_layout.addWidget(self.chanceslabel)
        middle_layout.addSpacing(2)
        middle_layout.addWidget(self.chances)
        middle_layout.addSpacing(10)
        middle_layout.addWidget(self.label)
        middle_layout.addSpacing(10)
        middle_layout.setAlignment(Qt.AlignCenter)
        main_layout.addLayout(middle_layout)


        #Bottom Layout
        grid=QGridLayout()
        grid.addWidget(self.label,0,0,2,3)
        # main_layout.addWidget(self.label)
        grid.addWidget(self.chances,0,0,2,1)

        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20,20,20,20)
        
        
        number=1
        for i in range(3):
            for j in range(3):
                self.button=QPushButton(str(number))
                self.button.clicked.connect(partial(self.on_button_click))
                grid.addWidget(self.button,i,j)
                number=number+1
        
        last_row=QHBoxLayout()
        button0=QPushButton("0")
        button0.setFixedSize(100,45)
        button0.clicked.connect(partial(self.on_button_click))

        last_row.setAlignment(Qt.AlignCenter)
        last_row.addWidget(button0)
        main_layout.addLayout(grid)
        main_layout.addLayout(last_row)
        self.setLayout(main_layout)


    def on_button_click(self):
        button=self.sender()
        button.setEnabled(False)
        guess_number=button.text()
        if guess_number in self.secret:
             for i in range(len(self.secret)):
               if self.secret[i]==guess_number:
                self.current[i]=guess_number
                self.label.setText(" ".join(self.current))
        else:
                self.attempts=str(int(self.attempts)-1)
                self.chances.setText(self.attempts)
        if "".join(self.current)==self.secret:
            QMessageBox.information(self, "Game Over", "You won! 🎉\n\nGreat job guessing the number!")
            sys.exit(0)
        if int(self.attempts)<=0:
            QMessageBox.information(self,"sorry!!","you lost!")
            sys.exit(0)
    def update_timer(self):
        elapsed = time.time() - self.start_time
        time_left = int(self.time - elapsed)

        if time_left <= 0:
          self.timer_label.setText("0")
          self.qtimer.stop()
          QMessageBox.information(self, "Time Up!", "You lost!")
          self.close()
          return

        self.timer_label.setText(str(time_left))
            
                

    




app = QApplication(sys.argv)
window=Hangman()
window.show()
sys.exit(app.exec_())
    





