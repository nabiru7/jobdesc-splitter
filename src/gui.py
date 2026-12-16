"""
gui.py  --  Pemilik: Huda Saputra
==================================
Antarmuka desktop tkinter untuk aplikasi Jobdesc Splitter.
GUI hanya memanggil fungsi dari src/logic/, tanpa logika pembagian di dalamnya.
Jalankan dari folder utama proyek: python src/gui.py
"""

import tkinter as tk
from tkinter import messagebox, ttk
from logic.output import buat_bar, format_rekap
from logic.praproses import hitung_kuota_maks, hitung_total_skor, urutkan_jobdesc
from logic.penyimpanan import muat_data, simpan_data
from logic.seleksi import alokasi_semua
from logic.validasi import parse_baris_anggota, validasi_semua_input, validasi_skor

BERKAS_DATA = "data/data_tim.txt"

# Palet warna netral, font, preset kemampuan, label urgensi, dan gaya tombol
W = {
    "bg": "#F4F5F7", "card": "#FFFFFF", "subtle": "#EAECEF", "border": "#D0D5DD",
    "text": "#181C20", "muted": "#4B5563", "primary": "#1F2937", "primary_fg": "#FFFFFF",
    "danger": "#B91C1C", "danger_bg": "#FEF2F2", "warn": "#B45309", "warn_bg": "#FFFBEB",
    "ok": "#15803D", "ok_bg": "#F0FDF4",
}
F_UI, F_BOLD, F_TITLE, F_MONO = ("Segoe UI", 9), ("Segoe UI", 9, "bold"), ("Segoe UI", 11, "bold"), ("Courier", 9)
PRESET = ("Python", "Desain UI", "Dokumentasi", "Basis Data", "Testing", "Presentasi")
KET_MIN = {1: "1 (Pemula)", 2: "2 (Dasar)", 3: "3 (Standar)", 4: "4 (Mahir)", 5: "5 (Ahli)"}
LBL_URG = {1: "1 - Kritikal", 2: "2 - Penting", 3: "3 - Pendukung"}
WRN_URG = {1: (W["danger_bg"], W["danger"]), 2: (W["warn_bg"], W["warn"]), 3: (W["subtle"], W["muted"])}
_AKTIF = {"bg": W["primary"], "fg": W["primary_fg"], "activebackground": "#111827", "activeforeground": W["primary_fg"], "font": F_BOLD}
GAYA_BTN = {
    "utama": _AKTIF, "aktif": _AKTIF,
    "bahaya": {"bg": W["danger_bg"], "fg": W["danger"], "activebackground": "#FEE2E2", "activeforeground": W["danger"], "font": F_UI},
    "sekunder": {"bg": W["subtle"], "fg": W["text"], "activebackground": "#DCE0E6", "activeforeground": W["text"], "font": F_UI},
}

# --- 1. Fungsi Bantu Komponen UI ---
# Hapus seluruh widget anak sebelum merender ulang daftar atau kartu
def bersihkan(p):
    for c in p.winfo_children(): c.destroy()

# Ambil 1-2 huruf inisial nama untuk badge avatar pada kartu anggota
def inisial(nama):
    k = nama.strip().split()
    return "?" if not k else (k[0][:2] if len(k) == 1 else k[0][0] + k[-1][0]).upper()

# Buat wadah Frame dengan warna latar mengikuti induknya
def box(p, bg=None, **pk):
    f = tk.Frame(p, bg=bg or p["bg"])
    if pk: f.pack(**pk)
    return f

# Buat Label teks dengan warna dan font standar aplikasi
def lbl(p, teks, fg="text", font=F_UI, bg=None, **kw):
    return tk.Label(p, text=teks, bg=bg or p["bg"], fg=W.get(fg, fg), font=font, **kw)

# Buat Frame berbentuk kartu dengan garis tepi 1px
def kartu(p, bg=W["card"], pad=(12, 10), **pk):
    f = tk.Frame(p, bg=bg, highlightthickness=1, highlightbackground=W["border"], padx=pad[0], pady=pad[1])
    if pk: f.pack(**pk)
    return f

