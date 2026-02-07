from PyQt5 import QtWidgets, uic
from pymongo import MongoClient
import sys


client = MongoClient("mongodb://localhost:27017/")
db = client["MuzikCalarDB"]
collection = db["kullanicilar"] 

class SignupWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('signup.ui', self) 
        self.btn_signup.clicked.connect(self.kayit_ol)
        self.btn_geridon.clicked.connect(self.geri_don)
        
       

    def kayit_ol(self):
        user = self.input_user.text()
        pw = self.input_pass.text() 
        if user == "" or pw == "":
            QtWidgets.QMessageBox.warning(self, "Hata", "Alanlar boş bırakılamaz!")
            return
        var_mi = collection.find_one({"username": user})
        if var_mi:
            QtWidgets.QMessageBox.warning(self, "Hata", "Bu kullanıcı adı zaten alınmış!")
        else:
            yeni_kullanici = {
                "username": user,
                "password": pw,
                "role": "user" 
            }
            collection.insert_one(yeni_kullanici)
            QtWidgets.QMessageBox.information(self, "Başarılı", "Kayıt tamamlandı! Giriş yapabilirsiniz.")
            self.geri_don()


    def geri_don(self):
        self.login_penceresi = LoginWindow()
        self.login_penceresi.show()
        self.close()


class LoginWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('login.ui', self)
        self.btn_login.clicked.connect(self.giris_yap)
        self.btn_go_signup.clicked.connect(self.kayit_ekranini_ac)
    

    def kayit_ekranini_ac(self):
        self.kayit_penceresi = SignupWindow()
        self.kayit_penceresi.show()
        self.close()


    def giris_yap(self):
        user = self.input_user.text()
        pw = self.input_pass.text()
        sonuc = collection.find_one({"username": user, "password": pw})
        if sonuc:
            if sonuc["role"] == "admin":
                from admin_panel import AdminWindow
                self.yeni_ekran = AdminWindow()
            else:
                from main import AnaPencere 
                self.yeni_ekran = AnaPencere()             
            self.yeni_ekran.show()
            self.close()
        else:
            QtWidgets.QMessageBox.warning(self, "Hata", "Kullanıcı adı veya şifre yanlış!")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    pencere = LoginWindow()
    pencere.show()
    sys.exit(app.exec_())
