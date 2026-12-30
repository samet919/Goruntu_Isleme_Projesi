import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
import base64
import os
fotograf = None
orijinal = None
sonuc = None
goruntu = None
pencere = tk.Tk()
pencere.title("Akıllı Görüntü İşleme ve Filtreleme Sistemi")
pencere.geometry("1100x750")
pencere.configure(bg="#202431")
baslik = tk.Label(
    pencere,
    text="GÖRÜNTÜ İŞLEME UYGULAMASI",
    font=("Arial", 20, "bold"),
    bg="#202431",
    fg="white"
)
baslik.pack(pady=15)
ana = tk.Frame(pencere, bg="#202431")
ana.pack(fill="both", expand=True, padx=20, pady=10)
sol = tk.Frame(ana, bg="#303849", width=250)
sol.pack(side="left", fill="y", padx=10)
sag = tk.Frame(ana, bg="#171c27")
sag.pack(side="right", fill="both", expand=True)
etiket = tk.Label(
    sag,
    text="Fotoğrafınızı seçerek başlayın",
    bg="#171c27",
    fg="white",
    font=("Arial", 14)
)
etiket.pack(pady=10)
alan = tk.Label(sag, bg="#171c27")
alan.pack(fill="both", expand=True, padx=10, pady=10)
def goster(resim):
    global goruntu, sonuc
    sonuc = resim.copy()
    yukseklik, genislik = resim.shape[:2]
    alan.update_idletasks()
    max_genislik = max(alan.winfo_width(), 400)
    max_yukseklik = max(alan.winfo_height(), 350)
    oran = min(
        max_genislik / genislik,
        max_yukseklik / yukseklik,
        1
    )
    boyut = cv2.resize(
        resim,
        (int(genislik * oran), int(yukseklik * oran))
    )
    if len(boyut.shape) == 2:
        rgb = cv2.cvtColor(boyut, cv2.COLOR_GRAY2RGB)
    else:
        rgb = cv2.cvtColor(boyut, cv2.COLOR_BGR2RGB)
    _, veri = cv2.imencode(
        ".png",
        cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    )
    goruntu = tk.PhotoImage(
        data=base64.b64encode(veri).decode("ascii")
    )
    alan.configure(image=goruntu)
    alan.image = goruntu
def fotograf_sec():
    global fotograf, orijinal
    yol = filedialog.askopenfilename(
        filetypes=[("Resim Dosyalari", "*.jpg *.jpeg *.png")]
    )
    if yol:
        fotograf = cv2.imdecode(
            np.fromfile(yol, dtype=np.uint8),
            cv2.IMREAD_COLOR
        )
        if fotograf is None:
            messagebox.showerror("Hata", "Fotoğraf açılamadı.")
            return
        orijinal = fotograf.copy()
        yukseklik, genislik = fotograf.shape[:2]
        messagebox.showinfo(
            "Fotoğraf Boyutları",
            f"Genişlik: {genislik} piksel\nYükseklik: {yukseklik} piksel"
        )
        parlaklik.set(0)
        kontrast.set(10)
        goster(fotograf)
        etiket.config(text="Orijinal Fotoğraf")
def orijinale_don():
    if orijinal is not None:
        goster(orijinal)
        etiket.config(text="Orijinal Fotoğraf")
def siyah_beyaz():
    if fotograf is not None:
        gri = cv2.cvtColor(fotograf, cv2.COLOR_BGR2GRAY)
        goster(gri)
        etiket.config(text="Siyah Beyaz Fotoğraf")
def bulaniklastir():
    if fotograf is not None:
        bulanik = cv2.GaussianBlur(fotograf, (15, 15), 0)
        goster(bulanik)
        etiket.config(text="Bulanık Fotoğraf")
def kenar_algila():
    if fotograf is not None:
        gri = cv2.cvtColor(fotograf, cv2.COLOR_BGR2GRAY)
        kenarlar = cv2.Canny(gri, 100, 200)
        goster(kenarlar)
        etiket.config(text="Kenar Algılama")