# Buat tombol datar konsisten (gaya: utama, aktif, sekunder, bahaya)
def tombol(p, teks, cmd, gaya="sekunder", **kw):
    return tk.Button(p, text=teks, command=cmd, relief="flat", bd=0, cursor="hand2",
                     highlightthickness=1, highlightbackground=W["border"], **{"padx": 10, "pady": 5, **GAYA_BTN[gaya], **kw})

# Buat kotak input teks yang otomatis menjalankan aksi saat menekan Enter
def entri_box(p, cmd_enter, **pk):
    e = tk.Entry(p, font=F_UI, relief="solid", bd=1)
    e.bind("<Return>", lambda _e: cmd_enter())
    if pk: e.pack(**pk)
    return e

# Sorot tombol yang sedang aktif dalam satu grup pilihan
def tandai_aktif(peta, aktif):
    for k, b in peta.items(): b.config(**GAYA_BTN["aktif" if k == aktif else "sekunder"])

# Buat barisan tombol pilihan (dipakai untuk skor minimal, urgensi, filter, dan skor anggota)
def grup_pilih(p, opsi, aksi, padx=9, pady=4, gap=2):
    peta = {v: tombol(p, t, lambda val=v: aksi(val), padx=padx, pady=pady) for v, t in opsi}
    for b in peta.values(): b.pack(side=tk.LEFT, padx=gap)
    return peta

# Buat baris header bagian dengan judul di kiri dan keterangan opsional di kanan
def judul_baris(p, teks, kanan="", bg=None, pady=(0, 8)):
    h = box(p, bg=bg, fill=tk.X, pady=pady)
    lk = lbl(h, teks, font=F_TITLE); lk.pack(side=tk.LEFT)
    if kanan: lbl(h, kanan, fg="muted").pack(side=tk.RIGHT)
    return h, lk

# Tampilkan pesan informasi saat daftar/data masih kosong
def teks_kosong(p, pesan, dalam_kartu=False):
    w = kartu(p, fill=tk.X, pady=4) if dalam_kartu else p
    lbl(w, pesan, fg="muted", bg=W["card"] if dalam_kartu else W["bg"], pady=22).pack(fill=tk.X)

# Buat bagian atas kartu berisi inisial, nama, subjudul, dan garis pemisah
def header_card(card, nama, subjudul, font_sub=F_MONO):
    atas = box(card, fill=tk.X, pady=(0, 8))
    lbl(atas, inisial(nama), bg=W["subtle"], font=F_BOLD, width=4, pady=6).pack(side=tk.LEFT, padx=(0, 8))
    ident = box(atas, side=tk.LEFT, fill=tk.X, expand=True)
    lbl(ident, nama, font=F_BOLD).pack(anchor="w")
    lbl(ident, subjudul, fg="muted", font=font_sub).pack(anchor="w")
    tk.Frame(card, bg=W["border"], height=1).pack(fill=tk.X, pady=(0, 6))
    return atas

# Buat area gulir vertikal (Canvas + Scrollbar) dengan dukungan mousewheel yang aman saat ditutup
def area_scroll(p, bg=W["bg"]):
    wadah = box(p, bg=bg, fill=tk.BOTH, expand=True)
    cv = tk.Canvas(wadah, bg=bg, highlightthickness=0, bd=0)
    sb = ttk.Scrollbar(wadah, orient="vertical", command=cv.yview)
    isi = tk.Frame(cv, bg=bg)
    win = cv.create_window((0, 0), window=isi, anchor="nw")
    cv.configure(yscrollcommand=sb.set)
    cv.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    sb.pack(side=tk.RIGHT, fill=tk.Y)
    def _unbind(e=None):
        if e is None or e.widget in (wadah, cv):
            try: cv.unbind_all("<MouseWheel>")
            except tk.TclError: pass
    isi.bind("<Configure>", lambda _e: cv.winfo_exists() and cv.configure(scrollregion=cv.bbox("all")))
    cv.bind("<Configure>", lambda e: cv.winfo_exists() and cv.itemconfigure(win, width=e.width))
    cv.bind("<Enter>", lambda _e: cv.bind_all("<MouseWheel>", lambda e: cv.winfo_exists() and e.delta and cv.yview_scroll(int(-e.delta / 120), "units")))
    cv.bind("<Leave>", _unbind)
    wadah.bind("<Destroy>", _unbind)
    return isi

