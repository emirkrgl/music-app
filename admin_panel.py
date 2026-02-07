from PyQt5 import QtWidgets, uic
from pymongo import MongoClient
from PyQt5.QtWidgets import QInputDialog,QLineEdit,QMessageBox,QTableWidgetItem

class AdminWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super(AdminWindow, self).__init__()
        uic.loadUi('admin.ui', self)
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["MuzikCalarDB"]
        self.collection = self.db["kullanicilar"]
        self.btn_delete.clicked.connect(self.kullanici_sil)
        self.btn_add.clicked.connect(self.kullanici_ekle)
        self.kullanicilari_yukle()

#    FONKSİYONLAR
    def kullanicilari_yukle(self):
        self.table_users.setColumnCount(2)
        self.table_users.setHorizontalHeaderLabels(["Kullanıcı Adı", "Rol"])
        kullanicilar = list(self.collection.find({"role": "user"}))
        self.table_users.setRowCount(len(kullanicilar))
        for satir_index, veri in enumerate(kullanicilar):
            self.table_users.setItem(satir_index, 0, QtWidgets.QTableWidgetItem(veri["username"]))
            self.table_users.setItem(satir_index, 1, QtWidgets.QTableWidgetItem(veri["role"]))


    def kullanici_sil(self):
        secili_satir = self.table_users.currentRow()
        if secili_satir != -1: 
            kullanici_adi = self.table_users.item(secili_satir, 0).text()     
            onay = QtWidgets.QMessageBox.question(self, "Onay", 
                                                f"{kullanici_adi} isimli kullanıcıyı silmek istiyor musunuz?",
                                                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
            if onay == QtWidgets.QMessageBox.Yes:
                self.collection.delete_one({"username": kullanici_adi})
                self.kullanicilari_yukle()
                QtWidgets.QMessageBox.information(self, "Başarılı", "Kullanıcı silindi.")
        else:
            QtWidgets.QMessageBox.warning(self, "Uyarı", "Lütfen silmek istediğiniz kullanıcıyı tablodan seçin!")



    def kullanici_ekle(self):
        username, ok1 = QInputDialog.getText(self, 'Kullanıcı Kaydı', 'Kullanıcı Adı:')
        if not ok1 or not username: return 
        password, ok2 = QInputDialog.getText(self, 'Kullanıcı Kaydı', 'Şifre:', QLineEdit.Password)
        if not ok2 or not password: return
        roller = ["user", "admin"]
        rol, ok3 = QInputDialog.getItem(self, "Rol Seçimi", "Kullanıcı Rolü:", roller, 0, False)
        if not ok3: return
        try:
            yeni_user = {
                "username": username.strip(),
                "password": password,  
                "role": rol,
            }
            self.db.kullanicilar.insert_one(yeni_user)
            self.tabloyu_yenile()
            QMessageBox.information(self, "Başarılı", f"{username} isimli kullanıcı başarıyla kaydedildi!")
        except Exception as e:
            QMessageBox.critical(self, "Hata", f"Kaydedilemedi: {e}")



    def tabloyu_yenile(self):
        self.table_users.setRowCount(0)
        kullanicilar = list(self.db.kullanicilar.find())
        for row_number, user in enumerate(kullanicilar):
            self.table_users.insertRow(row_number)
            self.table_users.setItem(row_number, 0, QTableWidgetItem(user.get("username", "Bilinmiyor")))
            self.table_users.setItem(row_number, 1, QTableWidgetItem(user.get("role", "user")))



    