# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page88.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!
import sqlite3
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QIntValidator


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1056, 876)
        Form.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(51, 119, 232, 255), stop:1 rgba(255, 255, 255, 255));\n"
"color: black;")

      
        


        self.checkBox_ogrenci_basariyla_eklendi = QtWidgets.QCheckBox(Form)
        self.checkBox_ogrenci_basariyla_eklendi.setGeometry(QtCore.QRect(10, 750, 511, 81))
        self.checkBox_ogrenci_basariyla_eklendi.setStyleSheet("background-color: lightgreen;\n"
"color: black;\n"
"font-weight: bold;\n"
"font-size: 12px;")
        self.checkBox_ogrenci_basariyla_eklendi.setObjectName("checkBox_ogrenci_basariyla_eklendi")
        self.label_OGRENCI_EKLEME_BOLUMU = QtWidgets.QLabel(Form)
        self.label_OGRENCI_EKLEME_BOLUMU.setGeometry(QtCore.QRect(100, 20, 581, 41))
        self.label_OGRENCI_EKLEME_BOLUMU.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; \n"
"    color: #FF0000;")
        self.label_OGRENCI_EKLEME_BOLUMU.setObjectName("label_OGRENCI_EKLEME_BOLUMU")
        
        self.pushButton_OGRENCI_EKLEME_BOLUMU = QtWidgets.QPushButton(Form)
        self.pushButton_OGRENCI_EKLEME_BOLUMU.setGeometry(QtCore.QRect(680, 0, 81, 81))
        self.pushButton_OGRENCI_EKLEME_BOLUMU.setStyleSheet("image: url(:/newPrefix/plus_40632.ico);")
        self.pushButton_OGRENCI_EKLEME_BOLUMU.setText("")
        self.pushButton_OGRENCI_EKLEME_BOLUMU.setObjectName("pushButton_OGRENCI_EKLEME_BOLUMU")
        
        self.pushButton_2 = QtWidgets.QPushButton(Form)
        self.pushButton_2.setGeometry(QtCore.QRect(970, 0, 111, 141))
        self.pushButton_2.setStyleSheet("image: url(:/newPrefix/education_elearning_online_school_students_icon_192494.ico);\n"
"background-color: rgb(255, 202, 67);\n"
"background-color: rgb(255, 182, 35);\n"
"background-color: rgb(136, 255, 24);")
        self.pushButton_2.setText("")
        self.pushButton_2.setObjectName("pushButton_2")
        
        self.tabWidget_OGRENCI_EKLEME_BOLUMU = QtWidgets.QTabWidget(Form)
        self.tabWidget_OGRENCI_EKLEME_BOLUMU.setGeometry(QtCore.QRect(20, 130, 741, 541))
        self.tabWidget_OGRENCI_EKLEME_BOLUMU.setObjectName("tabWidget_OGRENCI_EKLEME_BOLUMU")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")
        self.label_isim = QtWidgets.QLabel(self.tab)
        self.label_isim.setGeometry(QtCore.QRect(20, 50, 171, 51))
        self.label_isim.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_isim.setObjectName("label_isim")
        self.lineEdit_isim = QtWidgets.QLineEdit(self.tab)
        self.lineEdit_isim.setGeometry(QtCore.QRect(260, 50, 171, 51))
        self.lineEdit_isim.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_isim.setMaxLength(50)
        self.lineEdit_isim.setObjectName("lineEdit_isim")
        self.label_2_soyad = QtWidgets.QLabel(self.tab)
        self.label_2_soyad.setGeometry(QtCore.QRect(20, 210, 171, 51))
        self.label_2_soyad.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_2_soyad.setObjectName("label_2_soyad")
        self.lineEdit_2_soyad = QtWidgets.QLineEdit(self.tab)
        self.lineEdit_2_soyad.setGeometry(QtCore.QRect(260, 210, 171, 51))
        self.lineEdit_2_soyad.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_2_soyad.setMaxLength(50)
        self.lineEdit_2_soyad.setObjectName("lineEdit_2_soyad")
        self.label_4_sinif = QtWidgets.QLabel(self.tab)
        self.label_4_sinif.setGeometry(QtCore.QRect(20, 360, 171, 51))
        self.label_4_sinif.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_4_sinif.setObjectName("label_4_sinif")
        self.comboBox = QtWidgets.QComboBox(self.tab)
        self.comboBox.setGeometry(QtCore.QRect(270, 360, 171, 51))
        self.comboBox.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000;")
        self.comboBox.setObjectName("comboBox")
        self.comboBox.addItems([
            "101", "102", "103", "104", "105", "106", "107", "108", "109", "110", "111", "112"
        ])
        self.tabWidget_OGRENCI_EKLEME_BOLUMU.addTab(self.tab, "")
        self.tab_2 = QtWidgets.QWidget()
        self.tab_2.setObjectName("tab_2")
        self.label_3_numara = QtWidgets.QLabel(self.tab_2)
        self.label_3_numara.setGeometry(QtCore.QRect(10, 30, 171, 51))
        self.label_3_numara.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_3_numara.setObjectName("label_3_numara")
        self.label_5_bolum_id = QtWidgets.QLabel(self.tab_2)
        self.label_5_bolum_id.setGeometry(QtCore.QRect(10, 150, 171, 51))
        self.label_5_bolum_id.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_5_bolum_id.setObjectName("label_5_bolum_id")
        self.lineEdit_5_bolum_id = QtWidgets.QLineEdit(self.tab_2)
        self.lineEdit_5_bolum_id.setGeometry(QtCore.QRect(240, 150, 171, 51))
        self.lineEdit_5_bolum_id.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_5_bolum_id.setMaxLength(10)
        self.lineEdit_5_bolum_id.setObjectName("lineEdit_5_bolum_id")
        self.lineEdit_5_bolum_id.setValidator(QIntValidator())
        self.label_6_not = QtWidgets.QLabel(self.tab_2)
        self.label_6_not.setGeometry(QtCore.QRect(10, 270, 171, 51))
        self.label_6_not.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.label_6_not.setObjectName("label_6_not")
        self.lineEdit_6_not = QtWidgets.QLineEdit(self.tab_2)
        self.lineEdit_6_not.setGeometry(QtCore.QRect(240, 270, 171, 51))
        self.lineEdit_6_not.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit_6_not.setObjectName("lineEdit_6_not")
        self.lineEdit_6_not.setValidator(QIntValidator())

        self.pushButton_kayit_ekle = QtWidgets.QPushButton(self.tab_2)
        self.pushButton_kayit_ekle.setGeometry(QtCore.QRect(130, 410, 381, 41))
        self.pushButton_kayit_ekle.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_kayit_ekle.setObjectName("pushButton_kayit_ekle")
        self.pushButton_kayit_ekle.clicked.connect(self.ogrenci_ekle)

        self.label_OGRENCI_EKLEME_BOLUMU_UYARI = QtWidgets.QLabel(self.tab_2)
        self.label_OGRENCI_EKLEME_BOLUMU_UYARI.setGeometry(QtCore.QRect(10, 90, 141, 16))
        self.label_OGRENCI_EKLEME_BOLUMU_UYARI.setStyleSheet("background-color: rgb(255, 0, 0);")
        self.label_OGRENCI_EKLEME_BOLUMU_UYARI.setObjectName("label_OGRENCI_EKLEME_BOLUMU_UYARI")
        self.lineEdit = QtWidgets.QLineEdit(self.tab_2)
        self.lineEdit.setGeometry(QtCore.QRect(240, 31, 171, 51))
        self.lineEdit.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.lineEdit.setMaxLength(9)
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit.setValidator(QIntValidator())
        self.tabWidget_OGRENCI_EKLEME_BOLUMU.addTab(self.tab_2, "")
        self.lineEdit_6_not.setMaxLength(3)
        self.retranslateUi(Form)
        self.tabWidget_OGRENCI_EKLEME_BOLUMU.setCurrentIndex(1)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.checkBox_ogrenci_basariyla_eklendi.setText(_translate("Form", "ogrenci_basariyla_eklendi"))
        self.label_OGRENCI_EKLEME_BOLUMU.setText(_translate("Form", "OGRENCI EKLEME BOLUMU"))
        self.label_isim.setText(_translate("Form", "isim"))
        self.label_2_soyad.setText(_translate("Form", "soyad"))
        self.label_4_sinif.setText(_translate("Form", "sinif"))
        self.tabWidget_OGRENCI_EKLEME_BOLUMU.setTabText(self.tabWidget_OGRENCI_EKLEME_BOLUMU.indexOf(self.tab), _translate("Form", "Tab 1"))
        self.label_3_numara.setText(_translate("Form", "numara"))
        self.label_5_bolum_id.setText(_translate("Form", "bolum_id"))
        self.label_6_not.setText(_translate("Form", "not"))
        self.pushButton_kayit_ekle.setText(_translate("Form", "kayit_ekle"))
        self.label_OGRENCI_EKLEME_BOLUMU_UYARI.setText(_translate("Form", "\"Please enter 9 digits\""))
        self.tabWidget_OGRENCI_EKLEME_BOLUMU.setTabText(self.tabWidget_OGRENCI_EKLEME_BOLUMU.indexOf(self.tab_2), _translate("Form", "Tab 2"))

    def start_timer(self):
        # QTimer ile 3 saniye bekleme
        QTimer.singleShot(5000, self.timeout)
        


    def timeout(self):
        self.checkBox_ogrenci_basariyla_eklendi.setChecked(False)

    def ogrenci_ekle(self):
        baglanti = sqlite3.connect('kayit_sistemi.db')
        tablo = baglanti.cursor()# cursor nesnesi (tablo olarak adlandırıldı) SQL komutlarını çalıştırmamı sağlar.#sql satırlarına yorum satırı eklenmez."""""
        numara=self.lineEdit.text()
        soyad=self.lineEdit_2_soyad.text()
        ad=self.lineEdit_isim.text()
        nottt=self.lineEdit_6_not.text()
        bolum_id=self.lineEdit_5_bolum_id.text()
        sinif=self.comboBox.currentText()
        tablo.execute('''
                INSERT INTO ogrenciler (numara,soyad, isim, grade, sinif, bolum_id)
                VALUES (?,?, ?, ?, ?, ?)
        ''', (numara,soyad, ad, nottt, sinif, bolum_id))
        baglanti.commit()
        baglanti.close()
        self.start_timer()
        self.checkBox_ogrenci_basariyla_eklendi.setChecked(True)
        
        
    

      
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())
