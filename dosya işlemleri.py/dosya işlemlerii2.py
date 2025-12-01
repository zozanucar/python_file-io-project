def takımlar(line):
    line = line.strip()
    if not line:
        return None,None
    liste = line.split(",(")
    if  len(liste)<2:
        print(f"hata yakalandı: ayrıştırma hatası satır atalanıyor: {line}")
        return None,None

    isim=liste[0].strip()
    takım=liste[1].replace(")","")

    return isim, takım


GS=[]
FB=[]
BJK=[]
try:
    with open("futbolcular.txt","r",encoding="utf-8") as file:
        for line in file:
            isim,takım=takımlar(line)
            if isim is None:
                continue
            if takım=="Galatasaray":
                GS.append(isim + "\n")
            elif takım=="Fenerbahçe":
                FB.append(isim + "\n")
            elif takım=="Beşiktaş":
                BJK.append(isim + "\n")
except FileNotFoundError:
    print("kritik hata: 'futbolcular.txt' dosyası bulunamadı.")
    exit()


with open("gs.txt","w",encoding="utf-8") as file1:
        file1.writelines(GS)

with open("fb.txt", "w", encoding="utf-8") as file2:
    file2.writelines(FB)

with open("bjk.txt", "w", encoding="utf-8") as file3:
        file3.writelines(BJK)
