# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page6.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
import sqlite3
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QIntValidator
from PyQt5.QtCore import QTimer
baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()
class Ui_Form(object):
    
    def setupUi(self, Form):

        Form.setObjectName("Form")

        Form.resize(1106, 818)

        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;")
        
        self.label_bolum_ismi = QtWidgets.QLabel(Form)

        self.label_bolum_ismi.setGeometry(QtCore.QRect(150, 70, 171, 41))

        self.label_bolum_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.label_bolum_ismi.setObjectName("label_bolum_ismi")

        self.pushButton_alan_ekle = QtWidgets.QPushButton(Form)

        self.pushButton_alan_ekle.setGeometry(QtCore.QRect(20, 440, 411, 51))

        self.pushButton_alan_ekle.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.pushButton_alan_ekle.setObjectName("pushButton_alan_ekle")
        self.pushButton_alan_ekle.clicked.connect(self.ogrenci_bolum_ekle)
        self.label_2_numara = QtWidgets.QLabel(Form)

        self.label_2_numara.setGeometry(QtCore.QRect(150, 160, 171, 41))

        self.label_2_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.label_2_numara.setObjectName("label_2_numara")

        self.label_3_sinif = QtWidgets.QLabel(Form)

        self.label_3_sinif.setGeometry(QtCore.QRect(150, 250, 171, 41))

        self.label_3_sinif.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        
        self.label_3_sinif.setObjectName("label_3_sinif")

        self.comboBox_alan_ismi = QtWidgets.QComboBox(Form)

        self.comboBox_alan_ismi.setGeometry(QtCore.QRect(360, 70, 141, 41))

        self.comboBox_alan_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.comboBox_alan_ismi.addItems(["EA","SAY","DİL","SÖZ"])
        self.comboBox_alan_ismi.setObjectName("comboBox_alan_ismi")

        self.comboBox_2_sinif = QtWidgets.QComboBox(Form)

        self.comboBox_2_sinif.setGeometry(QtCore.QRect(360, 250, 141, 41))

        self.comboBox_2_sinif.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.comboBox_2_sinif.setObjectName("comboBox_2_sinif")
        self.comboBox_2_sinif.addItems([
            "101", "102", "103", "104", "105", "106", "107", "108", "109", "110", "111", "112"
        ])
        self.lineEdit_numara = QtWidgets.QLineEdit(Form)

        self.lineEdit_numara.setGeometry(QtCore.QRect(360, 160, 141, 41))

        self.lineEdit_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_numara.setMaxLength(9)
        self.lineEdit_numara.setObjectName("lineEdit_numara")
        self.lineEdit_numara.setValidator(QIntValidator())
        self.checkBox_ogrenci_alan_basarili_eklendi = QtWidgets.QCheckBox(Form)

        self.checkBox_ogrenci_alan_basarili_eklendi.setGeometry(QtCore.QRect(10, 680, 591, 81))

        self.checkBox_ogrenci_alan_basarili_eklendi.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;\n"
