import json
import sys

from PyQt6.QtWidgets import QDialog, QApplication

from Samochod import Samochod
from layout import Ui_Dialog
from PyQt6.QtGui import QPixmap


class myForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.count = 0
        self.cars = []
        self.reading()
        self.save_to_json("cars.json")
        self.ui.photo.setPixmap(QPixmap("./" + self.cars[self.count].get_zdjecie()))
        self.ui.descript.setText(str(self.cars[self.count]))
        self.ui.left.clicked.connect(self.left)
        self.ui.right.clicked.connect(self.right)
        self.show()

    def reading(self):
        with open("car.txt", "r") as file:
            lines = [line.strip() for line in file.readlines()]

            for line in range(0, len(lines), 5):
                marka = lines[line]
                model = lines[line + 1]
                zdjecie = lines[line + 2]
                przebieg = int(lines[line + 3])
                cena = int(lines[line + 4])
                car = Samochod(marka, model, zdjecie, przebieg, cena)
                self.cars.append(car)

    def save_to_json(self, path):
        with open(path, "w") as file:
            data = json.dumps([ Samochod.__dict__ for car in self.cars ], indent=4)
            file.write(data)

    def left(self):
        if self.count == -1:
            self.count = 2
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
