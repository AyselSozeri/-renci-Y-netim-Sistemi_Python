# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'page1.ui'
#
# Created by: PyQt5 UI code generator 5.6
#
# WARNING! All changes made in this file will be lost!

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1058, 732)
        MainWindow.setStyleSheet("color: rgb(255, 6, 60);\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(0, 228, 231, 255), stop:1 rgba(255, 255, 255, 255));")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.groupBox_kayit_menusu_secenekleri = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox_kayit_menusu_secenekleri.setGeometry(QtCore.QRect(280, 30, 491, 581))
        self.groupBox_kayit_menusu_secenekleri.setStyleSheet("background-color: beige;\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 rgba(0, 0, 192, 255), stop:1 rgba(255, 255, 255, 255));\n"
"\n"
"color: black;")
        self.groupBox_kayit_menusu_secenekleri.setObjectName("groupBox_kayit_menusu_secenekleri")
        self.pushButton_2_ders_ekle_ogrenciye = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton_2_ders_ekle_ogrenciye.setGeometry(QtCore.QRect(150, 210, 171, 28))
        self.pushButton_2_ders_ekle_ogrenciye.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_2_ders_ekle_ogrenciye.setObjectName("pushButton_2_ders_ekle_ogrenciye")
        self.pushButton_3_ogrenci_not_guncelle = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton_3_ogrenci_not_guncelle.setGeometry(QtCore.QRect(150, 410, 171, 28))
        self.pushButton_3_ogrenci_not_guncelle.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_3_ogrenci_not_guncelle.setObjectName("pushButton_3_ogrenci_not_guncelle")
        self.pushButton_4_ogrenci_not_goster = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton_4_ogrenci_not_goster.setGeometry(QtCore.QRect(150, 360, 171, 28))
        self.pushButton_4_ogrenci_not_goster.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_4_ogrenci_not_goster.setObjectName("pushButton_4_ogrenci_not_goster")
        self.pushButton_5_ogrenci_bolum_ekle = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton_5_ogrenci_bolum_ekle.setGeometry(QtCore.QRect(150, 160, 171, 28))
        self.pushButton_5_ogrenci_bolum_ekle.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_5_ogrenci_bolum_ekle.setObjectName("pushButton_5_ogrenci_bolum_ekle")
        self.pushButton_6_ogrenci_sil = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton_6_ogrenci_sil.setGeometry(QtCore.QRect(150, 460, 171, 28))
        self.pushButton_6_ogrenci_sil.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_6_ogrenci_sil.setObjectName("pushButton_6_ogrenci_sil")
        self.pushButton_7_ogrenci_ekle = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton_7_ogrenci_ekle.setGeometry(QtCore.QRect(150, 110, 171, 28))
        self.pushButton_7_ogrenci_ekle.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_7_ogrenci_ekle.setObjectName("pushButton_7_ogrenci_ekle")
        self.label_ISTEDIGIN_SECENEGI_SECINIZ = QtWidgets.QLabel(self.groupBox_kayit_menusu_secenekleri)
        self.label_ISTEDIGIN_SECENEGI_SECINIZ.setGeometry(QtCore.QRect(70, 60, 311, 31))
        self.label_ISTEDIGIN_SECENEGI_SECINIZ.setStyleSheet("   font-weight: bold;\n"
"    font-size: 18px;\n"
"    background-color: #FFFDD0; /* Krem arka plan rengi */\n"
"    color: #FF0000; /* Kırmızı yazı rengi */")
        self.label_ISTEDIGIN_SECENEGI_SECINIZ.setObjectName("label_ISTEDIGIN_SECENEGI_SECINIZ")
        self.pushButton = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton.setGeometry(QtCore.QRect(150, 310, 171, 28))
        self.pushButton.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton.setObjectName("pushButton")
        self.pushButton_ogrenci_dersleri_goster = QtWidgets.QPushButton(self.groupBox_kayit_menusu_secenekleri)
        self.pushButton_ogrenci_dersleri_goster.setGeometry(QtCore.QRect(150, 260, 171, 28))
        self.pushButton_ogrenci_dersleri_goster.setStyleSheet("font-weight: bold;\n"
"font-size: 12px;\n"
"background-color: #ADD8E6;\n"
" color: #000000; ")
        self.pushButton_ogrenci_dersleri_goster.setObjectName("pushButton_ogrenci_dersleri_goster")
        self.pushButton_ISTEDIGINIZ_SECENEGI_SECINIZ = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_ISTEDIGINIZ_SECENEGI_SECINIZ.setGeometry(QtCore.QRect(50, 30, 93, 91))
        self.pushButton_ISTEDIGINIZ_SECENEGI_SECINIZ.setStyleSheet("image: url(:/jpg/Downloads/3069198-cap-education-hat-school_112714.ico);")
        self.pushButton_ISTEDIGINIZ_SECENEGI_SECINIZ.setText("")
        self.pushButton_ISTEDIGINIZ_SECENEGI_SECINIZ.setObjectName("pushButton_ISTEDIGINIZ_SECENEGI_SECINIZ")
        self.pushButton_2_ISTEDIGINIZ_SECENEGI_SECINIZ = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2_ISTEDIGINIZ_SECENEGI_SECINIZ.setGeometry(QtCore.QRect(860, 20, 93, 81))
        self.pushButton_2_ISTEDIGINIZ_SECENEGI_SECINIZ.setStyleSheet("image: url(:/jpg/Downloads/study_education_open_book_read_icon_261784.ico);")
        self.pushButton_2_ISTEDIGINIZ_SECENEGI_SECINIZ.setText("")
        self.pushButton_2_ISTEDIGINIZ_SECENEGI_SECINIZ.setObjectName("pushButton_2_ISTEDIGINIZ_SECENEGI_SECINIZ")
        self.pushButton_3_ISTEDIGINIZ_SECENEGI_SECINIZ = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3_ISTEDIGINIZ_SECENEGI_SECINIZ.setGeometry(QtCore.QRect(50, 217, 93, 91))
        self.pushButton_3_ISTEDIGINIZ_SECENEGI_SECINIZ.setStyleSheet("image: url(:/jpg/Downloads/login_gov_icon_146024.ico);")
        self.pushButton_3_ISTEDIGINIZ_SECENEGI_SECINIZ.setText("")
        self.pushButton_3_ISTEDIGINIZ_SECENEGI_SECINIZ.setObjectName("pushButton_3_ISTEDIGINIZ_SECENEGI_SECINIZ")
        self.pushButton_4_ISTEDIGINIZ_SECENEGI_SECINIZ = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4_ISTEDIGINIZ_SECENEGI_SECINIZ.setGeometry(QtCore.QRect(60, 420, 93, 91))
        self.pushButton_4_ISTEDIGINIZ_SECENEGI_SECINIZ.setStyleSheet("image: url(:/jpg/Downloads/map_address_navigation_direction_location_of_school_icon_261299.ico);")
        self.pushButton_4_ISTEDIGINIZ_SECENEGI_SECINIZ.setText("")
        self.pushButton_4_ISTEDIGINIZ_SECENEGI_SECINIZ.setObjectName("pushButton_4_ISTEDIGINIZ_SECENEGI_SECINIZ")
        self.pushButton_5_ISTEDIGINIZ_SECENEGI_SECINIZ = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_5_ISTEDIGINIZ_SECENEGI_SECINIZ.setGeometry(QtCore.QRect(890, 400, 111, 121))
        self.pushButton_5_ISTEDIGINIZ_SECENEGI_SECINIZ.setStyleSheet("image: url(:/jpg/Downloads/paper_document_form_file_icon_210961.ico);")
        self.pushButton_5_ISTEDIGINIZ_SECENEGI_SECINIZ.setText("")
        self.pushButton_5_ISTEDIGINIZ_SECENEGI_SECINIZ.setObjectName("pushButton_5_ISTEDIGINIZ_SECENEGI_SECINIZ")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1058, 26))
        self.menubar.setObjectName("menubar")
        self.menuAna_kay_t_men_s = QtWidgets.QMenu(self.menubar)
        self.menuAna_kay_t_men_s.setObjectName("menuAna_kay_t_men_s")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.actionKay_t_se_eneklerini_listele = QtWidgets.QAction(MainWindow)
        self.actionKay_t_se_eneklerini_listele.setObjectName("actionKay_t_se_eneklerini_listele")
        self.menuAna_kay_t_men_s.addAction(self.actionKay_t_se_eneklerini_listele)
        self.menubar.addAction(self.menuAna_kay_t_men_s.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        self.pushButton_2_ders_ekle_ogrenciye.clicked.connect(self.ogrenci_ekle_ders)
        self.pushButton_6_ogrenci_sil.clicked.connect(self.ogrenci_sil)
        self.pushButton_ogrenci_dersleri_goster.clicked.connect(self.ogrenci_dersleri_goster)
        self.pushButton_7_ogrenci_ekle.clicked.connect(self.ogrenci_ekle)
        self.pushButton_4_ogrenci_not_goster.clicked.connect(self.ogrenci_not_goster)
        self.pushButton.clicked.connect(self.ogrenci_not_ekle)
        self.pushButton_3_ogrenci_not_guncelle.clicked.connect(self.ogrenci_grade_ortalama)
        self.pushButton_5_ogrenci_bolum_ekle.clicked.connect(self.ogrenci_bolum_ekle)
    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.groupBox_kayit_menusu_secenekleri.setTitle(_translate("MainWindow", "kayit_menusu_secenekleri"))
        self.pushButton_2_ders_ekle_ogrenciye.setText(_translate("MainWindow", "ders_ekle_ogrenciye"))
        self.pushButton_3_ogrenci_not_guncelle.setText(_translate("MainWindow", "not_ortalaması_goster"))
        self.pushButton_4_ogrenci_not_goster.setText(_translate("MainWindow", "ogrenci_not_goster"))
        self.pushButton_5_ogrenci_bolum_ekle.setText(_translate("MainWindow", "ogrenci_alan_ekle"))
        self.pushButton_6_ogrenci_sil.setText(_translate("MainWindow", "ogrenci_sil"))
        self.pushButton_7_ogrenci_ekle.setText(_translate("MainWindow", "ogrenci_ekle"))
        self.label_ISTEDIGIN_SECENEGI_SECINIZ.setText(_translate("MainWindow", "İSTEDİGİNİZ SEÇENEĞİ SEÇİNİZ"))
        self.pushButton.setText(_translate("MainWindow", "ogrencı_not_ekle"))
        self.pushButton_ogrenci_dersleri_goster.setText(_translate("MainWindow", "ogrenci_dersleri_goster"))
        self.menuAna_kay_t_men_s.setTitle(_translate("MainWindow", "ana_kayıt_menüsü"))
        self.actionKay_t_se_eneklerini_listele.setText(_translate("MainWindow", "kayıt_seçeneklerini_listele"))
    def ogrenci_ekle(self):
        import page8
        self.window = QtWidgets.QWidget()
        self.ui = page8.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show()    
    def ogrenci_sil(self):
        import page7
        self.window = QtWidgets.QWidget()
        self.ui = page7.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show() 
    def ogrenci_dersleri_goster(self):
        import page2
        self.window = QtWidgets.QWidget()
        self.ui = page2.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show() 
    def ogrenci_ekle_ders(self):
        import page3
        self.window = QtWidgets.QWidget()
        self.ui = page3.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show()  
    def ogrenci_not_goster(self):
        import page5
        self.window = QtWidgets.QWidget()
        self.ui = page5.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show()  
    def ogrenci_bolum_ekle(self):
        import page6
        self.window = QtWidgets.QWidget()
        self.ui = page6.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show()
    def ogrenci_grade_ortalama(self):
        import page4
        self.window = QtWidgets.QWidget()
        self.ui = page4.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show()     
    def ogrenci_not_ekle(self):
        import page9
        self.window = QtWidgets.QWidget()
        self.ui = page9.Ui_Form()
        self.ui.setupUi(self.window)
        self.window.show()  

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())

