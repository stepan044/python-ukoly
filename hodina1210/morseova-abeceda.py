abeceda = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]
morseovka = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
    "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
]

s_diakritikou = ["Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž"]
bez_diakritiky = ["A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z"]


def odstran_diakritiku(text):
    vysledek = ""
    i = 0
    while i < len(text):
        znak = text[i]
        j = 0
        nalezeno = False
        while j < len(s_diakritikou):
            if znak == s_diakritikou[j]:
                vysledek = vysledek + bez_diakritiky[j]
                nalezeno = True
            j = j + 1
        if not nalezeno:
            vysledek = vysledek + znak
        i = i + 1
    return vysledek


def preloz_znak(hledany_znak):
    i = 0
    while i < len(abeceda):
        if abeceda[i] == hledany_znak:
            return morseovka[i]
        i = i + 1
    return ""


def zakoduj_vetu(veta):
    veta = veta.upper()
    veta = odstran_diakritiku(veta)
    vysledek = ""
    i = 0
    while i < len(veta):
        znak = veta[i]
        if znak == " ":
            vysledek = vysledek + "/"
        else:
            kod = preloz_znak(znak)
            if kod != "":
                vysledek = vysledek + kod + "/"
        i = i + 1
    return vysledek


veta = input("Zadej větu: ")
print(zakoduj_vetu(veta))