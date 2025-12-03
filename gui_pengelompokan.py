from customtkinter import *

def konversi():
	try:
		nilai = int(entry1.get())
		if 0 <= nilai <= 25:
			Hasil = "D"
		elif 26 <= nilai <= 50:
			Hasil = "C"
		elif 51 <= nilai <= 75:
			Hasil = "B"
		elif 76 <= nilai <= 100:
			Hasil = "A"		
		else:
			label2.configure(text=f"ERROR")
			return
		label2.configure(text=f"Kategori: {Hasil}")
	except:
		label2.configure(text="Masukkan Angka yang benar")

app = CTk()
app.title("Kategori Angka dalam ABCD")
app.geometry("400x200")

set_appearance_mode("dark")
set_default_color_theme("green")

label1 = CTkLabel(app, text="Masukkan Angka")
label1.pack(padx=0, pady=5)

entry1 = CTkEntry(app)
entry1.pack(padx=0, pady=5)

button1 = CTkButton(app, text="Lihat Hasil", command=konversi)
button1.pack(padx=0, pady=5)

label2 = CTkLabel(app, text="")
label2.pack(padx=0, pady=5)

app.mainloop()