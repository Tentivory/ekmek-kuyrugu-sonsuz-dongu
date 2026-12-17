#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ekmek Kuyruğu Sonsuz Döngü
Dünyanın en ciddi gereksiz scripti.
"""

import random
import time
import sys

sikayetler = [
    "Ekmek bitti kardeşim, yarın gel.",
    "Ben buradayım 15 yıldır, sıran gelmedi mi hala?",
    "Fırıncı amca çay içmeye gitti, 2 saat sonra gelir.",
    "Abartma be, herkes bekliyor.",
    "Sabah 5'te geldim, hala sıra 847.",
    "Ekmek var ama sadece akrabalarına.",
    "Kuyruk o kadar uzun ki arka tarafta yeni mahalle kuruldu.",
    "Birisi 'sıra bende' diye bağırdı, kimse inanmadı.",
    "Hava soğuk, ekmek sıcak, adalet yok.",
    "Bu kuyrukta doğan çocuklar artık üniversiteye gidiyor."
]

def sonsuz_kuyruk():
    print("🍞 EKMEK KUYRUĞUNA HOŞ GELDİNİZ!")
    print("Sıranız: 999999")
    print("Lütfen bekleyin... (sonsuz süre)")
    print("-" * 50)
    
    sira = 999999
    while True:
        print(f"\nSıranız: {sira}")
        print(random.choice(sikayetler))
        print("... bekleniyor ...")
        time.sleep(random.uniform(1.5, 3.5))
        
        # Ara sıra sıra azalır gibi yapar ama asla bitmez
        if random.random() < 0.1:
            sira -= random.randint(1, 5)
            if sira < 1000:
                sira = 999999  # reset, asla bitmesin
                print("\n⚠️  Biri sırayı çaldı! Sıranız başa döndü!")
        
        # Ctrl+C'yi engellemek için (ciddi ciddi)
        try:
            pass
        except KeyboardInterrupt:
            print("\n\nKuyruktan çıkamazsınız! Sıranız var!")
            continue

if __name__ == "__main__":
    try:
        sonsuz_kuyruk()
    except KeyboardInterrupt:
        print("\n\nTamam tamam, çıktın. Ama yarın yine kuyrukta görüşürüz.")
        sys.exit(0)