# Tampilkan daftar item dalam tata letak grid kartu 2 kolom
def render_grid_cards(p, items, pesan_kosong, render_item):
    if not items: return teks_kosong(p, pesan_kosong, dalam_kartu=True)
    grid = box(p, bg=W["bg"], fill=tk.BOTH, expand=True)
    grid.columnconfigure((0, 1), weight=1, uniform="gc")
    for idx, item in enumerate(items):
        card = kartu(grid)
        card.grid(row=idx // 2, column=idx % 2, sticky="nsew", padx=5, pady=5)
        render_item(card, idx, item)


# Bangun seluruh tampilan 4 tab pada jendela root
def buat_gui(root):
    root.title("Jobdesc Splitter"); root.geometry("900x640"); root.minsize(760, 520); root.configure(bg=W["bg"])
    style = ttk.Style(root)
    # Gunakan tema 'clam' bawaan ttk agar tampilan tab dan dropdown seragam
    if "clam" in style.theme_names(): style.theme_use("clam")
    style.configure("App.TFrame", background=W["bg"])
    style.configure("App.TNotebook", background=W["bg"], borderwidth=0)
    style.configure("App.TNotebook.Tab", background=W["subtle"], foreground=W["muted"], padding=(14, 7), font=F_BOLD)
    style.map("App.TNotebook.Tab", background=[("selected", W["card"])], foreground=[("selected", W["text"])])
    style.map("TCombobox", fieldbackground=[("readonly", W["card"])], selectbackground=[("readonly", W["card"])], selectforeground=[("readonly", W["text"])])

    # State terpusat aplikasi (menyimpan seluruh data input dan hasil pembagian)
    st = {"skor_min": 3, "kriteria": [], "jobdesc": [], "anggota": [], "urg": 1,
          "filter": 0, "skor_draft": [], "edit_idx": None, "hasil": None, "mode_teks": False}
    nb = ttk.Notebook(root, style="App.TNotebook"); nb.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)
    tab1, tab2, tab3, tab4 = [ttk.Frame(nb, style="App.TFrame", padding=10) for _ in range(4)]
    for t, nama in ((tab1, "1. Kemampuan"), (tab2, "2. Jobdesc"), (tab3, "3. Anggota"), (tab4, "4. Hasil")): nb.add(t, text=nama)

    def reset_hasil():
        st["hasil"] = None; render_hasil()

    # --- 2. Tab 1: Pengaturan Skor Minimal & Urutan Prioritas Kemampuan ---
    k_min = kartu(tab1, fill=tk.X, pady=(0, 10))
    info_min = box(k_min, side=tk.LEFT, fill=tk.X, expand=True)
    lbl(info_min, "Skor Minimal Kompetensi", font=F_BOLD).pack(anchor="w")
    lbl(info_min, "Anggota di bawah skor ini akan diberi tanda [!] Butuh Pendampingan.", fg="muted").pack(anchor="w")
    ctrl_min = box(k_min, side=tk.RIGHT)
    lbl_ket_min = lbl(ctrl_min, "", fg="muted", font=F_BOLD)
    def pilih_min(val):
        st["skor_min"] = val; tandai_aktif(btn_min, val); lbl_ket_min.config(text=KET_MIN[val]); reset_hasil()
    btn_min = grup_pilih(ctrl_min, [(i, str(i)) for i in range(1, 6)], pilih_min)
    lbl_ket_min.pack(side=tk.LEFT, padx=(8, 0))

    dua = box(tab1, bg=W["bg"], fill=tk.BOTH, expand=True)
    dua.columnconfigure((0, 1), weight=1, uniform="pk"); dua.rowconfigure(0, weight=1)
    p_kiri, p_kanan = kartu(dua), kartu(dua)
    p_kiri.grid(row=0, column=0, sticky="nsew", padx=(0, 6)); p_kanan.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
    lbl(p_kiri, "Pilih Cepat / Tambah Custom", font=F_TITLE).pack(anchor="w")
    lbl(p_kiri, "Klik kemampuan bawaan untuk menambahkannya. Urutannya dipakai saat jobdesc memiliki urgensi yang sama; tidak menambah skor anggota.", fg="muted", wraplength=340, justify="left").pack(anchor="w", pady=(2, 10))
    grid_p = box(p_kiri, fill=tk.X); grid_p.columnconfigure((0, 1), weight=1, uniform="pr")
    lbl(p_kiri, "Kemampuan Custom:", fg="muted", font=F_BOLD).pack(anchor="w", pady=(14, 4))
    row_k = box(p_kiri, fill=tk.X)
    _, lbl_jml_k = judul_baris(p_kanan, "Urutan Prioritas Aktif (0)", "Dipakai jika urgensi sama")
    scr_k = area_scroll(p_kanan, bg=W["card"])

    # Perbarui dropdown skill, form skor anggota, dan kartu saat daftar kemampuan berubah
    def sinkron_kriteria():
        render_kriteria()
        combo_skill["values"] = st["kriteria"]
        if combo_skill.get() not in st["kriteria"]: combo_skill.set(st["kriteria"][0] if st["kriteria"] else "")
        render_jobdesc(); render_form_skor(); render_anggota(); reset_hasil()

    def tambah_kriteria(nama_awal=None):
        nama = (entri_k.get() if nama_awal is None else nama_awal).strip()
        if not nama or nama in st["kriteria"]: return messagebox.showwarning("Peringatan", "Nama kemampuan kosong atau sudah ada.")
        st["kriteria"].append(nama); st["skor_draft"].append(3)
        for a in st["anggota"]: a["skor"].append(3)
        if nama_awal is None: entri_k.delete(0, tk.END)
        sinkron_kriteria()

    # Geser urutan kemampuan (delta=-1 naik / +1 turun) atau hapus (delta=None) serentak dengan skor anggota
    def ubah_kriteria(idx, delta=None):
        daftar = (st["kriteria"], st["skor_draft"], *(a["skor"] for a in st["anggota"]))
        if delta is None:
            for arr in daftar: arr.pop(idx)
        elif 0 <= idx + delta < len(st["kriteria"]):
            for arr in daftar: arr[idx], arr[idx + delta] = arr[idx + delta], arr[idx]
        sinkron_kriteria()

    btn_preset = {np: tombol(grid_p, f"+ {np}", lambda n=np: tambah_kriteria(n), anchor="w") for np in PRESET}
    for i, b in enumerate(btn_preset.values()): b.grid(row=i // 2, column=i % 2, sticky="ew", padx=3, pady=3)
    entri_k = entri_box(row_k, tambah_kriteria, side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 6))
    tombol(row_k, "Tambah", tambah_kriteria, gaya="utama").pack(side=tk.RIGHT)

    def render_kriteria():
        for np, b in btn_preset.items(): b.config(state="disabled" if np in st["kriteria"] else "normal")
        lbl_jml_k.config(text=f"Urutan Prioritas Aktif ({len(st['kriteria'])})")
        bersihkan(scr_k)
        if not st["kriteria"]: return teks_kosong(scr_k, "Belum ada kemampuan.\nPilih dari panel kiri atau tambahkan secara manual.")
        for idx, nama in enumerate(st["kriteria"]):
            row = kartu(scr_k, bg=W["bg"], pad=(8, 6), fill=tk.X, pady=3)
            lbl(row, f"#{idx + 1}", bg=W["subtle"], font=F_MONO, padx=6, pady=2).pack(side=tk.LEFT, padx=(0, 8))
            lbl(row, nama, font=F_BOLD, anchor="w").pack(side=tk.LEFT, fill=tk.X, expand=True)
            tombol(row, "Hapus", lambda i=idx: ubah_kriteria(i), gaya="bahaya", padx=7, pady=2).pack(side=tk.RIGHT, padx=(4, 0))
            tombol(row, "Turun", lambda i=idx: ubah_kriteria(i, 1), padx=7, pady=2, state="disabled" if idx == len(st["kriteria"]) - 1 else "normal").pack(side=tk.RIGHT, padx=(4, 0))
            tombol(row, "Naik", lambda i=idx: ubah_kriteria(i, -1), padx=7, pady=2, state="disabled" if idx == 0 else "normal").pack(side=tk.RIGHT)

    # --- 3. Tab 2: Input Daftar Jobdesc, Pemilihan Skill, dan Filter Urgensi ---
    f_job = kartu(tab2, fill=tk.X, pady=(0, 10))
    f_job.columnconfigure(0, weight=3); f_job.columnconfigure(1, weight=2)
    lbl(f_job, "Nama Jobdesc", fg="muted", font=F_BOLD).grid(row=0, column=0, sticky="w")
    lbl(f_job, "Skill Dibutuhkan", fg="muted", font=F_BOLD).grid(row=0, column=1, sticky="w", padx=(10, 0))
    entri_job = tk.Entry(f_job, font=F_UI, relief="solid", bd=1); entri_job.grid(row=1, column=0, sticky="ew", ipady=4, pady=(4, 8))
    combo_skill = ttk.Combobox(f_job, state="readonly", font=F_UI); combo_skill.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=(4, 8))
    combo_skill.bind("<<ComboboxSelected>>", lambda _e: combo_skill.selection_clear())
    r_urg = box(f_job); r_urg.grid(row=2, column=0, columnspan=2, sticky="ew")
    lbl(r_urg, "Urgensi:", fg="muted", font=F_BOLD).pack(side=tk.LEFT, padx=(0, 8))
    btn_urg = grup_pilih(r_urg, [(u, LBL_URG[u]) for u in (1, 2, 3)], lambda u: (st.update(urg=u), tandai_aktif(btn_urg, u)))

    # Simpan data jobdesc baru ke state lalu perbarui daftar tampilan
    def tambah_jobdesc():
        nama, skill = entri_job.get().strip(), combo_skill.get().strip()
        if not nama or not skill: return messagebox.showwarning("Peringatan", "Nama jobdesc dan skill harus diisi.")
        st["jobdesc"].append({"nama": nama, "skill": skill, "id_skill": st["kriteria"].index(skill), "urgensi": st["urg"]})
        entri_job.delete(0, tk.END); render_jobdesc(); reset_hasil()

    entri_job.bind("<Return>", lambda _e: tambah_jobdesc())
    tombol(r_urg, "Tambah Jobdesc", tambah_jobdesc, gaya="utama").pack(side=tk.RIGHT)
    k_job = kartu(tab2, fill=tk.BOTH, expand=True)
    h_job, lbl_jml_job = judul_baris(k_job, "Daftar Jobdesc (0)")
    btn_flt = grup_pilih(box(h_job, side=tk.RIGHT), [(0, "Semua"), (1, "Urgensi 1"), (2, "Urgensi 2"), (3, "Urgensi 3")],
                         lambda v: (st.update(filter=v), tandai_aktif(btn_flt, v), render_jobdesc()), padx=8, pady=3)
    scr_j = area_scroll(k_job, bg=W["card"])

    def render_jobdesc():
        bersihkan(scr_j)
        tampil = [(i, j) for i, j in enumerate(st["jobdesc"]) if st["filter"] in (0, j["urgensi"])]
        lbl_jml_job.config(text=f"Daftar Jobdesc ({len(tampil)})")
        if not tampil: return teks_kosong(scr_j, "Belum ada jobdesc pada filter ini.")
        for idx, job in tampil:
            row = kartu(scr_j, bg=W["bg"], pad=(10, 7), fill=tk.X, pady=3)
            lbl(row, job["nama"], font=F_BOLD).pack(side=tk.LEFT)
            lbl(row, job["skill"], bg=W["subtle"], padx=7, pady=2).pack(side=tk.LEFT, padx=(8, 4))
            u_bg, u_fg = WRN_URG[job["urgensi"]]
            lbl(row, LBL_URG[job["urgensi"]], bg=u_bg, fg=u_fg, font=F_BOLD, padx=7, pady=2).pack(side=tk.LEFT, padx=4)
            if job["skill"] not in st["kriteria"]: lbl(row, "Skill dihapus", bg=W["danger_bg"], fg="danger", font=F_BOLD, padx=6, pady=2).pack(side=tk.LEFT, padx=4)
            tombol(row, "Hapus", lambda i=idx: (st["jobdesc"].pop(i), render_jobdesc(), reset_hasil()), gaya="bahaya", padx=8, pady=2).pack(side=tk.RIGHT)

    # --- 4. Tab 3: Input Skor Anggota dan Tampilan Kartu per Anggota ---
    f_ang = kartu(tab3, fill=tk.X, pady=(0, 10))
    h_fa, lbl_mode_ang = judul_baris(f_ang, "Tambah Anggota Baru", pady=(0, 6))
    # Atur form anggota antara mode tambah baru (idx=None) atau mode edit kartu terpilih
    def set_mode_edit(idx=None):
        st["edit_idx"] = idx; entri_ang.delete(0, tk.END)
        st["skor_draft"] = [3] * len(st["kriteria"]) if idx is None else list(st["anggota"][idx]["skor"])
        lbl_mode_ang.config(text="Tambah Anggota Baru" if idx is None else "Edit Data Anggota")
        btn_simpan_ang.config(text="Tambah Anggota" if idx is None else "Simpan Perubahan")
        if idx is None: btn_batal.pack_forget()
        else: entri_ang.insert(0, st["anggota"][idx]["nama"]); btn_batal.pack(side=tk.RIGHT)
        for i, peta in enumerate(btn_skor_draft): tandai_aktif(peta, st["skor_draft"][i])

    btn_batal = tombol(h_fa, "Batal Edit", set_mode_edit, padx=8, pady=2)
    r_nama = box(f_ang, fill=tk.X, pady=(0, 8))
    lbl(r_nama, "Nama Anggota:", fg="muted", font=F_BOLD).pack(side=tk.LEFT, padx=(0, 8))
    w_skor, btn_skor_draft = box(f_ang, fill=tk.X, pady=(0, 8)), []

    def render_form_skor():
        bersihkan(w_skor); btn_skor_draft.clear()
        if not st["kriteria"]: return lbl(w_skor, "Tambahkan minimal satu kemampuan di Tab 1 terlebih dahulu.", bg=W["warn_bg"], fg="warn", padx=8, pady=6).pack(fill=tk.X)
        w_skor.columnconfigure((0, 1), weight=1, uniform="ds")
        for idx, nk in enumerate(st["kriteria"]):
            sel = kartu(w_skor, bg=W["bg"], pad=(8, 5)); sel.grid(row=idx // 2, column=idx % 2, sticky="ew", padx=3, pady=3)
            lbl(sel, nk, font=F_BOLD).pack(side=tk.LEFT, padx=(0, 6))
            peta = grup_pilih(box(sel, side=tk.RIGHT), [(v, str(v)) for v in range(1, 6)],
                              lambda v, i=idx: (st["skor_draft"].__setitem__(i, v), tandai_aktif(btn_skor_draft[i], v)), padx=6, pady=2, gap=1)
            tandai_aktif(peta, st["skor_draft"][idx]); btn_skor_draft.append(peta)

    # Validasi dan simpan anggota menggunakan parse_baris_anggota dari src/logic/validasi.py
    def simpan_anggota():
        nama = " ".join(entri_ang.get().strip().split())
        if not st["kriteria"] or not nama: return messagebox.showwarning("Peringatan", "Isi kemampuan di Tab 1 dan nama anggota terlebih dahulu.")
        anggota = parse_baris_anggota(f"{nama} {' '.join(map(str, st['skor_draft']))}", len(st["kriteria"]))
        if anggota is None: return messagebox.showwarning("Format Salah", "Data skor anggota tidak valid (harus 1-5).")
        st["anggota"].append(anggota) if st["edit_idx"] is None else st["anggota"].__setitem__(st["edit_idx"], anggota)
        set_mode_edit(); render_anggota(); reset_hasil()

    def hapus_anggota(idx):
        st["anggota"].pop(idx)
        if st["edit_idx"] == idx: set_mode_edit()
        elif st["edit_idx"] is not None and st["edit_idx"] > idx: st["edit_idx"] -= 1
        render_anggota(); reset_hasil()

    entri_ang = entri_box(r_nama, simpan_anggota, side=tk.LEFT, fill=tk.X, expand=True, ipady=4)
    btn_simpan_ang = tombol(box(f_ang, fill=tk.X), "Tambah Anggota", simpan_anggota, gaya="utama"); btn_simpan_ang.pack(side=tk.RIGHT)
    _, lbl_jml_ang = judul_baris(tab3, "Daftar Anggota Tim (0)", "Tampilan Card per Anggota", bg=W["bg"], pady=(0, 6))
    scr_a = area_scroll(tab3)

    def render_anggota():
        lbl_jml_ang.config(text=f"Daftar Anggota Tim ({len(st['anggota'])})"); bersihkan(scr_a)
        maks = len(st["kriteria"]) * 5
        def _isi(card, idx, a):
            atas = header_card(card, a["nama"], f"Total Skor: {sum(a['skor'])}/{maks}")
            tombol(atas, "Hapus", lambda i=idx: hapus_anggota(i), gaya="bahaya", padx=7, pady=2).pack(side=tk.RIGHT, padx=(4, 0))
            tombol(atas, "Edit", lambda i=idx: set_mode_edit(i), padx=7, pady=2).pack(side=tk.RIGHT)
            for k_i, nk in enumerate(st["kriteria"]):
                bs = box(card, fill=tk.X, pady=2)
                lbl(bs, nk, fg="muted").pack(side=tk.LEFT)
                lbl(bs, buat_bar(a["skor"][k_i] if k_i < len(a["skor"]) else 1), font=F_MONO).pack(side=tk.RIGHT)
        render_grid_cards(scr_a, st["anggota"], "Belum ada anggota. Tambahkan anggota pertama lewat form di atas.", _isi)

    # --- 5. Tab 4: Proses Bagi Tugas, Kartu Hasil, dan Rekap Teks ---
    bar_h = kartu(tab4, fill=tk.X, pady=(0, 10))
    lbl_metrik = lbl(bar_h, "", font=F_BOLD); lbl_metrik.pack(side=tk.LEFT)
    aksi_h, wadah_h = box(bar_h, side=tk.RIGHT), box(tab4, bg=W["bg"], fill=tk.BOTH, expand=True)

    def render_hasil():
        kuota = st["hasil"]["kuota"] if st["hasil"] is not None else (
            hitung_kuota_maks(len(st["jobdesc"]), len(st["anggota"])) if st["anggota"] else None
        )
        kuota_str = "-" if kuota is None else f"{kuota} tugas/orang"
        lbl_metrik.config(text=f"Anggota: {len(st['anggota'])}   |   Jobdesc: {len(st['jobdesc'])}   |   Kuota Maks: {kuota_str}   |   Skor Minimal: {st['skor_min']}/5")
        btn_toggle.config(text="Lihat Mode Card" if st["mode_teks"] else "Lihat Teks format_rekap()")
        bersihkan(wadah_h)
        if st["mode_teks"]:
            kt = kartu(wadah_h, fill=tk.BOTH, expand=True)
            lbl(kt, "Output Langsung dari format_rekap(hasil)", fg="muted", font=F_BOLD).pack(anchor="w", pady=(0, 6))
            ft = box(kt, fill=tk.BOTH, expand=True)
            txt = tk.Text(ft, font=F_MONO, bg=W["bg"], fg=W["text"], relief="solid", bd=1, padx=8, pady=8)
            sb = ttk.Scrollbar(ft, orient="vertical", command=txt.yview); txt.configure(yscrollcommand=sb.set)
            txt.pack(side=tk.LEFT, fill=tk.BOTH, expand=True); sb.pack(side=tk.RIGHT, fill=tk.Y)
            txt.insert(tk.END, st["hasil"]["rekap"] if st["hasil"] else "Belum ada hasil pembagian. Klik tombol 'Bagi Tugas'.")
            return txt.config(state="disabled")
        if st["hasil"] is None:
            return teks_kosong(wadah_h, "Belum ada hasil pembagian.\nIsi Tab 1 sampai Tab 3, lalu klik 'Bagi Tugas'.", dalam_kartu=True)
        scr_h, kuota = area_scroll(wadah_h), st["hasil"]["kuota"]
        def _isi(card, _idx, ang):
            atas = header_card(card, ang["nama"], f"Total Skor: {ang['total_skor']}", font_sub=F_UI)
            lbl(atas, f"{ang['jml_tugas']}/{kuota} tugas", bg=W["subtle"], font=F_MONO, padx=7, pady=3).pack(side=tk.RIGHT)
            if not ang["tugas"]: lbl(card, "(belum ada tugas)", fg="muted").pack(anchor="w")
            for t in ang["tugas"]:
                bt = kartu(card, bg=W["bg"], pad=(8, 6), fill=tk.X, pady=3)
                lbl(bt, t["nama"], font=F_BOLD).pack(anchor="w")
                bi = box(bt, fill=tk.X, pady=(3, 0))
                lbl(bi, buat_bar(t["skor"]), font=F_MONO).pack(side=tk.LEFT)
                bp = t["butuh_pendampingan"]
                lbl(bi, "[!] Butuh Pendampingan" if bp else "Memenuhi Minimal",
                    bg=W["warn_bg"] if bp else W["ok_bg"], fg="warn" if bp else "ok", font=F_BOLD, padx=6, pady=1).pack(side=tk.RIGHT)
        render_grid_cards(scr_h, st["hasil"]["anggota"], "", _isi)

    # Alur utama pembagian tugas: validasi -> praproses -> alokasi -> format rekap (semua dari src/logic/)
    def bagi_tugas():
        if not validasi_skor(st["skor_min"]): return messagebox.showerror("Error", "Skor minimal harus angka bulat 1 sampai 5.")
        ok, pesan = validasi_semua_input(st["kriteria"], st["anggota"], st["jobdesc"])
        if not ok: return messagebox.showerror("Validasi Gagal", pesan)
        jobs = [{**j, "id_skill": st["kriteria"].index(j["skill"])} for j in st["jobdesc"]]
        try:
            angg = [{"nama": a["nama"], "skor": list(a["skor"]), "total_skor": hitung_total_skor(a["skor"]), "jml_tugas": 0, "tugas": []} for a in st["anggota"]]
            kuota = hitung_kuota_maks(len(jobs), len(angg))
            hasil = alokasi_semua(urutkan_jobdesc(jobs), angg, st["skor_min"], kuota)
            rekap = format_rekap(hasil)
        except NotImplementedError:
            return messagebox.showinfo("Modul Belum Siap", "Sebagian fungsi di src/logic/ belum selesai diimplementasikan di branch ini.")
        st["hasil"] = {"anggota": hasil, "kuota": kuota, "rekap": rekap}; render_hasil()

    def muat_gui():
        data = muat_data(BERKAS_DATA)
        if data is None:
            return messagebox.showwarning("Peringatan", f"Data belum tersedia di {BERKAS_DATA}.")

        kriteria, skor_min, jobs, anggota = data
        st["kriteria"] = kriteria
        st["skor_min"] = skor_min
        st["jobdesc"] = jobs
        st["anggota"] = anggota
        st["skor_draft"] = [3] * len(kriteria)
        sinkron_kriteria()
        pilih_min(skor_min)
        messagebox.showinfo("Berhasil", "Data berhasil dimuat.")

    def simpan_gui():
        if not st["kriteria"]:
            return messagebox.showwarning("Peringatan", "Belum ada data untuk disimpan.")
        simpan_data(BERKAS_DATA, st["kriteria"], st["skor_min"], st["jobdesc"], st["anggota"])
        messagebox.showinfo("Berhasil", f"Data berhasil disimpan ke {BERKAS_DATA}.")

    btn_toggle = tombol(aksi_h, "Lihat Teks format_rekap()", lambda: (st.update(mode_teks=not st["mode_teks"]), render_hasil()))
    btn_toggle.pack(side=tk.LEFT, padx=(0, 6))
    tombol(aksi_h, "Muat", muat_gui).pack(side=tk.LEFT, padx=(0, 6))
    tombol(aksi_h, "Simpan", simpan_gui).pack(side=tk.LEFT, padx=(0, 6))
    tombol(aksi_h, "Bagi Tugas", bagi_tugas, gaya="utama").pack(side=tk.LEFT)
    tandai_aktif(btn_urg, 1); tandai_aktif(btn_flt, 0)
    render_kriteria(); render_form_skor(); render_anggota(); pilih_min(3)

# Titik masuk utama program saat dijalankan lewat `python src/gui.py`
def main():
    root = tk.Tk(); buat_gui(root); root.mainloop()
if __name__ == "__main__": main()
