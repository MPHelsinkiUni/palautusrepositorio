from factory import luo_peli

def main():
    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()

        if vastaus.endswith("a"):
            valinta = "a"
        elif vastaus.endswith("b"):
            valinta = "b"
        elif vastaus.endswith("c"):
            valinta = "c"
        else:
            break

        print(
            "Peli loppuu kun pelaaja antaa virheellisen siirron "
            "eli jonkun muun kuin k, p tai s"
        )

        peli = luo_peli(valinta)
        peli.pelaa()


if __name__ == "__main__":
    main()