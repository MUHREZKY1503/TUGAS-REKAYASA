from dataset import kamus
from genetic_algorithm import GeneticAlgorithm

ga = None

while True:

    print("\n==============================")
    print(" KAMUS BAHASA MAKASSAR")
    print("==============================")
    print("1. Tampilkan Kamus")
    print("2. Cari Kata")
    print("3. Jalankan Algoritma Genetika")
    print("4. Tampilkan Populasi")
    print("5. Hasil Fitness")
    print("6. Seleksi Roulette")
    print("7. Cross Over")
    print("8. Mutasi")
    print("9. Generasi Baru")
    print("10. Keluar")

    pilih = input("Pilih Menu : ")

    if pilih == "1":

        print("\n=== DATA KAMUS ===")

        for indo, makassar in kamus.items():
            print(f"{indo} -> {makassar}")

    elif pilih == "2":

        kata = input("Masukkan kata Indonesia : ").lower()

        if kata in kamus:
            print("Bahasa Makassar :", kamus[kata])
        else:
            print("Kata tidak ditemukan.")

    elif pilih == "3":

        kata = input("Masukkan kata Indonesia : ").lower()

        if kata in kamus:

            target = kamus[kata]

            ga = GeneticAlgorithm(target)

            pop = ga.create_population()

            print("\nPopulasi Awal")

            for p in pop:
                print("-", p)

        else:
            print("Kata tidak ada.")

    elif pilih == "4":

        if ga:

            print("\nPopulasi")

            for p in ga.population:
                print("-", p)

        else:
            print("Jalankan GA terlebih dahulu.")

    elif pilih == "5":

        if ga:

            print("\nFitness")

            for word, fit in ga.show_fitness():
                print(word, "=", round(fit,2))

        else:
            print("Jalankan GA terlebih dahulu.")

    elif pilih == "6":

        if ga:

            print("\nParent Terpilih")

            p1 = ga.roulette()

            p2 = ga.roulette()

            print("Parent 1 :", p1)

            print("Parent 2 :", p2)

        else:
            print("Jalankan GA terlebih dahulu.")

    elif pilih == "7":

        if ga:

            p1 = ga.roulette()

            p2 = ga.roulette()

            child = ga.crossover(p1,p2)

            print("\nCross Over")

            print("Parent1 :",p1)

            print("Parent2 :",p2)

            print("Child :",child)

        else:
            print("Jalankan GA terlebih dahulu.")

    elif pilih == "8":

        if ga:

            p1 = ga.roulette()

            p2 = ga.roulette()

            child = ga.crossover(p1,p2)

            mutasi = ga.mutation(child)

            print("\nMutasi")

            print("Sebelum :",child)

            print("Sesudah :",mutasi)

        else:
            print("Jalankan GA terlebih dahulu.")

    elif pilih == "9":

        if ga:

            ga.new_generation()

            print("\nGenerasi Baru")

            for p in ga.population:
                print("-",p)

        else:
            print("Jalankan GA terlebih dahulu.")

    elif pilih == "10":

        print("Program selesai.")

        break

    else:

        print("Menu tidak tersedia.")