import json
import sys
from pathlib import Path
import Module.input as vld
from helper.waktu import time
from helper.kolom import pilih_k, pilih_ubah, dict_

file_dir =Path(
    "/storage/emulated/0/proyek data kajatan/Service"
)

sys.path.insert(0, str(file_dir))
from Service.kelas import Ini
from Service.service import Ssimpan
from Service.database import Data

format_wkt ="%H-%M %d %m %Y %A"

class Simpan:
   def __init__(self):
       self.data_base =Ssimpan.load()
     
   def tambah(self,data):
       self.data_base.append(data)
             
   def veref_(self,username: str) -> bool:
       if len(self.data_base) ==0:
          print("data masih kosong")
          return
       for u in self.data_base:
           if u.status and u.nama ==username:
              return True
    
       print("data tidak di temukan")
       return False
      
     
   def isi(self,nama: str,alamat: str,waktu: str) -> None:
       usr =Ini(nama,alamat,waktu)
       self.tambah(usr)
       acept= Ssimpan.simpan_dta(self.data_base)
       if acept:
          print("data berhasil di simpan")
      

def pesan(nilai):
    if nilai == 0:
       print("selamat datang di program python saya ;)")

def collom(value):
    if value ==0:
       pilih_k()

sb =Simpan()
if __name__=="__main__":
   data_s =Data()
   nilai_pesan = 0
   while True:
      pesan(nilai_pesan)
      collom(nilai_pesan)
      pilih_ =vld.pilih()
      if pilih_ ==1:
         nama_ =vld.pertanyaan_1()
         alamat_ =vld.pertanyaan_2()
         beras_ =vld.pertanyaan_4()
         gula_ =vld.pertanyaan_3()
         uang_ =vld.pertanyaan_5()
         dll_ =vld.pertanyaan_6()
         his_time =time(format_wkt)
         data_s.tambah(nama_,alamat_,beras_,gula_,uang_,dll_)
         sb.isi(nama_,alamat_,his_time)
         nilai_pesan += 1
        
      elif pilih_ ==2:
          data_s.tampil()
          nilai_pesan += 1
     
      elif pilih_ ==3:
           data_s.tutup()
           print("keluar dari program")
           nilai_pesan += 1
           break
      elif pilih_ ==4:
           name_ =vld.pertanyaan_1()
           nilai_pesan += 1
           if not sb.veref_(name_):
              continue
           else:
              pilih_ubah()
              condisi =vld.pilih_2()
              dict_s =dict_()
              if condisi in dict_s:
                 isi_attr =dict_s[condisi]
                 nilai_news =vld.pertanyaan_7()
                 data_s.update(name_,isi_attr,nilai_news)
              else:
                 print(f"{condisi} tidak ada terdafdar dalam data")
      elif pilih_ ==5:
               delete_ =vld.pertanyaan_8()
               data_s.delete(delete_)
               nilai_pesan += 1
      elif pilih_ ==6:
           user_name =vld.pertanyaan_1()
           data_s.luru(user_name)
           nilai_pesan += 1
           
             
         