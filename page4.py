# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page4.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
import sqlite3
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QIntValidator
baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()
class Ui_Form(object):
    
    def setupUi(self, Form):

        Form.setObjectName("Form")
        Form.resize(1105, 821)
        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;")
        self.label_numara = QtWidgets.QLabel(Form)
        self.label_numara.setGeometry(QtCore.QRect(130, 80, 191, 51))
        self.label_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_numara.setObjectName("label_numara")
        self.label_2_ders_ismi = QtWidgets.QLabel(Form)
        self.label_2_ders_ismi.setGeometry(QtCore.QRect(130, 170, 191, 51))
        self.label_2_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_2_ders_ismi.setObjectName("label_2_ders_ismi")

        self.pushButton_grade_ortalama = QtWidgets.QPushButton(Form)
        self.pushButton_grade_ortalama.setGeometry(QtCore.QRect(10, 380, 721, 61))
        self.pushButton_grade_ortalama.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_grade_ortalama.setObjectName("pushButton_grade_ortalama")
        self.pushButton_grade_ortalama.clicked.connect(self.ogrenci_ortalama_goster)
        self.checkBox_ogrenci_grade_basariyla_gosterildi = QtWidgets.QCheckBox(Form)
        self.checkBox_ogrenci_grade_basariyla_gosterildi.setGeometry(QtCore.QRect(10, 710, 741, 81))
        self.checkBox_ogrenci_grade_basariyla_gosterildi.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;")
        self.checkBox_ogrenci_grade_basariyla_gosterildi.setObjectName("checkBox_ogrenci_grade_basariyla_gosterildi")
        self.lineEdit_numara = QtWidgets.QLineEdit(Form)
        self.lineEdit_numara.setGeometry(QtCore.QRect(360, 80, 211, 51))
        self.lineEdit_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_numara.setMaxLength(9)
        self.lineEdit_numara.setObjectName("lineEdit_numara")
        self.lineEdit_numara.setValidator(QIntValidator())
        self.label_OGRENCI_NOT_GUNCELLEME_BOLUMU = QtWidgets.QLabel(Form)
        self.label_OGRENCI_NOT_GUNCELLEME_BOLUMU.setGeometry(QtCore.QRect(120, 0, 581, 71))
        self.label_OGRENCI_NOT_GUNCELLEME_BOLUMU.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        self.label_OGRENCI_NOT_GUNCELLEME_BOLUMU.setObjectName("label_OGRENCI_NOT_GUNCELLEME_BOLUMU")
        self.pushButton_OGRENCI_NOT_GUNCELLEME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_OGRENCI_NOT_GUNCELLEME_BOLUMU.setGeometry(QtCore.QRect(700, 0, 171, 71))
        self.pushButton_OGRENCI_NOT_GUNCELLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/cloudrefresh_icon-icons.com_54403.ico);")
        self.pushButton_OGRENCI_NOT_GUNCELLEME_BOLUMU.setText("")
        self.pushButton_OGRENCI_NOT_GUNCELLEME_BOLUMU.setObjectName("pushButton_OGRENCI_NOT_GUNCELLEME_BOLUMU")
        self.pushButton_2_OGRENCI_NOT_GUNCELLEME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setGeometry(QtCore.QRect(0, 0, 121, 101))
        self.pushButton_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/passed_exam_icon_175718.ico);")
        self.pushButton_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setText("")
        self.pushButton_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setObjectName("pushButton_2_OGRENCI_NOT_GUNCELLEME_BOLUMU")
        self.pushButton_3_OGRENCI_NOT_GUNCELLEME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setGeometry(QtCore.QRect(0, 100, 121, 101))
        self.pushButton_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/failed_exam_icon_175696.ico);")
        self.pushButton_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setText("")
        self.pushButton_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setObjectName("pushButton_3_OGRENCI_NOT_GUNCELLEME_BOLUMU")
        self.lline_OGRENCI_NOT_GUNCELLEME_BOLUMU = QtWidgets.QFrame(Form)
        self.lline_OGRENCI_NOT_GUNCELLEME_BOLUMU.setGeometry(QtCore.QRect(120, 140, 891, 20))
        self.lline_OGRENCI_NOT_GUNCELLEME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)
        self.lline_OGRENCI_NOT_GUNCELLEME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.lline_OGRENCI_NOT_GUNCELLEME_BOLUMU.setObjectName("lline_OGRENCI_NOT_GUNCELLEME_BOLUMU")
        self.line_2_OGRENCI_NOT_GUNCELLEME_BOLUMU = QtWidgets.QFrame(Form)
        self.line_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setGeometry(QtCore.QRect(0, 240, 1011, 20))
        self.line_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_2_OGRENCI_NOT_GUNCELLEME_BOLUMU.setObjectName("line_2_OGRENCI_NOT_GUNCELLEME_BOLUMU")
        self.line_3_OGRENCI_NOT_GUNCELLEME_BOLUMU = QtWidgets.QFrame(Form)
        self.line_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setGeometry(QtCore.QRect(0, 350, 1011, 20))
        self.line_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_3_OGRENCI_NOT_GUNCELLEME_BOLUMU.setObjectName("line_3_OGRENCI_NOT_GUNCELLEME_BOLUMU")
        self.lineEdit_ders_ismi = QtWidgets.QLineEdit(Form)
        self.lineEdit_ders_ismi.setGeometry(QtCore.QRect(360, 170, 211, 51))
        self.lineEdit_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_ders_ismi.setObjectName("lineEdit_ders_ismi")
        self.label_yeni_grade = QtWidgets.QLabel(Form)
        self.label_yeni_grade.setGeometry(QtCore.QRect(50, 490, 181, 41))
        self.label_yeni_grade.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_yeni_grade.setObjectName("label_yeni_grade")
        self.label_uyari = QtWidgets.QLabel(Form)
        self.label_uyari.setGeometry(QtCore.QRect(50, 560, 381, 41))
        self.label_uyari.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_uyari.setObjectName("label_uyari")
        self.label_yeni_grade_2 = QtWidgets.QLabel(Form)
        self.label_yeni_grade_2.setGeometry(QtCore.QRect(254, 489, 191, 41))
        self.label_yeni_grade_2.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: red;\n"
