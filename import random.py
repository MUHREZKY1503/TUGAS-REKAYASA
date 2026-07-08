import random

# ===================================
# DATABASE KAMUS BAHASA MAKASSAR
# ===================================

kamus = {
    "Kanre": "Makan",
    "Nginung": "Minum",
    "Tinro": "Tidur",
    "Balla": "Rumah",
    "Je'ne": "Air",
    "Api": "Api",
    "Amma": "Ayah",
    "Indo": "Ibu",
    "Ana": "Anak",
    "Lalang": "Jalan"
}

target = "KANRE"

populasi = [
    "KANRA",
    "KANTE",
    "TANRE",
    "KUNRE",
    "KANRE"
]

fitness = []

child1 = ""
child2 = ""

# ===================================
# TAMPILKAN KAMUS
# ===================================

def tampil_kamus():

    print("\n=== KAMUS BAHASA MAKASSAR ===")

    for k,v in kamus.items():
        print(k,"=",v)

# ===================================
# CARI KATA
# ===================================

def cari_kata():

    kata=input("Masukkan kata Bahasa Makassar : ")

    if kata in kamus:
        print("Artinya :",kamus[kata])
    else:
        print("Kata tidak ditemukan")

# ===================================
# TAMPILKAN POPULASI
# ===================================

def tampil_populasi():

    print("\n=== POPULASI ===")

    for i,p in enumerate(populasi):
        print("I"+str(i+1),"=",p)

# ===================================
# FITNESS
# ===================================

def hitung_fitness():

    global fitness

    fitness=[]

    print("\n=== FITNESS ===")

    total=0

    for individu in populasi:

        benar=0

        for i in range(min(len(individu),len(target))):

            if individu[i]==target[i]:
                benar+=1

        nilai=benar/len(target)

        fitness.append(nilai)

        total+=nilai

        print(individu,
              " Huruf Benar =",
              benar,
              " Fitness =",
              round(nilai,2))

    print("\nTotal Fitness =",round(total,2))

# ===================================
# ROULETTE
# ===================================

def roulette():

    if len(fitness)==0:
        print("Hitung fitness terlebih dahulu.")
        return None

    total=sum(fitness)

    if total==0:
        print("Total fitness = 0")
        return None

    peluang=[]
    interval=[]

    kumulatif=0

    print("\n=== SELEKSI ROULETTE ===")

    print("Individu\tFitness\tProbabilitas\tInterval")

    for i,f in enumerate(fitness):

        p=f/total

        peluang.append(p)

        awal=kumulatif
        kumulatif+=p

        interval.append((awal,kumulatif))

        print(
            "I"+str(i+1),
            "\t",
            round(f,2),
            "\t",
            round(p,3),
            "\t",
            str(round(awal,3))+"-"+str(round(kumulatif,3))
        )

    r=random.random()

    print("\nBilangan Acak :",round(r,3))

    for i,(a,b) in enumerate(interval):

        if a<=r<=b:

            print("Parent Terpilih :",populasi[i])

            return populasi[i]

# ===================================
# CROSS OVER
# ===================================

def crossover():

    global child1,child2

    print("\n=== CROSS OVER ===")

    p1=roulette()
    p2=roulette()

    if p1 is None or p2 is None:
        return

    titik=2

    child1=p1[:titik]+p2[titik:]
    child2=p2[:titik]+p1[titik:]

    print("\nParent 1 :",p1)
    print("Parent 2 :",p2)
    print("Titik Potong :",titik)

    print("Child 1 :",child1)
    print("Child 2 :",child2)

# ===================================
# MUTASI
# ===================================

def mutasi():

    global child1,child2

    print("\n=== MUTASI ===")

    huruf="ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if child1!="":

        posisi=random.randint(0,len(child1)-1)

        lama=child1[posisi]

        baru=random.choice(huruf)

        child1=child1[:posisi]+baru+child1[posisi+1:]

        print("\nChild 1")
        print("Gen Lama :",lama)
        print("Gen Baru :",baru)
        print("Posisi :",posisi+1)
        print("Hasil :",child1)

    if child2!="":

        posisi=random.randint(0,len(child2)-1)

        lama=child2[posisi]

        baru=random.choice(huruf)

        child2=child2[:posisi]+baru+child2[posisi+1:]

        print("\nChild 2")
        print("Gen Lama :",lama)
        print("Gen Baru :",baru)
        print("Posisi :",posisi+1)
        print("Hasil :",child2)

# ===================================
# GENERASI BARU
# ===================================

def generasi_baru():

    global populasi

    print("\n=== GENERASI BARU ===")

    if child1!="":
        populasi.append(child1)

    if child2!="":
        populasi.append(child2)

    tampil_populasi()

    print("\nEvaluasi Populasi Baru")

    hitung_fitness()

# ===================================
# MENU
# ===================================

while True:

    print("""

=== KAMUS BAHASA MAKASSAR ===

1. Tampilkan Kamus
2. Cari Kata
3. Jalankan Algoritma Genetika
4. Tampilkan Populasi
5. Hasil Fitness
6. Seleksi Roulette
7. Cross Over
8. Mutasi
9. Generasi Baru
10. Keluar

""")

    pilih=input("Pilih : ")

    if pilih=="1":
        tampil_kamus()

    elif pilih=="2":
        cari_kata()

    elif pilih=="3":
        hitung_fitness()
        crossover()
        mutasi()
        generasi_baru()

    elif pilih=="4":
        tampil_populasi()

    elif pilih=="5":
        hitung_fitness()

    elif pilih=="6":
        hitung_fitness()
        roulette()

    elif pilih=="7":
        hitung_fitness()
        crossover()

    elif pilih=="8":
        hitung_fitness()
        crossover()
        mutasi()

    elif pilih=="9":
        hitung_fitness()
        crossover()
        mutasi()
        generasi_baru()

    elif pilih=="10":
        print("Program selesai")
        break

    else:
        print("Pilihan salah")