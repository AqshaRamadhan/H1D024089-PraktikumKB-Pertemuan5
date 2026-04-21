import tkinter as tk
from tkinter import messagebox

database_penyakit = [
    ("tonsilitis", ["demam", "sakit_kepala", "nyeri_bicara_menelan", "batuk", "nyeri_tenggorokan", "selaput_lendir_merah"]),
    ("sinusitis_maksilaris", ["demam", "sakit_kepala", "batuk", "hidung_tersumbat", "hidung_meler", "letih_lesu", "benjolan_di_leher"]),
    ("sinusitis_frontalis", ["demam", "sakit_kepala", "batuk", "hidung_tersumbat", "hidung_meler", "letih_lesu", "selaput_lendir_merah", "dahi_sakit"]),
    ("sinusitis_etmoidalis", ["demam", "sakit_kepala", "batuk", "hidung_tersumbat", "hidung_meler", "letih_lesu", "selaput_lendir_merah", "nyeri_antara_mata", "nyeri_pinggir_hidung", "dahi_sakit"]),
    ("sinusitis_sfenoidalis", ["demam", "sakit_kepala", "batuk", "hidung_tersumbat", "hidung_meler", "letih_lesu", "benjolan_di_leher", "nyeri_leher"]),
    ("abses_peritonsiler", ["demam", "sakit_kepala", "nyeri_tenggorokan", "getah_bening", "suara_serak", "benjolan_di_leher", "airliur_menetes"]),
    ("faringitis", ["demam", "nyeri_bicara_menelan", "nyeri_tenggorokan", "nyeri_leher", "getah_bening"]),
    ("kanker_laring", ["nyeri_bicara_menelan", "batuk", "nyeri_tenggorokan", "getah_bening", "suara_serak", "berat_badan_turun", "nafas_abnormal"]),
    ("deviasi_septum", ["demam", "hidung_tersumbat", "nyeri_telinga", "pendarahan_hidung", "infeksi_sinus", "nyeri_wajah"]),
    ("laringitis", ["demam", "nyeri_bicara_menelan", "getah_bening", "leher_bengkak", "tenggorokan_gatal"]),
    ("kanker_leher_kepala", ["nyeri_bicara_menelan", "benjolan_leher", "pendarahan_hidung", "tumbuh_di_mulut", "perubahan_kulit", "perubahan_suara"]),
    ("otitis_media_akut", ["demam", "nyeri_telinga", "mual_muntah", "radang_gendang_telinga"]),
    ("contact_ulcers", ["nyeri_bicara_menelan", "suara_serak"]),
    ("abses_parafaringeal", ["nyeri_bicara_menelan", "leher_bengkak"]),
    ("barotitis media", ["sakit_kepala", "nyeri_telinga"]),
    ("kanker_nasofaring", ["hidung_tersumbat", "pendarahan_hidung"]),
    ("kanker_tonsil", ["nyeri_tenggorokan", "benjolan_di_leher"]),
    ("neuronitis_vestibularis", ["mual_muntah", "bolamata_bergerak"]),
    ("meniere", ["nyeri_telinga", "mual_muntah", "serangan_vertigo", "telinga_penuh"]),
    ("tumor_syaraf_pendengaran", ["sakit_kepala", "tuli", "tubuh_tak_seimbang"]),
    ("kanker_leher_metastatik", ["benjolan_di_leher"]),
    ("osteosklerosis", ["tuli", "telinga_berdenging"]),
    ("vertigo_postural", ["bolamata_bergerak"])
]

semua_gejala = [
    ("nafas_abnormal", "Apakah nafas Anda abnormal?"),
    ("suara_serak", "Apakah Anda memiliki suara serak?"),
    ("perubahan_kulit", "Apakah Anda mengalami perubahan kulit?"),
    ("telinga_penuh", "Apakah Anda merasa telinga penuh?"),
    ("nyeri_bicara_menelan", "Apakah Anda merasa nyeri saat bicara atau menelan?"),
    ("nyeri_tenggorokan", "Apakah Anda merasa nyeri di tenggorokan?"),
    ("nyeri_leher", "Apakah Anda mengalami nyeri di leher?"),
    ("pendarahan_hidung", "Apakah Anda mengalami pendarahan hidung?"),
    ("telinga_berdenging", "Apakah Anda mengalami telinga berdenging?"),
    ("airliur_menetes", "Apakah Anda mengalami air liur menetes?"),
    ("perubahan_suara", "Apakah Anda mengalami perubahan suara?"),
    ("sakit_kepala", "Apakah Anda merasa sakit kepala?"),
    ("nyeri_pinggir_hidung", "Apakah Anda mengalami nyeri di pinggir hidung?"),
    ("serangan_vertigo", "Apakah Anda mengalami serangan vertigo?"),
    ("getah_bening", "Apakah Anda mengalami pembengkakan getah bening?"),
    ("leher_bengkak", "Apakah leher Anda bengkak?"),
    ("hidung_tersumbat", "Apakah Anda mengalami hidung tersumbat?"),
    ("infeksi_sinus", "Apakah Anda mengalami infeksi sinus?"),
    ("berat_badan_turun", "Apakah berat badan Anda menurun?"),
    ("nyeri_telinga", "Apakah Anda mengalami nyeri telinga?"),
    ("selaput_lendir_merah", "Apakah selaput lendir Anda berwarna merah?"),
    ("benjolan_leher", "Apakah terdapat benjolan di leher?"),
    ("tubuh_tak_seimbang", "Apakah tubuh Anda terasa tidak seimbang?"),
    ("bolamata_bergerak", "Apakah bola mata Anda bergerak tidak normal?"),
    ("nyeri_wajah", "Apakah Anda mengalami nyeri wajah?"),
    ("dahi_sakit", "Apakah dahi Anda terasa sakit?"),
    ("batuk", "Apakah Anda mengalami batuk?"),
    ("tumbuh_di_mulut", "Apakah terdapat sesuatu yang tumbuh di mulut Anda?"),
    ("benjolan_di_leher", "Apakah terdapat benjolan di leher Anda?"),
    ("nyeri_antara_mata", "Apakah Anda mengalami nyeri di antara mata?"),
    ("radang_gendang_telinga", "Apakah Anda mengalami radang gendang telinga?"),
    ("tenggorokan_gatal", "Apakah tenggorokan Anda terasa gatal?"),
    ("hidung_meler", "Apakah Anda mengalami hidung meler?"),
    ("tuli", "Apakah Anda mengalami gangguan pendengaran (tuli)?"),
    ("mual_muntah", "Apakah Anda mengalami mual dan muntah?"),
    ("letih_lesu", "Apakah Anda merasa letih dan lesu?"),
    ("demam", "Apakah Anda mengalami demam?")
]

class AplikasiPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Penyakit THT")
        self.root.geometry("500x250") 
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar", font=("Arial", 12), wraplength=450)
        self.label_tanya.pack(pady=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=10, command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=10, command=lambda: self.jawab('t'))
        
        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=teks)
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)
        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = []
        for penyakit, syarat in database_penyakit:
            if all(s in self.gejala_terpilih for s in syarat):
                hasil.append(penyakit)
        
        kesimpulan = ", ".join(hasil) if hasil else "Tidak terdeteksi penyakit"
        messagebox.showinfo("Hasil Diagnosa", f"Berdasarkan gejala Anda:\n\n{kesimpulan}")

        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mengulang?")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakar(root)
    root.mainloop()