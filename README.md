# LorinczBarnabas-SzkriptNyelvek
DUE szkript nyelvek projekt
Lőrincz Barnabás-CVBA28

# LB Reakcióidő-mérő

## A feladat leírása

A program egy egyszerű reakcióidő-mérő. A Mérés indítása gomb megnyomása után
a mező piros lesz, majd 2-5 másodperc múlva zöldre vált. Ezután minél
gyorsabban kell rákattintani. Túl korai kattintás esetén nem számít bele a mérésbe.

Öt érvényes mérés után a program kiírja a legjobb időt, az átlagot, a mediánt
és a szórást, az eredményeket pedig elmenti az LB_eredmenyek.csv fájlba.

Ha szeretnénk akkor az Új sorozat gombbal újra lehet kezdeni a mérést.

## Telepítés és indítás

A program futtatásához Python 3 szükséges. Minden felhasznált modul a Python
része, ezért külön semmit nem kell telepíteni.

Az indítás a projekt mappájából a "main.py"-ra kattintva történik.


## A program felépítése

- main.py: indítófájl, létrehozza a root ablakot és az app objektumot
- LB_modul.py: saját modul, a függvényekkel és az osztállyal
- README.md: a program leírása

## Felhasznált modulok és függvények

Tanult modulok:

- tkinter: Tk(), title(), geometry(), minsize(), Label(), Button(), Frame(), config(), pack(), after(), after_cancel(), update_idletasks(), protocol(), destroy(), mainloop()
- tkinter.messagebox: showinfo(), showerror()
- random: randint()
- csv: writer(), writerow()
- os: path.exists(), path.getsize()
- datetime: now(), strftime()

Bemutatandó modul:

- statistics: mean() az átlaghoz, median() a mediánhoz, stdev() a szóráshoz

Kiegészítő modul:

- time: perf_counter() az idő pontos méréséhez

Saját modul:

- LB_modul

## Saját függvények

- LB_varakozasi_ido(): véletlen várakozási időt ad 2000 és 5000 ms között
- LB_eltelt_ido(kezdet, veg): kiszámolja az eltelt időt milliszekundumban
- LB_osszegzes(eredmenyek): elkészíti a statisztikát szövegként

## Saját osztály

LB_ReakcioMero: ez az osztály kezeli a program ablakát és a mérést.

Metódusai:

- LB_felulet(): létrehozza a feliratokat és a gombokat
- LB_inditas(): elindít egy mérést
- LB_zold_jelzes(): zöldre váltja a mezőt és elindítja az időmérést
- LB_kattintas(): kezeli a kattintást
- LB_eredmenyek_frissitese(): frissíti a kiírt eredményeket
- LB_mentes(): elmenti az eredményeket a CSV fájlba
- LB_idozito_torles(): leállítja a várakozást
- LB_uj_sorozat(): új mérési sorozatot kezd
- LB_bezaras(): bezárja a programot

## Eseménykezelés

A gombok a command paraméterrel hívják meg a metódusokat. A zöld jelzést az
after() időzítő indítja el, az ablak bezárását pedig a protocol() kezeli.

## Fájlkezelés

Az eredmények mentése a csv modullal történik, try és except blokkban, így
ha a mentés nem sikerül, a program hibaüzenetet ír ki és tovább működik.

Az eredmények mentése a csv modullal történik, try és except blokkban, így
ha a mentés nem sikerül, a program hibaüzenetet ír ki és tovább működik.
