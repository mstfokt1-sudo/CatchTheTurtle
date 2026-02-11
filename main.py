import turtle
import random
import os


# --- Mac Ses Fonksiyonları ---
def ses_cal(durum):
    if durum == "tik":
        os.system("afplay /System/Library/Sounds/Ping.aiff &")
    elif durum == "kazandin":
        os.system("say 'Tebrikler' &")
        os.system("afplay /System/Library/Sounds/Glass.aiff &")
    elif durum == "kaybettin":
        os.system("say 'Eyvah' &")
        os.system("afplay /System/Library/Sounds/Basso.aiff &")
    elif durum == "basla":
        os.system("afplay /System/Library/Sounds/Tink.aiff &")


# --- Değişkenler ---
skor = 0
sure = 20
en_yuksek_skor = 0
oyun_aktif = False

# --- Ekran Ayarları ---
pencere = turtle.Screen()
pencere.bgcolor("#f0f0f0")
pencere.setup(600, 600)
pencere.tracer(0)

# --- Objeler ---
yazi = turtle.Turtle()
yazi.hideturtle()
yazi.penup()

hedef = turtle.Turtle()
hedef.shape("turtle")
hedef.color("blue")
hedef.penup()
hedef.hideturtle()


def hedef_tiklandi(x, y):
    global skor
    if oyun_aktif:
        skor += 1
        ses_cal("tik")
        hedef.goto(random.randint(-250, 250), random.randint(-250, 250))


def oyunu_baslat():
    global skor, sure, oyun_aktif
    if not oyun_aktif:
        oyun_aktif = True
        skor = 0
        sure = 20
        hedef.showturtle()
        ses_cal("basla")
        oyun_dongusu()


def oyun_dongusu():
    global sure, en_yuksek_skor, oyun_aktif
    yazi.clear()

    if sure > 0:
        yazi.goto(0, 260)
        yazi.write(f"Süre: {sure}  Skor: {skor}", align="center", font=("Verdana", 20, "bold"))
        sure -= 1
        # Hedefin her saniye yer değiştirmesi (opsiyonel, zorluk katar)
        if skor > 0:  # İlk tıklamadan sonra kaçmaya başlasın
            hedef.goto(random.randint(-250, 250), random.randint(-250, 250))
        pencere.ontimer(oyun_dongusu, 1000)
    else:
        oyun_aktif = False
        hedef.hideturtle()
        yazi.goto(0, 0)

        if skor > en_yuksek_skor:
            en_yuksek_skor = skor
            yazi.write(f"YENİ REKOR: {skor}\nTekrar için SPACE'e bas!", align="center", font=("Verdana", 25, "bold"))
            ses_cal("kazandin")
        else:
            yazi.write(f"Süre Doldu! Skor: {skor}\nTekrar için SPACE'e bas!", align="center",
                       font=("Verdana", 25, "bold"))
            ses_cal("kaybettin")


# --- Başlangıç Ekranı ---
def baslangic_ekrani():
    yazi.clear()
    yazi.goto(0, 0)
    yazi.write("BAŞLAMAK İÇİN SPACE TUŞUNA BAS", align="center", font=("Verdana", 20, "bold"))


# --- Dinleyiciler ---
pencere.listen()
pencere.onkey(oyunu_baslat, "space")
hedef.onclick(hedef_tiklandi)

baslangic_ekrani()

while True:
    pencere.update()