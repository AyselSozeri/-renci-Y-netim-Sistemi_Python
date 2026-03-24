# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page5.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
from PyQt5.QtCore import QTimer
import sqlite3
from PyQt5.QtGui import QIntValidator
from PyQt5 import QtCore, QtGui, QtWidgets
baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1102, 783)
        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;")
        self.label_2_numara = QtWidgets.QLabel(Form)
        self.label_2_numara.setGeometry(QtCore.QRect(150, 60, 181, 41))
        self.label_2_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_2_numara.setObjectName("label_2_numara")
        self.lineEdit_numara = QtWidgets.QLineEdit(Form)
        self.lineEdit_numara.setGeometry(QtCore.QRect(390, 60, 251, 41))
        self.lineEdit_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_numara.setMaxLength(9)
        self.lineEdit_numara.setObjectName("lineEdit_numara")
        self.lineEdit_numara.setValidator(QIntValidator())
        self.pushButton_not_goster = QtWidgets.QPushButton(Form)
        self.pushButton_not_goster.setGeometry(QtCore.QRect(160, 350, 421, 61))
        self.pushButton_not_goster.clicked.connect(self.ogrenci_notlarini_goster)
        self.pushButton_not_goster.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_not_goster.setObjectName("pushButton_not_goster")
        self.checkBox_ogrenci_not_basariyla_gosterildi = QtWidgets.QCheckBox(Form)
        self.checkBox_ogrenci_not_basariyla_gosterildi.setGeometry(QtCore.QRect(10, 590, 671, 71))
        self.checkBox_ogrenci_not_basariyla_gosterildi.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;")
        self.checkBox_ogrenci_not_basariyla_gosterildi.setObjectName("checkBox_ogrenci_not_basariyla_gosterildi")
        self.label_OGRENCI_NOT_GOSTERME_BOLUMU = QtWidgets.QLabel(Form)
        self.label_OGRENCI_NOT_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(140, 0, 601, 51))
        self.label_OGRENCI_NOT_GOSTERME_BOLUMU.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        self.label_OGRENCI_NOT_GOSTERME_BOLUMU.setObjectName("label_OGRENCI_NOT_GOSTERME_BOLUMU")
        self.pushButton_OGRENCI_NOT_GOSTERME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_OGRENCI_NOT_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(0, 0, 141, 161))
        self.pushButton_OGRENCI_NOT_GOSTERME_BOLUMU.setStyleSheet("image: url(:/newPrefix/failed_exam_icon_175696.ico);")
        self.pushButton_OGRENCI_NOT_GOSTERME_BOLUMU.setText("")
        self.pushButton_OGRENCI_NOT_GOSTERME_BOLUMU.setObjectName("pushButton_OGRENCI_NOT_GOSTERME_BOLUMU")
        self.pushButton_2_OGRENCI_NOT_GOSTERME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_2_OGRENCI_NOT_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(0, 160, 141, 151))
        self.pushButton_2_OGRENCI_NOT_GOSTERME_BOLUMU.setStyleSheet("image: url(:/newPrefix/passed_exam_icon_175718.ico);")
        self.pushButton_2_OGRENCI_NOT_GOSTERME_BOLUMU.setText("")
        self.pushButton_2_OGRENCI_NOT_GOSTERME_BOLUMU.setObjectName("pushButton_2_OGRENCI_NOT_GOSTERME_BOLUMU")
        self.pushButton_3_OGRENCI_NOT_GOSTERME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_3_OGRENCI_NOT_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(0, 310, 141, 161))
        self.pushButton_3_OGRENCI_NOT_GOSTERME_BOLUMU.setStyleSheet("image: url(:/newPrefix/iconfinder-document03-1622833_121957.ico);")
        self.pushButton_3_OGRENCI_NOT_GOSTERME_BOLUMU.setText("")
        self.pushButton_3_OGRENCI_NOT_GOSTERME_BOLUMU.setObjectName("pushButton_3_OGRENCI_NOT_GOSTERME_BOLUMU")
        self.line_OGRENCI_NOT_GOSTERME_BOLUMU = QtWidgets.QFrame(Form)
        self.line_OGRENCI_NOT_GOSTERME_BOLUMU.setGeometry(QtCore.QRect(140, 250, 901, 20))
        self.line_OGRENCI_NOT_GOSTERME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_OGRENCI_NOT_GOSTERME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_OGRENCI_NOT_GOSTERME_BOLUMU.setObjectName("line_OGRENCI_NOT_GOSTERME_BOLUMU")
        self.label_NOTU = QtWidgets.QLabel(Form)
        self.label_NOTU.setGeometry(QtCore.QRect(150, 300, 211, 31))
        self.label_NOTU.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_NOTU.setObjectName("label_NOTU")
        self.label_2_NOTU = QtWidgets.QLabel(Form)
        self.label_2_NOTU.setGeometry(QtCore.QRect(390, 300, 241, 31))
        self.label_2_NOTU.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: red;\n"
" color: #000000; ")
        self.label_2_NOTU.setText("")
        self.label_2_NOTU.setObjectName("label_2_NOTU")
        self.line = QtWidgets.QFrame(Form)
        self.line.setGeometry(QtCore.QRect(140, 150, 941, 16))
        self.line.setFrameShape(QtWidgets.QFrame.HLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setObjectName("line")
        self.label_ders_ismi = QtWidgets.QLabel(Form)
        self.label_ders_ismi.setGeometry(QtCore.QRect(150, 180, 171, 41))
        self.label_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_ders_ismi.setObjectName("label_ders_ismi")
        self.lineEdit_ders_ismi = QtWidgets.QLineEdit(Form)
        self.lineEdit_ders_ismi.setGeometry(QtCore.QRect(390, 180, 251, 41))
        self.lineEdit_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_ders_ismi.setObjectName("lineEdit_ders_ismi")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.label_2_numara.setText(_translate("Form", "numara"))
        self.pushButton_not_goster.setText(_translate("Form", "not_goster"))
        self.checkBox_ogrenci_not_basariyla_gosterildi.setText(_translate("Form", "ogrenci_not_basariyla_gosterildi"))
        self.label_OGRENCI_NOT_GOSTERME_BOLUMU.setText(_translate("Form", "OGRENCI NOT GOSTERME BOLUMU"))
        self.label_NOTU.setText(_translate("Form", "NOTU"))
        self.label_ders_ismi.setText(_translate("Form", "ders_ismi"))

    def start_timer(self):
        # QTimer ile 5 saniye bekleme
        QTimer.singleShot(5000, self.timeout)

    def timeout(self):
        self.checkBox_ogrenci_not_basariyla_gosterildi.setChecked(False)



    def ogrenci_notlarini_goster(self):
        # QLineEdit'lerden verileri alma
        numara = self.lineEdit_numara.text()
        ders_ismi=self.lineEdit_ders_ismi.text()

        tablo.execute('''
                SELECT grade
                FROM notlar
                
                WHERE numara = ? AND ders_ismi=?
            ''', (numara,ders_ismi))
        
        notlar = tablo.fetchall()
        print(notlar)
        not_metni=""
        for i in notlar:
            print(i)
            not_metni=not_metni+str(i[0])+","
        self.label_2_NOTU.setText(not_metni[:-1])
        
        


        self.checkBox_ogrenci_not_basariyla_gosterildi.setChecked(True)
        self.start_timer()





if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())

