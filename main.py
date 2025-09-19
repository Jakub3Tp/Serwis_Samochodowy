import sys
from itertools import count

from PyQt6.QtWidgets import QDialog, QApplication

from Samochod import Samochod
from layout import Ui_Dialog
from PyQt6.QtGui import QPixmap


class myForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        car1 = Samochod("Lamborghini", "Veneto", "Lambo.jpg", 12000, 450000)
        car2 = Samochod("Fiat", "Panda", "fiat.jpg", 12000, 450000)
        car3 = Samochod("Skoda", "Kaskada", "skoda.jpg", 12000, 450000)
        self.cars = [car1, car2, car3]
        self.count = 0
        self.ui.photo.setPixmap(QPixmap("./" + car1.get_zdjecie()))
        self.ui.descript.setText(car1.__str__())
        self.ui.left.clicked.connect(self.left)
        self.ui.right.clicked.connect(self.right)
        self.show()

    def left(self):
        if self.count == -3:
            self.count = -1
        else:
            self.count -= 1
        self.ui.photo.setPixmap(QPixmap("./" + self.cars[self.count].get_zdjecie()))
        self.ui.descript.setText(self.cars[self.count].__str__())

    def right(self):
        if self.count == 2:
            self.count = 0
        else:
            self.count += 1
        self.ui.photo.setPixmap(QPixmap("./" + self.cars[self.count].get_zdjecie()))
        self.ui.descript.setText(self.cars[self.count].__str__())
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = myForm()
    sys.exit(app.exec())
