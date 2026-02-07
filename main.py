import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent, QMediaPlaylist
from PyQt5.QtCore import QUrl,Qt
from arayuzson import Ui_MainWindow  
from database import MuzikVeritabani
import random


class AnaPencere(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        
        self.setupUi(self)
        self.db=MuzikVeritabani()
        self.player = QMediaPlayer()
        self.listeyi_yenile()
       
        self.volumeSlider.setRange(0, 100) 
        self.volumeSlider.setValue(50)    
        self.player.setVolume(50)

        # Connect kısımları 
        self.volumeSlider.valueChanged.connect(lambda: self.player.setVolume(self.volumeSlider.value()))

        self.sesButonu.clicked.connect(self.sesi_kapat_ac)

        self.setWindowTitle("--E MÜZİK--")
        
        self.anaSayfaButonu.clicked.connect(lambda: self.st_et.setCurrentIndex(0))
        self.playlistsButonu.clicked.connect(lambda: self.st_et.setCurrentIndex(1))
        self.aramaButonu.clicked.connect(lambda: self.st_et.setCurrentIndex(2))
        
        self.dosya_ekle.clicked.connect(self.add_songs)
        self.oynatButonu.clicked.connect(self.play_songs)
        self.durdurButonu.clicked.connect(self.pause)

        self.st_et.setCurrentIndex(0)
      
        self.player.positionChanged.connect(self.slider_ileri)
        
        self.player.durationChanged.connect(self.slider_max_ayarla)
       
        self.sarkiSlider.sliderMoved.connect(self.slider_elle_degistir)

        self.shuffleButon.clicked.connect(self.karisik_cal) 
        self.ileriButonu.clicked.connect(self.sonraki_sarki) 
        self.geriButonu.clicked.connect(self.onceki_sarki)  

        self.player.positionChanged.connect(self.zamani_guncelle)
        
        self.player.durationChanged.connect(self.toplam_sureyi_ayarla)

        self.lineEdit.textChanged.connect(self.arama_yap)

        self.deleteButton.clicked.connect(self.sarki_sil)

        self.lineEdit.textChanged.connect(self.arama_yap)

        self.eski_ses=50

        self.su_an_calan = ""

        self.playlistEkleButton.clicked.connect(self.yeni_playlist_olustur)
        
        self.playlistleri_listele()

        self.loaded_songs_listWidget.setContextMenuPolicy(Qt.CustomContextMenu)
        
        self.loaded_songs_listWidget.customContextMenuRequested.connect(self.sag_tik_menusu_ac)
       
        self.listWidget_2.itemDoubleClicked.connect(self.playlist_icerigini_goster)

        self.listWidget.itemDoubleClicked.connect(self.playSongs)

        self.playlist_sil.clicked.connect(self.secili_playlisti_sil)



    #Fonksiyonlar
    def listeyi_yenile(self):
        self.loaded_songs_listWidget.clear()
        tum_sarkilar = self.db.tum_sarkilari_getir()
        for sarki in tum_sarkilar:
            self.loaded_songs_listWidget.addItem(sarki['ad'])



    def sesi_kapat_ac(self):
        su_anki_ses = self.volumeSlider.value()
        if su_anki_ses == 0:
            if self.eski_ses == 0:
                self.eski_ses = 20
            self.volumeSlider.setValue(self.eski_ses)
        else: 
            self.eski_ses = su_anki_ses
            self.volumeSlider.setValue(0)
            
         


    def add_songs(self):
        files, _ = QFileDialog.getOpenFileNames(
            self,
            caption='Şarkı Seç',
            directory=':\\',
            filter='Supported Files (*.mp3 *.mpeg *.ogg *.m4a *.wma *.aac *.amr)'
        )
        if files:
            for dosya_yolu in files:
                dosya_adi = os.path.basename(dosya_yolu)
                yeni_sarki = {
                    "ad": dosya_adi,
                    "dosya_yolu": dosya_yolu
                }
                self.db.sarkiekle(yeni_sarki)
            self.listeyi_yenile()


    def play_songs(self):
        try:
            secilen_oge = self.loaded_songs_listWidget.currentItem()
            if secilen_oge is None:
                return 0
            sarki_adi = secilen_oge.text()
            sonuclar = self.db.sarki_ara(sarki_adi)
            if len(sonuclar) > 0:
                bulunan_sarki = sonuclar[0] 
                dosya_yolu = bulunan_sarki['dosya_yolu']
                url = QUrl.fromLocalFile(dosya_yolu)
                content = QMediaContent(url)
                self.player.setMedia(content)
                sarki_adi = secilen_oge.text()
                self.su_an_calan = sarki_adi
                self.player.play()
            else:
                print("Hata: Dosya veritabanında bulunamadı.")  
        except Exception as e:
            print(f"Oynatma hatası: {e}")
    
    def playSongs(self):
        try:
            secilenOge=self.listWidget.currentItem()
            sarki_adi2=secilenOge.text()
            sonuclar2=self.db.sarki_ara(sarki_adi2)
            if len(sonuclar2)>0:
                bulunanSarki=sonuclar2[0]
                dosyaYolu=bulunanSarki['dosya_yolu']
                url1=QUrl.fromLocalFile(dosyaYolu)
                content1=QMediaContent(url1)
                self.player.setMedia(content1)
                sarki_adi2=secilenOge.text()
                self.suancalan=sarki_adi2
                self.player.play()
            else:
                print("Hata: Dosya veritabanında bulunamadı.")  
        except Exception as e:
            print(f"Oynatma hatası: {e}")



    def pause(self):
        if self.player.state() == QMediaPlayer.PlayingState:
            self.player.pause()
        else:
            self.player.play() 


    def slider_ileri(self,pozisyon):
        self.sarkiSlider.setValue(pozisyon)


    def slider_max_ayarla(self,süre):
        self.sarkiSlider.setRange(0,süre)


    def slider_elle_degistir(self,pozisyon):
        self.player.setPosition(pozisyon)

    
    def sonraki_sarki(self):
        su_anki_sira = self.loaded_songs_listWidget.currentRow()
        toplam_sarki = self.loaded_songs_listWidget.count()
        if toplam_sarki > 0:
            if su_anki_sira >= toplam_sarki - 1:
                yeni_sira = 0
            else:
                yeni_sira = su_anki_sira + 1
            self.loaded_songs_listWidget.setCurrentRow(yeni_sira)
            self.play_songs() 


    def onceki_sarki(self):
        su_anki_sira = self.loaded_songs_listWidget.currentRow()
        toplam_sarki = self.loaded_songs_listWidget.count()
        if toplam_sarki > 0:
            if su_anki_sira <= 0:
                yeni_sira = toplam_sarki - 1
            else:
                yeni_sira = su_anki_sira - 1
            self.loaded_songs_listWidget.setCurrentRow(yeni_sira)
            self.play_songs()


    def zamani_guncelle(self, position):
        self.sarkiSlider.setValue(position)
        saniye = (position // 1000) % 60
        dakika = (position // 60000)
        zaman_metni = f"{dakika}:{saniye:02}"
        self.sarkiZamani.setText(zaman_metni)


    def toplam_sureyi_ayarla(self, duration):
        self.sarkiSlider.setRange(0, duration)
    
    
    def karisik_cal(self):
        toplam_sarki = self.loaded_songs_listWidget.count()
        if toplam_sarki > 0:          
            rastgele_sira = random.randint(0, toplam_sarki - 1)
            self.loaded_songs_listWidget.setCurrentRow(rastgele_sira)
            self.play_songs()

           
    def arama_yap(self):
        aranan_metin = self.lineEdit.text()
        bulunanlar = self.db.sarki_ara(aranan_metin)
        self.listWidget.clear()
        for sarki in bulunanlar:
            self.listWidget.addItem(sarki['ad'])


    def sarki_sil(self):  
        secili_oge = self.loaded_songs_listWidget.currentItem()
        if secili_oge:
            silinecek_isim = secili_oge.text()
            cevap = QMessageBox.question(
                self, 
                "Şarkı Sil", 
                f"{silinecek_isim} silinsin mi?", 
                QMessageBox.Yes | QMessageBox.No
            )
            if cevap == QMessageBox.Yes:
                if hasattr(self, 'su_an_calan') and silinecek_isim == self.su_an_calan:
                    self.player.stop()
                    self.player.setMedia(QMediaContent()) 
                    self.su_an_calan = "" 
                    print("Çalan şarkı silindiği için müzik kesildi.")
                self.db.sarki_sil(silinecek_isim)
                secili_satir = self.loaded_songs_listWidget.currentRow()
                if secili_satir != -1:
                    self.loaded_songs_listWidget.takeItem(secili_satir)
                    print(f"{silinecek_isim} başarıyla silindi.")
        else:
            print("Silinecek şarkı seçilmedi!")

    
    def yeni_playlist_olustur(self):
        isim, ok = QInputDialog.getText(self, 'Playlist Oluştur', 'Playlist Adı Giriniz:')
        if ok and isim:
            self.db.playlist_olustur(isim)
            self.playlistleri_listele()
            print(f"Playlist oluşturuldu: {isim}")


    def playlistleri_listele(self):
        self.listWidget_2.clear()
        playlistler = self.db.playlist_getir()
        for pl in playlistler:
            self.listWidget_2.addItem(pl['ad'])


    def sag_tik_menusu_ac(self, position):    
        if self.loaded_songs_listWidget.itemAt(position):
            menu = QMenu()
            ekle_menusu = menu.addMenu("Playlist Ekle")
            playlistler = self.db.playlist_getir()           
            for pl in playlistler:
                pl_adi = pl['ad']
                action = ekle_menusu.addAction(pl_adi)
                action.triggered.connect(lambda checked, a=pl_adi: self.sarkiyi_playliste_kaydet(a))
            menu.exec_(self.loaded_songs_listWidget.mapToGlobal(position))


    
    def sarkiyi_playliste_kaydet(self, playlist_adi):
        secili_sarki = self.loaded_songs_listWidget.currentItem().text()
        self.db.playliste_sarki_ekle(playlist_adi, secili_sarki)
        print(f"Başarılı: '{secili_sarki}' şarkısı '{playlist_adi}' listesine eklendi!")
        QMessageBox.information(self, "Bilgi", "Şarkı listeye eklendi.")


    def playlist_icerigini_goster(self):
        secili_playlist = self.listWidget_2.currentItem().text()
        veri = self.db.playlist_icerigini_getir(secili_playlist) 
        if veri and "sarkilar" in veri:
            sarki_listesi = veri["sarkilar"]
            mesaj = "\n".join(sarki_listesi)
            if not mesaj:
                mesaj = "Bu liste henüz boş."
            QMessageBox.information(self, f"{secili_playlist} İçeriği", mesaj)


    def secili_playlisti_sil(self):
        secili_oge = self.listWidget_2.currentItem()
        if secili_oge:
            playlist_adi = secili_oge.text()
            cevap = QMessageBox.question(
                self, 
                "Playlist Sil", 
                f"'{playlist_adi}' listesini ve içindeki her şeyi silmek istiyor musun?", 
                QMessageBox.Yes | QMessageBox.No
            )   
            if cevap == QMessageBox.Yes: 
                self.db.playlist_sil(playlist_adi)
                satir = self.listWidget_2.row(secili_oge)
                self.listWidget_2.takeItem(satir)
                print(f"{playlist_adi} başariyla silindi.")
        else:
            QMessageBox.warning(self, "Uyari", "Lütfen silinecek bir playlist seçin!")
