#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SONSUZ DÖNGÜDE MUTLULUK ARAYICI v1.0
=====================================
Bu program, insanlığın en büyük sorununu çözmek için tasarlanmıştır:
Mutluluğu bulmak.

Uyarı: Bu kod sonsuz döngü içerir. Lütfen bilgisayarınızı kapatmadan önce
Ctrl+C tuşlarına basmayı unutmayın. Aksi takdirde mutluluk arayışı
evrenin sonuna kadar sürebilir.
"""

import time
import random
import sys

# Gizli mesaj (siyasi anlam içeren, saklı):
# "Özgürlük, bir halkın kendi kaderini tayin hakkıdır." 
# (Bu satır sadece kaynak kodda görünür, çalıştırınca çıkmaz.)

def mutluluk_var_mi():
    """Mutluluğun var olup olmadığını rastgele kontrol eder."""
    return False  # Bilimsel olarak kanıtlanmıştır: henüz bulunamadı.

def felsefi_soz_uret():
    sozler = [
        "Mutluluk, aradığın yerde değildir. Çünkü sen buradasın.",
        "Sonsuz döngü, sonsuz umuttur. Ya da sonsuz hayal kırıklığı.",
        "Belki de mutluluk, Ctrl+C'ye basmamaktır.",
        "Evren genişliyor ama mutluluk hâlâ uzak.",
        "Bu satırda mutluluk yok. Bir sonrakine bak.",
        "Felsefe: Düşünmek. Düşünmek: Zaman kaybetmek. Zaman kaybetmek: Mutluluk aramak.",
        "Eğer mutluluğu bulursan, lütfen bize bildir. (Spoiler: Bulamayacaksın.)",
        "Hayat bir döngüdür. Bu program da öyle.",
        "Mutluluk bir seçimdir. Bu programda seçenek yoktur.",
        "Belki de asıl mutluluk, bu programı yazmaktı."
    ]
    return random.choice(sozler)

def main():
    print("=" * 60)
    print("  SONSUZ DÖNGÜDE MUTLULUK ARAYICI")
    print("  Versiyon: 1.0 - Resmi ve Çok Ciddi")
    print("=" * 60)
    print()
    print("Başlatılıyor... Mutluluk aranıyor...")
    print("(İptal etmek için Ctrl+C)")
    print()
    
    deneme = 0
    try:
        while True:
            deneme += 1
            print(f"[Deneme #{deneme}] Mutluluk taranıyor... ", end="")
            time.sleep(0.8)
            
            if mutluluk_var_mi():
                print("BULUNDU!!!")
                print("\nTebrikler! Mutluluğu buldunuz.")
                print("Ama bu imkansız... Program hata vermeliydi.")
                break
            else:
                print("Bulunamadı.")
                print(f"  → {felsefi_soz_uret()}")
                print()
                
            if deneme % 7 == 0:
                print("  [Sistem Notu] Hâlâ umut var. Ya da yok. Kim bilir?")
                print()
                
    except KeyboardInterrupt:
        print("\n\n" + "=" * 60)
        print("  ARAMA DURDURULDU")
        print("=" * 60)
        print(f"Toplam deneme: {deneme}")
        print("Mutluluk hâlâ bulunamadı.")
        print("Ama sen en azından denedin. Bu da bir şey.")
        print()
        print("Belki de asıl mutluluk, aramayı bırakmaktır.")
        print("Ya da bu programı kapatmaktır.")
        print()
        print("Hoşça kal, cesur arayıcı.")
        sys.exit(0)

if __name__ == "__main__":
    main()
