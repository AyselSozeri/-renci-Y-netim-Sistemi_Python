# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page9.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
import sqlite3
from PyQt5.QtCore import QTimer
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QIntValidator
baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()
class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1046, 788)
        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;")

        self.lineEdit_numara = QtWidgets.QLineEdit(Form)
        self.lineEdit_numara.setGeometry(QtCore.QRect(180, 100, 131, 41))
        self.lineEdit_numara.setObjectName("lineEdit_numara")
        self.lineEdit_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_numara.setPlaceholderText("Numaranızı giriniz...")
        self.lineEdit_numara.setMaxLength(9)
        self.lineEdit_numara.setValidator(QIntValidator())
        self.lineEdit_2_ders_ismi = QtWidgets.QLineEdit(Form)
        self.lineEdit_2_ders_ismi.setGeometry(QtCore.QRect(20, 180, 101, 41))
        self.lineEdit_2_ders_ismi.setPlaceholderText("Ders ismi giriniz...")

        
        




        self.label = QtWidgets.QLabel(Form)
        self.label.setGeometry(QtCore.QRect(30, 10, 751, 51))
        self.label.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        self.label.setObjectName("label")
        self.label_2_numara = QtWidgets.QLabel(Form)
        self.label_2_numara.setGeometry(QtCore.QRect(20, 100, 101, 41))
        self.label_2_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_2_numara.setObjectName("label_2_numara")
        self.label_3_ders_ismi = QtWidgets.QLabel(Form)
        self.label_3_ders_ismi.setGeometry(QtCore.QRect(20, 180, 101, 41))
        self.label_3_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_3_ders_ismi.setObjectName("label_3_ders_ismi")
        self.label_4_grade = QtWidgets.QLabel(Form)
        self.label_4_grade.setGeometry(QtCore.QRect(20, 270, 101, 41))
        self.label_4_grade.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000;")
        self.label_4_grade.setObjectName("label_4_grade")
        self.line_1 = QtWidgets.QFrame(Form)
        self.line_1.setGeometry(QtCore.QRect(10, 150, 741, 16))
        self.line_1.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_1.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_1.setObjectName("line_1")
        self.line_2 = QtWidgets.QFrame(Form)
        self.line_2.setGeometry(QtCore.QRect(10, 240, 741, 16))
        self.line_2.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_2.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_2.setObjectName("line_2")
        self.line_3 = QtWidgets.QFrame(Form)
        self.line_3.setGeometry(QtCore.QRect(10, 320, 741, 16))
        self.line_3.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_3.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_3.setObjectName("line_3")

        self.lineEdit_2_ders_ismi = QtWidgets.QLineEdit(Form)
        self.lineEdit_2_ders_ismi.setGeometry(QtCore.QRect(180, 180, 131, 41))
        self.lineEdit_2_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_2_ders_ismi.setObjectName("lineEdit_2_ders_ismi")
        self.lineEdit_3_grade = QtWidgets.QLineEdit(Form)
        self.lineEdit_3_grade.setGeometry(QtCore.QRect(180, 270, 131, 41))
        self.lineEdit_3_grade.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_3_grade.setMaxLength(3)
        self.lineEdit_3_grade.setObjectName("lineEdit_3_grade")
        self.lineEdit_3_grade.setValidator(QIntValidator())
        self.pushButton_not_ekle = QtWidgets.QPushButton(Form)
        self.pushButton_not_ekle.setGeometry(QtCore.QRect(60, 350, 481, 51))
        self.pushButton_not_ekle.clicked.connect(self.ogrenciye_not_ekle)
        self.pushButton_not_ekle.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_not_ekle.setObjectName("pushButton_not_ekle")
        self.checkBox_ogrenci_not_basariyla_eklendi = QtWidgets.QCheckBox(Form)
        self.checkBox_ogrenci_not_basariyla_eklendi.setGeometry(QtCore.QRect(20, 610, 561, 101))
        self.checkBox_ogrenci_not_basariyla_eklendi.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;")
        self.checkBox_ogrenci_not_basariyla_eklendi.setObjectName("checkBox_ogrenci_not_basariyla_eklendi")
        self.label_5_eklenen_grade = QtWidgets.QLabel(Form)
        self.label_5_eklenen_grade.setGeometry(QtCore.QRect(30, 460, 141, 51))
        self.label_5_eklenen_grade.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000;")
        self.label_5_eklenen_grade.setObjectName("label_5_eklenen_grade")
        self.label_6_eklenen_grade = QtWidgets.QLabel(Form)
        self.label_6_eklenen_grade.setGeometry(QtCore.QRect(220, 460, 181, 51))
        self.label_6_eklenen_grade.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: red;\n"
" color: #000000; ")
        self.label_6_eklenen_grade.setText("")
        self.label_6_eklenen_grade.setObjectName("label_6_eklenen_grade")
        self.label_7_uyari = QtWidgets.QLabel(Form)
        self.label_7_uyari.setGeometry(QtCore.QRect(360, 290, 141, 16))
        self.label_7_uyari.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: red;\n"
" color: #000000; ")
        self.label_7_uyari.setObjectName("label_7_uyari")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.label.setText(_translate("Form", "OGRENCI NOT EKLEME"))
        self.label_2_numara.setText(_translate("Form", "numara"))
        self.label_3_ders_ismi.setText(_translate("Form", "ders_ismi"))
        self.label_4_grade.setText(_translate("Form", "grade"))
        self.pushButton_not_ekle.setText(_translate("Form", "not_ekle"))
        self.checkBox_ogrenci_not_basariyla_eklendi.setText(_translate("Form", "ogrenci_not_basariyla_eklendi"))
        self.label_5_eklenen_grade.setText(_translate("Form", "eklenen grade"))
        self.label_7_uyari.setText(_translate("Form", "derse ait grade"))

#     def ogrenciye_not_ekle(self):
#         # QLineEdit'lerden verileri alma
#         numara = self.lineEdit_numara.text()
#         ders_ismi = self.lineEdit_2_ders_ismi.text()
#         grade= self.lineEdit_3_grade.text()
    def start_timer(self):
        # QTimer ile 3 saniye bekleme
        QTimer.singleShot(5000, self.timeout)
        


    def timeout(self):
        self.checkBox_ogrenci_not_basariyla_eklendi.setChecked(False)

    def ogrenciye_not_ekle(self):

        numara = self.lineEdit_numara.text()
        ders_ismi = self.lineEdit_2_ders_ismi.text()
        grade= self.lineEdit_3_grade.text()
        tablo.execute("SELECT ders_ismi FROM dersler WHERE numara=?  ",(numara,))
        dersler=tablo.fetchall()
        if (ders_ismi,) in dersler:
            

            try:
        # 'notlar' tablosuna notu ekleme
                tablo.execute('''
            INSERT INTO notlar (numara, ders_ismi, grade)
            VALUES (?, ?, ?)
        ''', (numara, ders_ismi, grade))

        # Değişiklikleri kaydet
                baglanti.commit()
                print("Not başarıyla eklendi.")

            except sqlite3.Error as e:


                print(f"Bir hata oluştu:{e}   ")  
        self.checkBox_ogrenci_not_basariyla_eklendi.setChecked(True)
        self.start_timer()
        self.label_6_eklenen_grade.setText(grade)

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())

