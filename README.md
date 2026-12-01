Iskolai csengetés ellenőrző

neptun kód:HVE6QQ
Czéh Csaba Károly

- A feladat leírása

A grafikus Python-program egy beépített mintaórarend alapján megkeresi a következő iskolai csengetést. A felhasználó óra és perc formátumban ad meg egy időpontot, például `07:55`. A program kijelzi a következő csengetés időpontját és a hátralévő percek számát. Külön üzenetet ad, ha éppen csengetés van, ha aznap már nincs több csengetés a mintaórarendben, vagy ha a bevitel érvénytelen.

- Használat


 'Ellenőrzés' <gomb>  - Ellenőrzi a megadott időpontot, és megjeleníti az eredményt.
 'Véletlen példa' <gomb> -  Egy előre megadott próbaidőponttal tölti ki a beviteli mezőt.
 'Aktuális idő' <gomb>  - A számítógép helyi idejével tölti ki a beviteli mezőt.

Például `07:55` megadása után az 'Ellenőrzés' gomb a `08:00`-s csengetést mutatja, 5 perc hátralévő idővel.

- Modulok és használt függvények

 `random`  Tanult modul  A `choice()` kiválaszt egy próbaidőpontot.

 `time`  Bemutatandó modul  A `strptime()` feldolgozza a bevitt időpontot.
                            A `localtime()` lekéri a számítógép helyi idejét.
                            A `strftime()` óra és perc formátumú szöveggé alakítja az időt.

 `tkinter`  Grafikus modul  A `Tk()`, `Frame()`, `Label()`, `Entry()` és `Button()` létrehozza az ablakot és a vezérlőket.
                            A `mainloop()` kezeli a felület eseményeit.

 `cs_csengo`  Saját modul  A `CSENGESI_IDOPONTOK` tárolja a mintaórarendet. A `cs_kovetkezo_csenges(ora, perc)` megkeresi az első csengetést a megadott időpontban vagy utána. Visszaadja a csengetés óráját, percét és a hátralévő perceket. Ha nincs több csengetés, a visszatérési érték `None`. |

- Saját osztály és eseménykezelés

A `main.py` fájlban található `CSCsengoApp` osztály létrehozza az ablak tartalmát, és a gombokhoz rendeli az eseménykezelő metódusokat.

 `__init__()` - Létrehozza a felületet és hozzárendeli a gombokhoz a műveleteket.
 `cs_ellenorzes()` - Feldolgozza a mező tartalmát, meghívja a keresőfüggvényt és kiírja az eredményt.
 `cs_veletlen_pelda()` - Kiválaszt és beír egy próbaidőpontot.
 `cs_aktualis_ido()` - Lekéri, formázza és beírja az aktuális helyi időt.
 `cs_idopont_beirasa()` - Lecseréli a beviteli mező tartalmát és törli a korábbi eredményt.