" color: #000000; ")
        self.label_yeni_grade_2.setText("")
        self.label_yeni_grade_2.setObjectName("label_yeni_grade_2")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.label_numara.setText(_translate("Form", "numara"))
        self.label_2_ders_ismi.setText(_translate("Form", "ders_ismi"))
        
        self.pushButton_grade_ortalama.setText(_translate("Form", "grade_ortalama"))
        self.checkBox_ogrenci_grade_basariyla_gosterildi.setText(_translate("Form", "ogrenci_grade_basariyla_gosterildi"))
        self.label_OGRENCI_NOT_GUNCELLEME_BOLUMU.setText(_translate("Form", "OGRENCI NOT ORTALAMASI GOSTERME BOLUMU"))
        self.label_yeni_grade.setText(_translate("Form", "YENİ GRADE ORTALAMASI"))
        self.label_uyari.setText(_translate("Form", "dersteki şu anlık genel başarı ortalamasını verir."))
    def start_timer(self):
        # QTimer ile 3 saniye bekleme
        QTimer.singleShot(5000, self.timeout)
        
    def timeout(self):
        self.checkBox_ogrenci_grade_basariyla_gosterildi.setChecked(False)
    def ogrenci_ortalama_goster(self):
        numara=self.lineEdit_numara.text()
        ders=self.lineEdit_ders_ismi.text()
        
        tablo.execute(''' SELECT grade FROM notlar  WHERE numara=? AND ders_ismi=? ''',(numara,ders))
        notlar=tablo.fetchall()
        not_toplamı=0
        for i in notlar:
            
            not_toplamı=not_toplamı+i[0]
        print(len(notlar))    
        print(not_toplamı)
        grade_ortalamasi=not_toplamı/len(notlar)
        
        self.label_yeni_grade_2.setText(f"{grade_ortalamasi:.2f} ")
        self.checkBox_ogrenci_grade_basariyla_gosterildi.setChecked(True)
        self.start_timer()
        



if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())

