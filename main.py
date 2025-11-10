#1
def cafe_1(ism):
    print("Assalomu Alaykum xushkelibsz")
    def cafe_1(name):
        print(f"Hurmalti {name} lashara yaxshilab ovqatni tiqing!")
    cafe_1(ism)
    print("Tolov haqida unitmang! Sizdan 5000$ bo'ldi.")
cafe_1("haridor")
#2
uchburchak_yuzasi = lambda a, b: 0.5 * a * b
natija = uchburchak_yuzasi(4, 6)
print(natija)
#3
sonlar = [-8, 9, -5, 1, 0, -4, 2]
manfiy_son = list(filter(lambda x: x >= 0, sonlar))
print(manfiy_son)
#4
sozlar = ['hello', 'lashara', 'begi']
katta_sozlik = list(map(lambda z: z.upper(), sozlar))
print(katta_sozlik)
#5
matnlar = ["Ali","Otabek","Aziz","Islom", "Begi"]
tartiblangan = sorted(matnlar,key=lambda x: len(x))
print(tartiblangan) 