def ayarlari_uygula(deger=None):
    if fotograf is not None:
        alpha = kontrast.get() / 10
        beta = parlaklik.get()
        duzenlenmis = cv2.convertScaleAbs(
            fotograf,
            alpha=alpha,
            beta=beta
        )
        goster(duzenlenmis)
        etiket.config(text="Parlaklık ve Kontrast Ayarı")
def saga_dondur():
    global fotograf
    if fotograf is not None:
        fotograf = cv2.rotate(
            fotograf,
            cv2.ROTATE_90_CLOCKWISE
        )
        goster(fotograf)
        etiket.config(text="Fotoğraf Sağa Döndürüldü")
def sola_dondur():
    global fotograf
    if fotograf is not None:
        fotograf = cv2.rotate(
            fotograf,
            cv2.ROTATE_90_COUNTERCLOCKWISE
        )
        goster(fotograf)
        etiket.config(text="Fotoğraf Sola Döndürüldü")
def kirp():
    global fotograf
    if fotograf is None:
        return
    messagebox.showinfo(
        "Fotoğraf Kırpma",
        "Açılan pencerede kırpmak istediğiniz alanı fareyle seçin. ENTER tuşuna basarak onaylayın."
    )
    alan_sec = cv2.selectROI(
        "Kirpmak Istediginiz Alani Secin",
        fotograf,
        False
    )
    x, y, w, h = alan_sec
    cv2.destroyWindow("Kirpmak Istediginiz Alani Secin")
    if w > 0 and h > 0:
        fotograf = fotograf[y:y+h, x:x+w].copy()
        goster(fotograf)
        etiket.config(text="Kırpılmış Fotoğraf")
def kaydet():
    if sonuc is None:
        messagebox.showwarning(
            "Uyarı",
            "Önce bir fotoğraf seçin."
        )
        return
    yol = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png")]
    )
    if yol:
        uzanti = os.path.splitext(yol)[1]
        basarili, veri = cv2.imencode(uzanti, sonuc)
        if basarili:
            veri.tofile(yol)
            messagebox.showinfo(
                "Başarılı",
                "Fotoğraf başarıyla kaydedildi!"
            )
def buton_olustur(yazi, komut):
    return tk.Button(
        sol,
        text=yazi,
        command=komut,
        font=("Arial", 10, "bold"),
        bg="#465875",
        fg="white",
        activebackground="#607da8",
        activeforeground="white",
        relief="flat",
        width=23,
        pady=7
    )
butonlar = [
    ("Fotoğraf Seç", fotograf_sec),
    ("Orijinal Fotoğraf", orijinale_don),
    ("Siyah Beyaz", siyah_beyaz),
    ("Bulanıklaştır", bulaniklastir),
    ("Kenar Algılama", kenar_algila),
    ("Sağa Döndür", saga_dondur),
    ("Sola Döndür", sola_dondur),
    ("Fotoğrafı Kırp", kirp)
]
for yazi, komut in butonlar:
    buton_olustur(yazi, komut).pack(pady=4, padx=10)
tk.Label(
    sol,
    text="PARLAKLIK",
    bg="#303849",
    fg="white",
    font=("Arial", 10, "bold")
).pack(pady=(10, 0))
parlaklik = tk.Scale(
    sol,
    from_=-100,
    to=100,
    orient="horizontal",
    command=ayarlari_uygula,
    bg="#303849",
    fg="white",
    highlightthickness=0,
    troughcolor="#607da8"
)
parlaklik.set(0)
parlaklik.pack(padx=10)
tk.Label(
    sol,
    text="KONTRAST",
    bg="#303849",
    fg="white",
    font=("Arial", 10, "bold")
).pack(pady=(5, 0))
kontrast = tk.Scale(
    sol,
    from_=1,
    to=30,
    orient="horizontal",
    command=ayarlari_uygula,
    bg="#303849",
    fg="white",
    highlightthickness=0,
    troughcolor="#607da8"
)
kontrast.set(10)
kontrast.pack(padx=10)
buton_olustur("Fotoğrafı Kaydet", kaydet).pack(pady=12)
pencere.mainloop()