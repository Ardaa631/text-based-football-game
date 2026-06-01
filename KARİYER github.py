from colorama import init , Fore , Style
init ( )
RESET = Style.RESET_ALL
ad = input("adınızı giriniz: ")
reyting = 55
antrenmanlar = 0
maçsayısı = 0
smaçsayısı = 0
sezon = 0
para = 0
enerji = 100
while True:
    print (Fore.MAGENTA + "SEÇENEKLER")
    print ("dükkan")
    print ("başlat")
    print ("durum")
    print ("antrenma" + RESET)
    yapılcak = input("yapacağın işin aynısını yaz: ")
    if yapılcak == "başlat":
            print (Fore.GREEN + "oyun başladı" + RESET)
            tempo = input("maç temposu ayarlayınız: düşük-orta-yüksek")
            
            if tempo == "düşük":
                if enerji <30:
                    print (Fore.RED + "enerji yetersiz maç başlatılamıyor" + RESET)
                else:
                    para +=5
                    enerji -=30
                    maçsayısı +=1
                    smaçsayısı +=1
                    print ("kötü bir maç geçirdin reytingin aynı kaldı ", reyting)
                
            elif tempo == "orta":
                if enerji <45:
                    print (Fore.RED +"maç başlatılamıyor enerjin yetersiz" + RESET)
                else:
                    para  += 7
                    enerji -=45
                    reyting += 1
                    maçsayısı +=1
                    smaçsayısı +=1
                    if reyting >= 95:
                        reyting = 95
                    print ("1 asist ile ortalama bir maç geçirdiniz reytinginiz: " ,reyting)
                
            elif tempo == "yüksek":
                if enerji <60:
                    print (Fore.RED +"maç yapılamıyor enerjin yetersiz" + RESET)
                else:
                    para += 20
                    enerji -= 60
                    reyting += 3
                    maçsayısı += 1
                    smaçsayısı += 1
                    if reyting >= 95:
                        reyting = 95
                    print ("2 gol 1 asistle takımı taşıdınız reytinginiz:" ,reyting)

            if smaçsayısı <=5: 
                print ("sezonluk maç sayacınız: " ,smaçsayısı)                                                                       
            else:
                sezon +=1
                smaçsayısı -= 5                                                                                                            
                print ("sezonluk maç sayacınız sıfırlandı: yeni sezona geçildi: " , "sezonluk maç sayınız: " ,smaçsayısı, "sezon sayınız: " , sezon)

    elif yapılcak == "durum":
        print (Fore.LIGHTCYAN_EX + "paran: ",para)
        print ("yapılan maç sayısı: ",maçsayısı)
        print ("sezonluk maç sayısı:" ,smaçsayısı)
        print ("yapılan antrenman sayısı: ",antrenmanlar)
        print ("sezon sayısı: ", sezon)
        print ("reytinginiz: ", reyting)
        print (" enerjin: ",enerji)
        print ("adınız: ",ad + RESET)

    elif yapılcak == "antrenman":
        print ("antrenman türleri")
        print ("-kondisyon-mental-taktik-teknik-")
        antrenman = input ("yapacağın antrenmanın lütfen aynısını yazınız: ")
        if enerji <10:
            print ("antrenman yapamazsın yeterli enerji yok")
        else:
            if antrenman == "kondisyon":
                reyting -= 2
                if reyting == 0:
                    reyting = 0
                enerji -= 10
                antrenmanlar =+ 1
                print ("çalışırken geçici sakatlık yaşadınız reytinginiz düştü yeni reyting: ",reyting)                                         

            elif antrenman == "mental":
                reyting -= 2
                if reyting ==0:
                    reyting = 0
                enerji -= 10
                antrenmanlar =+ 1
                print ("mental çalışırken çok zorlandınız reytinginiz düştü yeni reyting: ", reyting)

            elif antrenman == "taktik":
                reyting += 2
                if reyting >= 95:
                    reyting == 95
                enerji -= 10
                antrenmanlar =+ 1
                print ("taktik antrenmanında pozisyon almanız ile hocayı etkilediniz! yeni reytinginiz: ",reyting)

            elif antrenman == "teknik":
                enerji -= 10
                antrenmanlar =+ 1
                print ("90´a attığın frikikle sergen hocanın gözünden düştün ve sana ´onu sadece ben yapabilirim lolipop dedi´ reytinginiz aynı kaldı: ",reyting)
            else:
                print ("yanlış yazdınız lütfen tekrar deneyin")
    elif yapılcak == "dükkan":
        print ("küçük enerji içeceği: +25 enerji -5 para " + Fore.CYAN + "orta enerji içeceği: +55 -10 para"  + RESET + "büyük enerji içeceği: +80 -16 para")
        istek = input("alacağın içeceği seç: ")
        if istek == "küçük enerji içeceği":
            if para >=5:
                para -=5
                enerji +=25
                print (Fore.LIGHTCYAN_EX + "alım başarılı!" + RESET)
                if enerji >= 100:
                    enerji = 100
            else:
                print ("yetersiz bakiye")
        elif istek == "orta enerji içeceği":
            if para >=10:
                para -=10
                enerji +=55
                print (Fore.LIGHTCYAN_EX + "alım başarılı!" + RESET)
                if enerji >=100:
                    enerji =100
            else:
                print ("yetersiz bakiye")   
        elif istek == "büyük enerji içeceği":
            if para >=16:
                para -=16
                enerji +=80
                print (Fore.LIGHTCYAN_EX + "alım başarılı!" + RESET)
                if enerji >= 100:
                    enerji = 100
            else:
                print("yetersiz bakiye")
        else:
            print ("yanlış yazdınız lütfen tekrar deneyiniz")
    else:
        print ("yanlış yazdınız lütfen tekrar deneyiniz.")