"")
        self.checkBox_ogrenci_alan_basarili_eklendi.setObjectName("checkBox_ogrenci_alan_basarili_eklendi")

        self.label_OGRENCI_BOLUM_EKLEME_BOLUMU = QtWidgets.QLabel(Form)

        self.label_OGRENCI_BOLUM_EKLEME_BOLUMU.setGeometry(QtCore.QRect(140, 0, 581, 51))

        self.label_OGRENCI_BOLUM_EKLEME_BOLUMU.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        
        self.label_OGRENCI_BOLUM_EKLEME_BOLUMU.setObjectName("label_OGRENCI_BOLUM_EKLEME_BOLUMU")

        self.pushButton_OGRENCI_BOLUM_EKLEME_BOLUMU = QtWidgets.QPushButton(Form)

        self.pushButton_OGRENCI_BOLUM_EKLEME_BOLUMU.setGeometry(QtCore.QRect(-10, 0, 151, 221))

        self.pushButton_OGRENCI_BOLUM_EKLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/iconfinder-university-3992932_112615.ico);")

        self.pushButton_OGRENCI_BOLUM_EKLEME_BOLUMU.setText("")

        self.pushButton_OGRENCI_BOLUM_EKLEME_BOLUMU.setObjectName("pushButton_OGRENCI_BOLUM_EKLEME_BOLUMU")

        self.pushButton_2_OGRENCI_BOLUM_EKLEME_BOLUMU = QtWidgets.QPushButton(Form)

        self.pushButton_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setGeometry(QtCore.QRect(720, 0, 71, 51))

        self.pushButton_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/plus_40632.ico);")

        self.pushButton_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setText("")

        self.pushButton_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setObjectName("pushButton_2_OGRENCI_BOLUM_EKLEME_BOLUMU")

        self.line_OGRENCI_BOLUM_EKLEME_BOLUMU = QtWidgets.QFrame(Form)

        self.line_OGRENCI_BOLUM_EKLEME_BOLUMU.setGeometry(QtCore.QRect(140, 129, 861, 21))

        self.line_OGRENCI_BOLUM_EKLEME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)

        self.line_OGRENCI_BOLUM_EKLEME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)

        self.line_OGRENCI_BOLUM_EKLEME_BOLUMU.setObjectName("line_OGRENCI_BOLUM_EKLEME_BOLUMU")

        self.line_2_OGRENCI_BOLUM_EKLEME_BOLUMU = QtWidgets.QFrame(Form)

        self.line_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setGeometry(QtCore.QRect(147, 210, 851, 20))

        self.line_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)

        self.line_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)

        self.line_2_OGRENCI_BOLUM_EKLEME_BOLUMU.setObjectName("line_2_OGRENCI_BOLUM_EKLEME_BOLUMU")

        self.line_3_OGRENCI_BOLUM_EKLEME_BOLUMU = QtWidgets.QFrame(Form)

        self.line_3_OGRENCI_BOLUM_EKLEME_BOLUMU.setGeometry(QtCore.QRect(0, 400, 1001, 20))

        self.line_3_OGRENCI_BOLUM_EKLEME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)

        self.line_3_OGRENCI_BOLUM_EKLEME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)

        self.line_3_OGRENCI_BOLUM_EKLEME_BOLUMU.setObjectName("line_3_OGRENCI_BOLUM_EKLEME_BOLUMU")

        self.label_eklenen_bolum = QtWidgets.QLabel(Form)

        self.label_eklenen_bolum.setGeometry(QtCore.QRect(150, 320, 171, 41))

        self.label_eklenen_bolum.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_eklenen_bolum.setObjectName("label_eklenen_bolum")

        self.label_eklenen_alan = QtWidgets.QLabel(Form)

        self.label_eklenen_alan.setGeometry(QtCore.QRect(360, 320, 291, 41))

        self.label_eklenen_alan.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: red;\n"
" color: #000000; ")
        
        self.label_eklenen_alan.setText("")

        self.label_eklenen_alan.setObjectName("label_eklenen_alan")

        self.retranslateUi(Form)

        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):

        _translate = QtCore.QCoreApplication.translate

        Form.setWindowTitle(_translate("Form", "Form"))

        self.label_bolum_ismi.setText(_translate("Form", "alan_ismi"))

        self.pushButton_alan_ekle.setText(_translate("Form", "alan_ekle"))

        self.label_2_numara.setText(_translate("Form", "numara"))

        self.label_3_sinif.setText(_translate("Form", "sinif"))

        self.checkBox_ogrenci_alan_basarili_eklendi.setText(_translate("Form", "ogrenci_alan_basarili_eklendi"))

        self.label_OGRENCI_BOLUM_EKLEME_BOLUMU.setText(_translate("Form", "OGRENCI ALAN EKLEME BOLUMU"))

        self.label_eklenen_bolum.setText(_translate("Form", "EKLENEN ALAN"))


    def start_timer(self):
       
        QTimer.singleShot(5000, self.timeout)
        


    def timeout(self):
        self.checkBox_ogrenci_alan_basarili_eklendi.setChecked(False)        
    def ogrenci_bolum_ekle(self):
        
        alan_ismi=self.comboBox_alan_ismi.currentText()
        numara=self.lineEdit_numara.text()
        sinif=self.comboBox_2_sinif.currentText()
        tablo.execute("SELECT * FROM ogrenciler WHERE numara=? AND sinif=?",(numara,sinif))
        ogrenci=tablo.fetchall()
        if ogrenci==[]:
            self.label_eklenen_alan.setText("Alan ekleme başarısız böyle bir öğrenci yok")
        else:
            tablo.execute("INSERT INTO bolumler (numara,bolum_ismi,sinif) VALUES (?,?,?)",(numara,alan_ismi,sinif))
            baglanti.commit()
            self.label_eklenen_alan.setText(alan_ismi)
        self.checkBox_ogrenci_alan_basarili_eklendi.setChecked(True)  
        self.start_timer()












if __name__ == "__main__":
    
    import sys

    app = QtWidgets.QApplication(sys.argv)

    Form = QtWidgets.QWidget()

    ui = Ui_Form()

    ui.setupUi(Form)

    Form.show()

    sys.exit(app.exec_())






