#bankamatik uyg

hesapA = {
    'ad' : 'Merve Dgrmn',
    'hesapNo' : '12121212',
    'bakiye' : 3000,
    'ekHesap' : 2000
    }

hesapB = {
    'ad' : 'Akif Dgrmn',
    'hesapNo' : '3434343',
    'bakiye' : 2000,
    'ekHesap' : 1000

}

def paraCek (hesap, miktar):
     print(f"Merhaba! {hesap['ad']}")
     if(hesap['bakiye'] >= miktar ):
         hesap['bakiye'] -= miktar
         print(f"paranizi alabilirsiniz {hesap['bakiye']}")
         bakiyeSorgula(hesap)
     else :
         toplam = hesap['bakiye'] + hesap['ekHesap']
         if toplam >= miktar:
           ekHesapKullanimi = input("ek hesap kullanilsin mi? (e/h) ")
           if ekHesapKullanimi == "e":
               ekHesapKullanilacakMiktar = miktar - hesap['bakiye']
               hesap['bakiye'] = 0
               hesap['ekHesap' ] -= ekHesapKullanilacakMiktar
               print(f"paranizi alabilirsiniz!")

           else:
               print(f"{hesap['hesapNo']} nolu hesabinizda {hesap['bakiye']} bulunmaktadir. ")

         else:
            print(f"Uzgunuz bakiye yetersiz!")

def bakiyeSorgula(hesap):
    print(f"{hesap['hesapNo']} nolu hesabinizda {hesap['bakiye']} TL bulunmaktadir. Ek hesap limitiniz ise {hesap['ekHesap']} TL dir ")


paraCek(hesapA, 3000)
bakiyeSorgula(hesapA)
print(f"**********************")
paraCek(hesapA, 2000)
bakiyeSorgula(hesapA)