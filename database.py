import pymongo
class MuzikVeritabani:
    def __init__(self):
        self.myclient = pymongo.MongoClient("mongodb://localhost:27017/")
        self.mydb=self.myclient["MuzikCalarDB"]
        self.sarkilar=self.mydb["sarkilar"]
        self.playlists=self.mydb["Playlists"]


    def sarkiekle(self, sarki_verisi):
        return self.sarkilar.insert_one(sarki_verisi)
    
    def tum_sarkilari_getir(self):
        return list(self.sarkilar.find())
    
    def sarki_sil(self,sarki_adi):
        self.sarkilar.delete_one({"ad":sarki_adi})

    def sarki_ara(self,aranan_kelime):
        sorgu = { "ad": { "$regex": aranan_kelime, "$options": "i" } }
        return list(self.sarkilar.find(sorgu))
    
    def playlist_olustur(self,playlist_adi):
        yeni_liste = {
            "ad": playlist_adi,
            "sarkilar": [],   
            "olusturulma_tarihi": "2025" 
        }
        return self.playlists.insert_one(yeni_liste)
    
    def playlist_getir(self):
        return list(self.playlists.find())
    
    def playliste_sarki_ekle(self, playlist_adi, sarki_adi):
       
        self.playlists.update_one(
            {"ad": playlist_adi},
            {"$push": {"sarkilar": sarki_adi}}
        )

    def playlist_icerigini_getir(self, playlist_adi):
        return self.playlists.find_one({"ad": playlist_adi})
    
    
    def playlist_sil(self,playlist_adi):
        self.playlists.delete_one({"ad":playlist_adi})


