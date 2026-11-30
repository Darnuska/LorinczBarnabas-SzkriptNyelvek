import csv
import os
import random
import statistics
import time
import tkinter as tk
from datetime import datetime
from tkinter import messagebox


def LB_varakozasi_ido():
    return random.randint(2000, 5000)


def LB_eltelt_ido(kezdet, veg):
    return (veg - kezdet) * 1000


def LB_osszegzes(eredmenyek):
    if not eredmenyek:
        return "Még nincs érvényes mérés."
    atlag = statistics.mean(eredmenyek)
    median = statistics.median(eredmenyek)
    szoras = statistics.stdev(eredmenyek) if len(eredmenyek) > 1 else 0

    return (
        f"Legjobb: {min(eredmenyek):.0f} ms   |   Átlag: {atlag:.0f} ms\n"
        f"Medián: {median:.0f} ms   |   Szórás: {szoras:.0f} ms"
    )


class LB_ReakcioMero:

    def __init__(self, root):
        self.root = root
        self.eredmenyek = []
        self.allapot = "pihen"
        self.kezdet = 0
        self.idozito = None
        self.meresek_szama = 5
        mappa = os.path.dirname(os.path.abspath(__file__))
        self.fajlnev = os.path.join(mappa, "LB_eredmenyek.csv")


        self.root.title("LB --- Reakcióidő-mérő")
        self.root.geometry("620x640")
        self.root.minsize(620, 640)
        self.root.config(bg="#f1f5f9")
        self.root.protocol("WM_DELETE_WINDOW", self.LB_bezaras)
        self.LB_felulet()

    def LB_felulet(self):
        cim = tk.Label(
            self.root, text="LB --- Reakcióidő-mérő",
            font=("Arial", 22, "bold"), bg="#f1f5f9", fg="#0f172a"
        )
        cim.pack(pady=(20, 8))

        utmutato = tk.Label(
            self.root,
            text="Indítsa el a mérést, majd várjon a zöld jelzésre!\n"
                 "Amint megjelenik, kattintson a nagy mezőre.",
            font=("Arial", 12), bg="#f1f5f9", fg="#334155"
        )
        utmutato.pack(pady=(0, 12))

        self.haladas = tk.Label(
            self.root, text="Érvényes mérések: 0 / 5",
            font=("Arial", 12, "bold"), bg="#f1f5f9"
        )
        self.haladas.pack(pady=5)

        self.mezo = tk.Button(
            self.root, text="Készen áll?", command=self.LB_kattintas,
            font=("Arial", 20, "bold"), height=5, bg="#cbd5e1",
            fg="#0f172a", disabledforeground="#334155", state="disabled"
        )
        self.mezo.pack(fill="x", padx=28, pady=10)

        self.uzenet = tk.Label(
            self.root, text="Öt érvényes mérésre van szükség összesítéshez.",
            font=("Arial", 11), bg="#f1f5f9", fg="#334155"
        )
        self.uzenet.pack(pady=5)

        gombok = tk.Frame(self.root, bg="#f1f5f9")
        gombok.pack(pady=8)

        self.inditas_gomb = tk.Button(
            gombok, text="Mérés indítása", command=self.LB_inditas,
            font=("Arial", 11), width=20, pady=6
        )
        self.inditas_gomb.pack(side="left", padx=5)

        uj_sorozat_gomb = tk.Button(
            gombok, text="Új sorozat", command=self.LB_uj_sorozat,
            font=("Arial", 11), width=15, pady=6
        )
        uj_sorozat_gomb.pack(side="left", padx=5)

        self.lista = tk.Label(
            self.root, text="Mérési eredmények: -0-", font=("Arial", 11),
            bg="#f1f5f9", fg="#334155"
        )
        self.lista.pack(padx=20, pady=12)

        self.statisztika = tk.Label(
            self.root, text=LB_osszegzes(self.eredmenyek),
            font=("Arial", 12), bg="#f1f5f9", fg="#0f172a"
        )
        self.statisztika.pack(pady=5)

    def LB_inditas(self):
        if self.allapot != "pihen" or len(self.eredmenyek) >= self.meresek_szama:
            return

        self.allapot = "varakozik"
        self.inditas_gomb.config(state="disabled")
        self.mezo.config(
            text="Várjon a zöldre!", bg="#fca5a5",
            activebackground="#fca5a5", state="normal"
        )
        self.uzenet.config(text="Még ne kattintson!")
        self.idozito = self.root.after(LB_varakozasi_ido(), self.LB_zold_jelzes)

    def LB_zold_jelzes(self):
        self.idozito = None
        if self.allapot != "varakozik":
            return
        self.mezo.config(
            text="MOST!", bg="#86efac", activebackground="#86efac"
        )
        self.uzenet.config(text="Kattintson a zöld mezőre!")
        self.root.update_idletasks()
        self.kezdet = time.perf_counter()
        self.allapot = "meres"

    def LB_kattintas(self):
        veg = time.perf_counter()
        if self.allapot == "varakozik":
            self.LB_idozito_torles()
            self.allapot = "pihen"
            self.mezo.config(text="Túl korán!", bg="#fde68a", state="disabled")
            self.uzenet.config(text="Ez nem számít bele az öt mérésbe. Próbálja újra!")
            self.inditas_gomb.config(text="Újrapróbálás", state="normal")
        elif self.allapot == "meres":
            eredmeny = LB_eltelt_ido(self.kezdet, veg)
            self.eredmenyek.append(eredmeny)
            self.allapot = "pihen"
            self.mezo.config(text=f"{eredmeny:.0f} ms", bg="#cbd5e1", state="disabled")
            self.LB_eredmenyek_frissitese()

            if len(self.eredmenyek) == self.meresek_szama:
                self.uzenet.config(text="Kész az öt mérés! Az Új sorozat gombbal kezdhet újra.")
                self.inditas_gomb.config(text="Sorozat kész", state="disabled")
                self.LB_mentes()
            else:
                self.uzenet.config(text="Sikeres mérés! Ha készen áll, indítsa a következőt.")
                self.inditas_gomb.config(text="Következő mérés", state="normal")

    def LB_eredmenyek_frissitese(self):
        self.haladas.config(text=f"Érvényes mérések: {len(self.eredmenyek)} / 5")
        szoveg = ""
        for ido in self.eredmenyek:
            if szoveg != "":
                szoveg += "  ---  "
            szoveg += f"{ido:.0f} ms"
        if szoveg == "":
            szoveg = "-0-"
        self.lista.config(text="Mérési eredmények: " + szoveg)
        self.statisztika.config(text=LB_osszegzes(self.eredmenyek))

    def LB_mentes(self):
        fejlec_kell = not os.path.exists(self.fajlnev) or os.path.getsize(self.fajlnev) == 0
        sor = [datetime.now().strftime("%Y.%m.%d %H:%M")]
        for ido in self.eredmenyek:
            sor.append(round(ido))
        sor.append(round(statistics.mean(self.eredmenyek)))
        sor.append(round(min(self.eredmenyek)))

        try:
            with open(self.fajlnev, "a", newline="", encoding="utf-8-sig") as fajl:
                iro = csv.writer(fajl, delimiter=";")
                if fejlec_kell:
                    iro.writerow(["Dátum", "1.", "2.", "3.", "4.", "5.", "Átlag", "Legjobb"])
                iro.writerow(sor)
        except Exception as e:
            messagebox.showerror("Mentési hiba", f"Nem sikerült menteni!\n{e}")
        else:
            messagebox.showinfo("Mentés", f"Az eredmények mentve:\n{self.fajlnev}")

    def LB_idozito_torles(self):
        if self.idozito is not None:
            self.root.after_cancel(self.idozito)
            self.idozito = None

    def LB_uj_sorozat(self):
        self.LB_idozito_torles()
        self.eredmenyek.clear()
        self.allapot = "pihen"
        self.mezo.config(text="Készen áll?", bg="#cbd5e1", state="disabled")
        self.inditas_gomb.config(text="Mérés indítása", state="normal")
        self.uzenet.config(text="Öt érvényes mérésre van szükség összesítéshez.")
        self.LB_eredmenyek_frissitese()

    def LB_bezaras(self):
        self.LB_idozito_torles()
        self.root.destroy()
