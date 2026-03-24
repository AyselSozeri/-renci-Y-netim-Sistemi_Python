# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page3.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
import sqlite3
baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()
from PyQt5.QtCore import QTimer
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QIntValidator
class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1086, 838)
        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;\n"
                    
"")

       

        self.lineEdit_ders_ismi = QtWidgets.QLineEdit(Form)
        self.lineEdit_ders_ismi.setGeometry(QtCore.QRect(310, 240, 161, 41))
        self.lineEdit_ders_ismi.setPlaceholderText("Ders ismini giriniz...")


        self.checkBox_ders_basariyla_eklendi_ogrenciye = QtWidgets.QCheckBox(Form)
        self.checkBox_ders_basariyla_eklendi_ogrenciye.setGeometry(QtCore.QRect(20, 730, 641, 61))
        self.checkBox_ders_basariyla_eklendi_ogrenciye.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;")
        self.checkBox_ders_basariyla_eklendi_ogrenciye.setObjectName("checkBox_ders_basariyla_eklendi_ogrenciye")
        self.label_DERS_EKLEME_BOLUMU = QtWidgets.QLabel(Form)
        self.label_DERS_EKLEME_BOLUMU.setGeometry(QtCore.QRect(90, 0, 541, 61))
        self.label_DERS_EKLEME_BOLUMU.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        self.label_DERS_EKLEME_BOLUMU.setObjectName("label_DERS_EKLEME_BOLUMU")
        self.pushButton_DERS_EKLEME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_DERS_EKLEME_BOLUMU.setGeometry(QtCore.QRect(630, 0, 93, 61))
        self.pushButton_DERS_EKLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/plus_40632.ico);")
        self.pushButton_DERS_EKLEME_BOLUMU.setText("")
        self.pushButton_DERS_EKLEME_BOLUMU.setObjectName("pushButton_DERS_EKLEME_BOLUMU")
        self.pushButton_2_DERS_EKLEME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_2_DERS_EKLEME_BOLUMU.setGeometry(QtCore.QRect(970, 0, 121, 91))
        self.pushButton_2_DERS_EKLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/search_book_open_search_locate_6178.ico);")
        self.pushButton_2_DERS_EKLEME_BOLUMU.setText("")
        self.pushButton_2_DERS_EKLEME_BOLUMU.setObjectName("pushButton_2_DERS_EKLEME_BOLUMU")
        self.pushButton_4_DERS_EKLEME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_4_DERS_EKLEME_BOLUMU.setGeometry(QtCore.QRect(972, 90, 121, 111))
        self.pushButton_4_DERS_EKLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/dictionary_book_19723.ico);")
        self.pushButton_4_DERS_EKLEME_BOLUMU.setText("")
        self.pushButton_4_DERS_EKLEME_BOLUMU.setObjectName("pushButton_4_DERS_EKLEME_BOLUMU")
        self.pushButton_ders_ekle = QtWidgets.QPushButton(Form)
        self.pushButton_ders_ekle.setGeometry(QtCore.QRect(50, 390, 471, 51))
        self.pushButton_ders_ekle.clicked.connect(self.ders_ekle_ogrenciye)
        self.pushButton_ders_ekle.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_ders_ekle.setObjectName("pushButton_ders_ekle")
        self.pushButton_ders_ekle.clicked.connect(self.ders_ekle_ogrenciye)
        self.lineEdit_ders_ismi = QtWidgets.QLineEdit(Form)
        self.lineEdit_ders_ismi.setGeometry(QtCore.QRect(310, 240, 161, 41))
        self.lineEdit_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_ders_ismi.setMaxLength(15)
        self.lineEdit_ders_ismi.setObjectName("lineEdit_ders_ismi")
        self.label_2_ders_ismi = QtWidgets.QLabel(Form)
        self.label_2_ders_ismi.setGeometry(QtCore.QRect(60, 240, 171, 41))
        self.label_2_ders_ismi.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_2_ders_ismi.setObjectName("label_2_ders_ismi")
        self.label_numara = QtWidgets.QLabel(Form)
        self.label_numara.setGeometry(QtCore.QRect(60, 140, 171, 41))
        self.label_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_numara.setObjectName("label_numara")
        self.lineEdit_2_numara = QtWidgets.QLineEdit(Form)
        self.lineEdit_2_numara.setGeometry(QtCore.QRect(310, 140, 161, 41))
        self.lineEdit_2_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_2_numara.setMaxLength(9)
        self.lineEdit_2_numara.setObjectName("lineEdit_2_numara")
        self.lineEdit_2_numara.setValidator(QIntValidator())
        self.label_DERS_EKLEME_BOLUMU_UYARI = QtWidgets.QLabel(Form)
        self.label_DERS_EKLEME_BOLUMU_UYARI.setGeometry(QtCore.QRect(310, 180, 141, 16))
        self.label_DERS_EKLEME_BOLUMU_UYARI.setStyleSheet("background-color: rgb(255, 0, 0);")
        self.label_DERS_EKLEME_BOLUMU_UYARI.setObjectName("label_DERS_EKLEME_BOLUMU_UYARI")
        self.line_DERS_EKLEME_BOLUMU = QtWidgets.QFrame(Form)
        self.line_DERS_EKLEME_BOLUMU.setGeometry(QtCore.QRect(20, 200, 591, 31))
        self.line_DERS_EKLEME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_DERS_EKLEME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_DERS_EKLEME_BOLUMU.setObjectName("line_DERS_EKLEME_BOLUMU")
        self.label_eklenen_ders = QtWidgets.QLabel(Form)
        self.label_eklenen_ders.setGeometry(QtCore.QRect(60, 309, 171, 51))
        self.label_eklenen_ders.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_eklenen_ders.setObjectName("label_eklenen_ders")
        self.label_eklenen_ders_2 = QtWidgets.QLabel(Form)
        self.label_eklenen_ders_2.setGeometry(QtCore.QRect(310, 310, 281, 51))
        self.label_eklenen_ders_2.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: red;\n"
