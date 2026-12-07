with open("dataset/deneme.txt", "r", encoding="utf-8") as file, \
     open("kısaltmalı cümleler çıktı.txt", "a", encoding="utf-8") as output:

    for satır in file:
        satır = satır.strip()

        # Yan yana iki büyük harf var mı kontrolü
        if any(satır[i].isupper() and satır[i+1].isupper() for i in range(len(satır)-1)):
            output.write(satır + "\n")
