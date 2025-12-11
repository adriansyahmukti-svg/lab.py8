print("=== Kalkulator Aman ===")

try:

    angka1 = float(input("Masukkan angka pertama: "))
    
    angka2 = float(input("Masukkan angka kedua: "))
    
    operator = input("Masukkan operator (+, -, *, /): ")

    if operator == "+":
        hasil = angka1 + angka2

    elif operator == "-":
        hasil = angka1 - angka2

    elif operator == "*":
        hasil = angka1 * angka2

    elif operator == "/":
        try:
            hasil = angka1 / angka2   
        except ZeroDivisionError:
            print("Error: Pembagian dengan nol tidak diperbolehkan.")
            exit()

    else:
        raise Exception("Operator tidak valid! Gunakan hanya +, -, *, atau /.")

    print("Hasil:", hasil)

except ValueError:
    print("Error: Input harus berupa angka!")

except Exception as e:
    print("Error:", e)
