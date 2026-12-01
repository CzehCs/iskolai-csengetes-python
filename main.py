import random
import time
import tkinter as tk

from cs_csengo import cs_kovetkezo_csenges


class CSCsengoApp:
    def __init__(self, root):
        root.title("Iskolai csengetés")
        root.minsize(420, 220)

        keret = tk.Frame(root, padx=20, pady=20)
        keret.pack(fill="both", expand=True)

        tk.Label(keret, text="Add meg az időpontot, például 08:15.").pack()

        self.ido_mezo = tk.Entry(keret, width=12, justify="center")
        self.ido_mezo.pack(pady=8)
        self.ido_mezo.focus_set()

        gombok = tk.Frame(keret)
        gombok.pack(pady=5)

        tk.Button(
            gombok, text="Ellenőrzés", command=self.cs_ellenorzes
        ).pack(side="left", padx=4)
        tk.Button(
            gombok, text="Véletlen példa", command=self.cs_veletlen_pelda
        ).pack(side="left", padx=4)
        tk.Button(
            gombok, text="Aktuális idő", command=self.cs_aktualis_ido
        ).pack(side="left", padx=4)

        self.eredmeny = tk.Label(keret, wraplength=360)
        self.eredmeny.pack(pady=10)

    def cs_ellenorzes(self):
        megadott_ido = self.ido_mezo.get().strip()

        try:
            ido = time.strptime(megadott_ido, "%H:%M")
        except ValueError:
            self.eredmeny.config(text="Érvénytelen időpont. Példa: 08:15")
            return

        csenges = cs_kovetkezo_csenges(ido.tm_hour, ido.tm_min)

        if csenges is None:
            uzenet = "A mintaórarend szerint ma már nincs több csengetés."
        else:
            ora, perc, hatralevo_perc = csenges
            if hatralevo_perc == 0:
                uzenet = "Most van csengetés."
            else:
                uzenet = (
                    f"Következő csengetés: {ora:02d}:{perc:02d}. "
                    f"Hátralévő idő: {hatralevo_perc} perc."
                )

        self.eredmeny.config(text=uzenet)

    def cs_veletlen_pelda(self):
        pelda = random.choice(("07:55", "08:00", "08:20", "11:00", "25:10"))
        self.cs_idopont_beirasa(pelda)

    def cs_aktualis_ido(self):
        aktualis_ido = time.strftime("%H:%M", time.localtime())
        self.cs_idopont_beirasa(aktualis_ido)

    def cs_idopont_beirasa(self, idopont):
        self.ido_mezo.delete(0, tk.END)
        self.ido_mezo.insert(0, idopont)
        self.eredmeny.config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    app = CSCsengoApp(root)
    root.mainloop()