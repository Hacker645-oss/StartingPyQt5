#підключення бібліотек
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QMessageBox, QRadioButton
#створення додатка і головного вікна
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle("Конкурс від Crazy People")
question = QLabel("В якому році канал отримав «золоту кнопку» від YouTube?")

btn_answer1 = QRadioButton('2005')
btn_answer2 = QRadioButton('2010')
btn_answer3 = QRadioButton('2015')
btn_answer4 = QRadioButton('2020')

layout_main = QVBoxLayout()
layout_main.addWidget(question, alignment = Qt.AlignCenter)
layout_h1.addWidget(btn_answer1, alignment = Qt.AlignCenter)
layout_h2.addWidget(btn_answer2, alignment = Qt.AlignCenter)
layout_h3.addWidget(btn_answer3, alignment = Qt.AlignCenter)
layout_h4.addWidget(btn_answer4, alignment = Qt.AlignCenter)

main_win.setLayout(layout_main)
main_win.show()

app.exec_()

#створення віджетів головного вікна
 
#розташування віджетів по лейаутам

#обробка натискань на перемикачі
 
#відображення вікна додатка 