" color: #000000; ")
        self.label_eklenen_ders_2.setText("")
        self.label_eklenen_ders_2.setObjectName("label_eklenen_ders_2")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.checkBox_ders_basariyla_eklendi_ogrenciye.setText(_translate("Form", "ders_basariyla_eklendi_ogrenciye"))
        self.label_DERS_EKLEME_BOLUMU.setText(_translate("Form", "DERS EKLEME BOLUMU"))
        self.pushButton_ders_ekle.setText(_translate("Form", "ders_ekle"))
        self.label_2_ders_ismi.setText(_translate("Form", "ders_ismi"))
        self.label_numara.setText(_translate("Form", "numara"))
        self.label_DERS_EKLEME_BOLUMU_UYARI.setText(_translate("Form", "\"Please enter 9 digits\""))
        self.label_eklenen_ders.setText(_translate("Form", "EKLENEN DERS"))


    def start_timer(self):
        # QTimer ile 3 saniye bekleme
        QTimer.singleShot(5000, self.timeout)
        


    def timeout(self):
        self.checkBox_ders_basariyla_eklendi_ogrenciye.setChecked(False)


    def ders_ekle_ogrenciye(self):
        numara = self.lineEdit_2_numara.text()
        ders_ismi=self.lineEdit_ders_ismi.text()

        try:
        # Veritabanına bağlantı oluştur
                baglanti = sqlite3.connect('kayit_sistemi.db')
                tablo = baglanti.cursor()

                                                # Öncelikle girilen ders veritabanında var mı kontrol et, yoksa ekle

                tablo.execute("SELECT ders_ismi FROM dersler WHERE ders_ismi = ?", (ders_ismi,))

                ders = tablo.fetchone()
                tablo.execute("SELECT numara FROM ogrenciler WHERE numara = ?", (numara,))
                ogrenci = tablo.fetchone()
                if ogrenci is None:
                     print("Ders Ekleme başarısız Öğrenci Bulunamadı")
                
                else:
                     tablo.execute("INSERT INTO dersler (numara,ders_ismi) VALUES(?,?)",(numara,ders_ismi))
                     baglanti.commit()
                     
                


        except sqlite3.Error as e:
                print(f"Veritabanı hatası: {e}")

        ders_metni=""                                
        tablo.execute("SELECT ders_ismi FROM dersler WHERE numara=?",(numara,))
        dersler=tablo.fetchall()
        
        for ders in dersler:
              ders_metni+=ders[0]+","
              
        
        self.label_eklenen_ders_2.setText(ders_metni[:-1])
        self.checkBox_ders_basariyla_eklendi_ogrenciye.setChecked(True)
        self.start_timer()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())
















