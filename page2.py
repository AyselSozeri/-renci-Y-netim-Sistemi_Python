# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page2.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
from PyQt5.QtCore import QTimer
import sqlite3
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QIntValidator
baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()
class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1105, 820)
        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;")

        
        self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU = QtWidgets.QCheckBox(Form)

        self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(10, 690, 601, 91))

        self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;")
        
        self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setObjectName("checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU")

        self.pushButton_dersleri_goruntule = QtWidgets.QPushButton(Form)

        self.pushButton_dersleri_goruntule.setGeometry(QtCore.QRect(20, 300, 441, 51))

        self.pushButton_dersleri_goruntule.clicked.connect(self.ogrenci_dersleri_goster)

        self.pushButton_dersleri_goruntule.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.pushButton_dersleri_goruntule.setObjectName("pushButton_dersleri_goruntule")


        self.label_numara = QtWidgets.QLabel(Form)

        self.label_numara.setGeometry(QtCore.QRect(20, 120, 141, 61))

        self.label_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.label_numara.setObjectName("label_numara")

        self.lineEdit_numara = QtWidgets.QLineEdit(Form)

        self.lineEdit_numara.setGeometry(QtCore.QRect(240, 120, 171, 61))

        self.lineEdit_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.lineEdit_numara.setMaxLength(9)

        self.lineEdit_numara.setObjectName("lineEdit_numara")
        self.lineEdit_numara.setValidator(QIntValidator())
        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU = QtWidgets.QLabel(Form)

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(10, 30, 631, 51))

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        
        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setObjectName("label_OGRENCI_DERSLERI_GOSTERME_BOLUMU")

        self.pushButton_OGRENCI_DERSLERI_GOSTERME_BOLUMU = QtWidgets.QPushButton(Form)

        self.pushButton_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(580, 10, 93, 101))

        self.pushButton_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setStyleSheet("image: url(:/newPrefix/music_lesson_blackboard_16778.ico);")

        self.pushButton_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setText("")

        self.pushButton_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setObjectName("pushButton_OGRENCI_DERSLERI_GOSTERME_BOLUMU")

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU_UYARI = QtWidgets.QLabel(Form)

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU_UYARI.setGeometry(QtCore.QRect(240, 190, 151, 16))

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU_UYARI.setStyleSheet("background-color: rgb(255, 0, 0);")

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU_UYARI.setObjectName("label_OGRENCI_DERSLERI_GOSTERME_BOLUMU_UYARI")

        self.label_DERSLERI = QtWidgets.QLabel(Form)

        self.label_DERSLERI.setGeometry(QtCore.QRect(190, 230, 231, 41))

        self.label_DERSLERI.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: red;\n"
" color: #000000; ")
        
        self.label_DERSLERI.setText("")

        self.label_DERSLERI.setObjectName("label_DERSLERI")

        self.label_2 = QtWidgets.QLabel(Form)

        self.label_2.setGeometry(QtCore.QRect(20, 230, 141, 41))

        self.label_2.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.label_2.setObjectName("label_2")

        self.label_ders_ismi = QtWidgets.QLabel(Form)

        self.label_ders_ismi.setGeometry(QtCore.QRect(440, 240, 71, 16))

        self.label_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.label_ders_ismi.setObjectName("label_ders_ismi")

        self.retranslateUi(Form)

        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):

        _translate = QtCore.QCoreApplication.translate

        Form.setWindowTitle(_translate("Form", "Form"))

        self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setText(_translate("Form", "ogrenci_dersleri_basariyla_gosterildi"))

        self.pushButton_dersleri_goruntule.setText(_translate("Form", "dersleri_goruntule"))

        self.label_numara.setText(_translate("Form", "numara"))

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setText(_translate("Form", "OGRENCI DERSLERI GOSTERME BOLUMU"))

        self.label_OGRENCI_DERSLERI_GOSTERME_BOLUMU_UYARI.setText(_translate("Form", " \"Please enter 9 digits\""))

        self.label_2.setText(_translate("Form", "DERSLERİ"))

        self.label_ders_ismi.setText(_translate("Form", "ders_ismi"))





    def ogrenci_dersleri_goster(self):
        # QLineEdit'lerden verileri alma
        numara = self.lineEdit_numara.text()
        tablo.execute("SELECT ders_ismi FROM dersler WHERE numara=? ",(numara,))
        dersler=tablo.fetchall()
        
        ders_metni=""
        if dersler==[]:
            self.label_DERSLERI.setText("Öğrencinin Kayıtlı Olduğu Ders Yok")
            self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setChecked(True)
            self.start_timer()
        else:

                for ders in dersler:
                        ders_metni += ders[0] + ","
                
                self.label_DERSLERI.setText(ders_metni[:-1])
                self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setChecked(True)
                self.start_timer()
        
        
    def start_timer(self):
        # QTimer ile 3 saniye bekleme
        QTimer.singleShot(5000, self.timeout)
        


    def timeout(self):
        self.checkBox_OGRENCI_DERSLERI_GOSTERME_BOLUMU.setChecked(False)





if __name__ == "__main__":
    
    import sys

    app = QtWidgets.QApplication(sys.argv)

    Form = QtWidgets.QWidget()

    ui = Ui_Form()

    ui.setupUi(Form)

    Form.show()
    
    sys.exit(app.exec_())

