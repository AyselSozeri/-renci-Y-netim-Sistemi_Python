# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page7.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
import sqlite3
baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()# cursor nesnesi (tablo olarak adlandırıldı) SQL komutlarını çalıştırmamı sağlar.#sql satırlarına yorum satırı eklenmez."""""
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QIntValidator

class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1106, 818)
        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;")

 
        
        
        


        self.label_sonuc = QtWidgets.QLabel(Form)
        self.label_sonuc.setGeometry(QtCore.QRect(50, 200, 300, 40))
        self.label_sonuc.setStyleSheet("font-weight: bold; font-size: 14px;")
        self.label_sonuc.setAlignment(QtCore.Qt.AlignCenter)


        self.pushButton_kaydi_sil = QtWidgets.QPushButton('Ders Ekle', Form)
        self.pushButton_kaydi_sil.setGeometry(QtCore.QRect(0, 190, 401, 51))
        self.pushButton_kaydi_sil.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_kaydi_sil.setObjectName("pushButton_kaydi_sil")
        self.pushButton_kaydi_sil.clicked.connect(self.ogrenci_sil)
        self.checkBox_ogrenci_basariyla_silindi = QtWidgets.QCheckBox(Form)
        self.checkBox_ogrenci_basariyla_silindi.setGeometry(QtCore.QRect(10, 670, 611, 81))
        self.checkBox_ogrenci_basariyla_silindi.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;")
        self.checkBox_ogrenci_basariyla_silindi.setObjectName("checkBox_ogrenci_basariyla_silindi")
        self.label_numara = QtWidgets.QLabel(Form)
        self.label_numara.setGeometry(QtCore.QRect(10, 100, 171, 41))
        self.label_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_numara.setObjectName("label_numara")
        self.lineEdit_numara = QtWidgets.QLineEdit(Form)
        self.lineEdit_numara.setGeometry(QtCore.QRect(220, 100, 181, 41))
        self.lineEdit_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_numara.setMaxLength(9)
        self.lineEdit_numara.setObjectName("lineEdit_numara")
        self.lineEdit_numara.setValidator(QIntValidator())
        self.label_OGRENCI_SILME_BOLUMU = QtWidgets.QLabel(Form)
        self.label_OGRENCI_SILME_BOLUMU.setGeometry(QtCore.QRect(120, 0, 671, 41))
        self.label_OGRENCI_SILME_BOLUMU.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        self.label_OGRENCI_SILME_BOLUMU.setObjectName("label_OGRENCI_SILME_BOLUMU")
        self.pushButton_OGRENCI_SILME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_OGRENCI_SILME_BOLUMU.setGeometry(QtCore.QRect(790, 0, 93, 41))
        self.pushButton_OGRENCI_SILME_BOLUMU.setStyleSheet("image: url(:/newPrefix/clear_format_icon_155647.ico);")
        self.pushButton_OGRENCI_SILME_BOLUMU.setText("")
        self.pushButton_OGRENCI_SILME_BOLUMU.setObjectName("pushButton_OGRENCI_SILME_BOLUMU")
        self.pushButton__OGRENCI_SILME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton__OGRENCI_SILME_BOLUMU.setGeometry(QtCore.QRect(0, 0, 121, 81))
        self.pushButton__OGRENCI_SILME_BOLUMU.setStyleSheet("image: url(:/newPrefix/minuscirclehd_106108.ico);")
        self.pushButton__OGRENCI_SILME_BOLUMU.setText("")
        self.pushButton__OGRENCI_SILME_BOLUMU.setObjectName("pushButton__OGRENCI_SILME_BOLUMU")
        self.line_OGRENCI_SILME_BOLUMU = QtWidgets.QFrame(Form)
        self.line_OGRENCI_SILME_BOLUMU.setGeometry(QtCore.QRect(0, 160, 981, 21))
        self.line_OGRENCI_SILME_BOLUMU.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_OGRENCI_SILME_BOLUMU.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_OGRENCI_SILME_BOLUMU.setObjectName("line_OGRENCI_SILME_BOLUMU")
        self.label_OGRENCI_SILME_BOLUMU_UYARI = QtWidgets.QLabel(Form)
        self.label_OGRENCI_SILME_BOLUMU_UYARI.setGeometry(QtCore.QRect(220, 150, 181, 16))
        self.label_OGRENCI_SILME_BOLUMU_UYARI.setStyleSheet("background-color: rgb(255, 0, 0);")
        self.label_OGRENCI_SILME_BOLUMU_UYARI.setObjectName("label_OGRENCI_SILME_BOLUMU_UYARI")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.pushButton_kaydi_sil.setText(_translate("Form", "kaydi_sil"))
        self.checkBox_ogrenci_basariyla_silindi.setText(_translate("Form", "ogrenci_basariyla_silindi"))
        self.label_numara.setText(_translate("Form", "numara"))
        self.label_OGRENCI_SILME_BOLUMU.setText(_translate("Form", "OGRENCI SILME BOLUMU"))
   
        self.label_OGRENCI_SILME_BOLUMU_UYARI.setText(_translate("Form", "\"Please enter 9 digits\""))
    
    def start_timer(self):
       
        QTimer.singleShot(5000, self.timeout)
        


    def timeout(self):
        self.checkBox_ogrenci_basariyla_silindi.setChecked(False)



    def ogrenci_sil(self):
        
        numara = self.lineEdit_numara.text()
        
        
        try:
            
                tablo.execute("DELETE FROM ogrenciler WHERE numara=?", (int(numara),))
                tablo.execute("DELETE FROM notlar WHERE numara=?", (int(numara),))
                tablo.execute("DELETE FROM dersler WHERE numara=?", (int(numara),))
                tablo.execute("DELETE FROM bolumler WHERE numara=?", (int(numara),))

        except:
             pass
        
    

        baglanti.commit()
        self.checkBox_ogrenci_basariyla_silindi.setChecked(True)
        self.start_timer()




if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())

