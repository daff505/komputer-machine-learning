import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    layout="wide",
    page_title="Computer Architecture ANALYZER",
    page_icon="🖥️",
)


def format_rupiah(nominal):
    return f"Rp{nominal:,.0f}".replace(",", ".")


def klasifikasi_status(persen):
    if persen >= 85:
        return "Critical"
    if persen >= 70:
        return "Warning"
    return "Normal"


def buat_tabel_dict(daftar_baris):
    if not daftar_baris:
        return {}
    kolom = list(daftar_baris[0].keys())
    return {k: [baris[k] for baris in daftar_baris] for k in kolom}


def terapkan_preset(nama_preset):
    preset_map = {
        "Ringan": (20, 30, 15, 25),
        "Sedang": (65, 75, 50, 70),
        "Berat": (95, 90, 88, 92),
    }
    if nama_preset in preset_map:
        cpu, ram, storage, gpu = preset_map[nama_preset]
        st.session_state["cpu_usage"] = cpu
        st.session_state["ram_usage"] = ram
        st.session_state["storage_usage"] = storage
        st.session_state["gpu_usage"] = gpu


def inisialisasi_state():
    defaults = {
        "cpu_usage": 65,
        "ram_usage": 92,
        "storage_usage": 38,
        "gpu_usage": 78,
    }
    for kunci, nilai in defaults.items():
        if kunci not in st.session_state:
            st.session_state[kunci] = nilai


def tampilkan_header():
    st.title("🖥️ Computer Architecture ANALYZER")
    st.caption(
        "Project Akhir Arsitektur dan Organisasi Komputer | Komputer Machine Learning"
    )
    st.markdown(
        "Platform analitik interaktif untuk membedah arsitektur komputasi Machine Learning, "
        "memetakan jalur interkoneksi I/O, mendeteksi potensi bottleneck secara presisi, "
        "dan merancang rekomendasi konfigurasi hardware optimal sesuai anggaran."
    )
    st.info(
        "Seluruh angka performa, spesifikasi contoh dan harga adalah data simulasi, bukan monitoring langsung."
    )


def tampilkan_footer(nama, nim):
    nama_tampil = nama.strip() if nama.strip() else "Mahasiswa"
    nim_tampil = nim.strip() if nim.strip() else "-"
    st.markdown("---")
    st.caption(f"Developed by {nama_tampil} ({nim_tampil}) | Python & Streamlit")


def daftar_alternatif(anggaran):
    kandidat = [
        {
            "Nama": "Hemat",
            "CPU": "AMD Ryzen 5 7600",
            "Core": 6,
            "RAM (GB)": 16,
            "SSD (GB)": 512,
            "GPU": "NVIDIA RTX 4060 8GB",
            "Harga_num": 15500000,
        },
        {
            "Nama": "Seimbang",
            "CPU": "Intel Core i7-13700K",
            "Core": 12,
            "RAM (GB)": 32,
            "SSD (GB)": 1000,
            "GPU": "NVIDIA RTX 4070 12GB",
            "Harga_num": 19800000,
        },
        {
            "Nama": "Performa",
            "CPU": "AMD Ryzen 9 7950X",
            "Core": 16,
            "RAM (GB)": 64,
            "SSD (GB)": 2000,
            "GPU": "NVIDIA RTX 4080 16GB",
            "Harga_num": 31500000,
        },
    ]
    hasil = []
    for item in kandidat:
        status = (
            "Sesuai anggaran"
            if item["Harga_num"] <= anggaran
            else "Melebihi anggaran"
        )
        hasil.append(
            {
                "Nama": item["Nama"],
                "CPU": item["CPU"],
                "Core": item["Core"],
                "RAM (GB)": item["RAM (GB)"],
                "SSD (GB)": item["SSD (GB)"],
                "GPU": item["GPU"],
                "Harga": format_rupiah(item["Harga_num"]),
                "Status anggaran": status,
                "_harga": item["Harga_num"],
            }
        )
    return hasil


def tampilkan_status_bottleneck(cpu, ram, storage, gpu):
    ada_masalah = False
    if ram > 85:
        st.error(
            "Bottleneck pada RAM: kapasitas memori tidak cukup untuk batch/dataset Machine Learning."
        )
        ada_masalah = True
    if gpu > 85:
        st.warning(
            "GPU menjadi bottleneck pada komputasi tensor: pertimbangkan upgrade GPU/VRAM."
        )
        ada_masalah = True
    if cpu > 85:
        st.warning(
            "CPU bottleneck pada preprocessing/data loading dataset."
        )
        ada_masalah = True
    if storage > 85:
        st.warning(
            "Storage I/O bottleneck saat membaca dataset besar atau menyimpan checkpoint model."
        )
        ada_masalah = True

    if not ada_masalah:
        if cpu < 70 and ram < 70 and storage < 70 and gpu < 70:
            st.success(
                "Tidak ada bottleneck signifikan pada workload Komputer Machine Learning."
            )
        else:
            st.info(
                "Beban komponen berada pada kategori menengah (70%-85%). Pantau penggunaan saat ukuran batch atau model meningkat."
            )


def halaman_dashboard(
    nama, nim, kelas, anggota, cpu, ram, storage, gpu, anggaran, workload_pilih
):
    nama_tampil = nama.strip() if nama.strip() else "Belum diisi"
    nim_tampil = nim.strip() if nim.strip() else "-"
    kelas_tampil = kelas.strip() if kelas.strip() else "-"
    anggota_tampil = anggota.strip() if anggota.strip() else "-"

    st.markdown(f"**{nama_tampil} | {nim_tampil}**")
    st.caption(
        f"Kelas: {kelas_tampil} | Anggota kelompok: {anggota_tampil} | "
        f"Workload: {workload_pilih} | Anggaran: {format_rupiah(anggaran)}"
    )

    komponen = [
        ("CPU (Preprocessing)", cpu),
        ("RAM (Dataset & Batch)", ram),
        ("Storage NVMe", storage),
        ("GPU (Training/Inference)", gpu),
    ]
    kolom = st.columns(4)
    for idx, (label, nilai) in enumerate(komponen):
        with kolom[idx]:
            st.metric(
                label=label,
                value=f"{nilai}%",
                delta=klasifikasi_status(nilai),
                delta_color="inverse" if nilai >= 70 else "normal",
            )
            st.progress(nilai / 100)

    st.subheader("Grafik performa hardware")
    data_grafik = {
        "Komponen": ["CPU", "RAM", "Storage", "GPU"],
        "Penggunaan (%)": [cpu, ram, storage, gpu],
    }
    st.bar_chart(data_grafik, x="Komponen", y="Penggunaan (%)")

    st.subheader("Hasil analisis")
    tampilkan_status_bottleneck(cpu, ram, storage, gpu)


def halaman_kebutuhan_sistem(anggaran, pengguna, ram_min, storage_min, workload_pilih):
    st.subheader("Identifikasi kebutuhan sistem")
    baris = [
        {"Parameter": "Studi Kasus", "Keterangan": "Komputer Machine Learning"},
        {"Parameter": "Pengguna / Job bersamaan", "Keterangan": str(pengguna)},
        {
            "Parameter": "Workload",
            "Keterangan": f"Tensor & Matrix Computation, {workload_pilih}",
        },
        {"Parameter": "Anggaran", "Keterangan": format_rupiah(anggaran)},
        {"Parameter": "RAM minimum", "Keterangan": f"{ram_min} GB"},
        {"Parameter": "Storage minimum", "Keterangan": f"{storage_min} GB"},
        {"Parameter": "Core minimum", "Keterangan": "8 Core"},
        {"Parameter": "GPU VRAM minimum", "Keterangan": "12 GB GDDR6X"},
    ]
    st.table(buat_tabel_dict(baris))

    st.write(
        "Sistem Machine Learning menuntut komputasi paralel CPU core dan GPU, bandwidth memori tinggi, serta penyimpanan cepat untuk dataset."
    )
    st.write(
        "RAM menyimpan dataset dan batch, GPU mempercepat training/inference, storage menyimpan dataset dan checkpoint model."
    )


def halaman_spesifikasi_hardware():
    st.subheader("Spesifikasi konfigurasi awal")
    baris = [
        {
            "Komponen": "CPU",
            "Spesifikasi": "Intel Core i7-13700K / AMD Ryzen 9 7900X",
        },
        {"Komponen": "Arsitektur", "Spesifikasi": "x86-64"},
        {"Komponen": "Core / Thread", "Spesifikasi": "12 / 24"},
        {"Komponen": "Clock", "Spesifikasi": "3.8 - 5.4 GHz"},
        {
            "Komponen": "Cache L1",
            "Spesifikasi": "Per core 32 KB Instruksi + 48 KB Data",
        },
        {"Komponen": "Cache L2", "Spesifikasi": "12 MB"},
        {"Komponen": "Cache L3", "Spesifikasi": "36 MB"},
        {"Komponen": "RAM", "Spesifikasi": "32 GB DDR5"},
        {"Komponen": "Storage", "Spesifikasi": "SSD NVMe 1 TB PCIe 4.0"},
        {"Komponen": "Kecepatan baca/tulis", "Spesifikasi": "5000 / 4000 MB/s"},
        {"Komponen": "GPU", "Spesifikasi": "NVIDIA RTX 4070 12GB GDDR6X"},
    ]
    st.table(buat_tabel_dict(baris))
    st.write(
        "Cache L1 paling dekat dengan core, L2 menyimpan data tambahan, dan L3 digunakan bersama antar core."
    )


def halaman_io_interconnection():
    st.subheader("Hubungan antar komponen")
    diagram_html = """
    <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:14px;font-family:sans-serif;">
      <svg viewBox="0 0 760 270" width="100%" style="max-width:760px;display:block;margin:auto;">
        <defs>
          <marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
            <path d="M0,0 L6,3 L0,6 Z" fill="#475569"/>
          </marker>
        </defs>
        <line x1="380" y1="58" x2="155" y2="120" stroke="#2563eb" stroke-width="2.2" marker-end="url(#arrow)"/>
        <line x1="380" y1="58" x2="380" y2="120" stroke="#0284c7" stroke-width="2.2" marker-end="url(#arrow)"/>
        <line x1="380" y1="58" x2="585" y2="120" stroke="#0f766e" stroke-width="2.2" marker-end="url(#arrow)"/>
        <line x1="585" y1="168" x2="420" y2="215" stroke="#64748b" stroke-width="1.8" marker-end="url(#arrow)"/>
        <line x1="585" y1="168" x2="585" y2="215" stroke="#64748b" stroke-width="1.8" marker-end="url(#arrow)"/>
        <line x1="585" y1="168" x2="700" y2="215" stroke="#64748b" stroke-width="1.8" marker-end="url(#arrow)"/>

        <text x="210" y="82" font-size="11" fill="#1e40af" font-weight="600">Memory Bus</text>
        <text x="390" y="95" font-size="11" fill="#0369a1" font-weight="600">PCIe x16 / x4</text>
        <text x="495" y="82" font-size="11" fill="#0f766e" font-weight="600">PCIe / DMI</text>

        <rect x="310" y="12" width="140" height="46" rx="8" fill="#dbeafe" stroke="#2563eb" stroke-width="1.5"/>
        <text x="380" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">CPU</text>

        <rect x="75" y="120" width="160" height="46" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
        <text x="155" y="148" text-anchor="middle" font-size="13" font-weight="600" fill="#1e40af">RAM (DDR5)</text>

        <rect x="295" y="120" width="170" height="46" rx="8" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
        <text x="380" y="148" text-anchor="middle" font-size="13" font-weight="600" fill="#0c4a6e">GPU / SSD NVMe</text>

        <rect x="515" y="120" width="140" height="46" rx="8" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.5"/>
        <text x="585" y="148" text-anchor="middle" font-size="13" font-weight="600" fill="#134e4a">Chipset</text>

        <rect x="355" y="215" width="130" height="40" rx="8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>
        <text x="420" y="240" text-anchor="middle" font-size="12" font-weight="600" fill="#334155">SATA</text>

        <rect x="520" y="215" width="130" height="40" rx="8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>
        <text x="585" y="240" text-anchor="middle" font-size="12" font-weight="600" fill="#334155">USB</text>

        <rect x="665" y="215" width="85" height="40" rx="8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>
        <text x="707" y="240" text-anchor="middle" font-size="12" font-weight="600" fill="#334155">Ethernet</text>
      </svg>
    </div>
    """
    components.html(diagram_html, height=295)

    baris = [
        {"Interconnection": "Memory Bus", "Fungsi": "CPU - RAM (transfer batch dataset)"},
        {"Interconnection": "PCIe", "Fungsi": "GPU / NVMe / Akselerator"},
        {"Interconnection": "SATA", "Fungsi": "HDD / SSD SATA (arsip dataset)"},
        {"Interconnection": "USB", "Fungsi": "Perangkat eksternal"},
        {"Interconnection": "Ethernet", "Fungsi": "Koneksi jaringan & dataset server"},
    ]
    st.table(buat_tabel_dict(baris))
    st.write(
        "Ethernet menghubungkan storage eksternal berbasis jaringan / dataset server."
    )


def halaman_analisis_performa(cpu, ram, storage, gpu):
    st.subheader("Analisis performa")
    komponen = [
        ("CPU", cpu),
        ("RAM", ram),
        ("Storage", storage),
        ("GPU", gpu),
    ]
    for label, nilai in komponen:
        st.write(f"**{label}**: {nilai}% ({klasifikasi_status(nilai)})")
        st.progress(nilai / 100)

    st.subheader("Grafik performa hardware")
    st.bar_chart(
        {
            "Komponen": ["CPU", "RAM", "Storage", "GPU"],
            "Penggunaan (%)": [cpu, ram, storage, gpu],
        },
        x="Komponen",
        y="Penggunaan (%)",
    )

    st.subheader("Perbandingan tiga skenario")
    skenario = [
        {
            "Skenario": "Hemat",
            "CPU (%)": 78,
            "RAM (%)": 88,
            "Storage (%)": 62,
            "GPU (%)": 85,
        },
        {
            "Skenario": "Seimbang",
            "CPU (%)": 60,
            "RAM (%)": 68,
            "Storage (%)": 42,
            "GPU (%)": 65,
        },
        {
            "Skenario": "Maksimal",
            "CPU (%)": 38,
            "RAM (%)": 45,
            "Storage (%)": 28,
            "GPU (%)": 44,
        },
    ]
    st.table(buat_tabel_dict(skenario))
    st.bar_chart(
        buat_tabel_dict(skenario),
        x="Skenario",
        y=["CPU (%)", "RAM (%)", "Storage (%)", "GPU (%)"],
    )

    rata_rata = (cpu + ram + storage + gpu) / 4
    st.info(
        f"Rata-rata utilisasi hardware untuk beban kerja Machine Learning saat ini adalah {rata_rata:.1f}%. "
        f"Komponen dengan beban tertinggi: {max(komponen, key=lambda x: x[1])[0]}."
    )


def halaman_bottleneck(cpu, ram, storage, gpu):
    st.subheader("Analisis Bottleneck Otomatis")

    if ram > 85:
        st.error(
            "Bottleneck pada RAM: kapasitas memori tidak cukup untuk batch/dataset."
        )
    elif gpu > 85:
        st.warning(
            "GPU menjadi bottleneck: pertimbangkan upgrade GPU/VRAM."
        )
    elif cpu > 85:
        st.warning("CPU bottleneck pada preprocessing/data loading.")
    elif storage > 85:
        st.warning("Storage I/O bottleneck.")
    elif cpu < 70 and ram < 70 and storage < 70 and gpu < 70:
        st.success("Tidak ada bottleneck signifikan.")
    else:
        st.info(
            "Tidak ditemukan bottleneck kritis (>85%), namun terdapat komponen pada rentang Warning (70%-85%)."
        )

    komponen = [
        ("RAM", ram, "Tambah kapasitas RAM DDR5 atau perkecil ukuran batch."),
        ("GPU", gpu, "Upgrade GPU dengan VRAM lebih besar atau gunakan mixed precision."),
        ("CPU", cpu, "Tingkatkan jumlah core CPU dan optimalkan worker data loader."),
        ("Storage", storage, "Gunakan SSD NVMe PCIe 4.0 untuk mempercepat pembacaan dataset."),
    ]
    perlu_upgrade = [item for item in komponen if item[1] >= 70]
    st.write("**Rekomendasi komponen yang perlu ditingkatkan:**")
    if perlu_upgrade:
        for nama_k, nilai_k, saran in sorted(
            perlu_upgrade, key=lambda x: x[1], reverse=True
        ):
            st.write(f"- **{nama_k} ({nilai_k}%)**: {saran}")
    else:
        st.write(
            "- Seluruh komponen berada di bawah 70%; konfigurasi Komputer Machine Learning saat ini memadai."
        )


def halaman_alternatif_arsitektur(anggaran):
    st.subheader("Perbandingan alternatif")
    data = daftar_alternatif(anggaran)
    tabel_tampil = [
        {k: v for k, v in baris.items() if k != "_harga"} for baris in data
    ]
    st.table(buat_tabel_dict(tabel_tampil))

    st.bar_chart(
        {
            "Alternatif": [item["Nama"] for item in data],
            "Harga (Rp)": [item["_harga"] for item in data],
        },
        x="Alternatif",
        y="Harga (Rp)",
    )

    sesuai = [item["Nama"] for item in data if item["_harga"] <= anggaran]
    if sesuai:
        st.write(
            f"Konfigurasi yang sesuai dengan anggaran {format_rupiah(anggaran)}: {', '.join(sesuai)}. "
            "Konfigurasi Seimbang memberikan rasio performa Machine Learning dan biaya terbaik apabila masuk dalam batas anggaran."
        )
    else:
        st.write(
            f"Seluruh alternatif melebihi anggaran {format_rupiah(anggaran)}. Pertimbangkan penyesuaian anggaran atau memilih konfigurasi Hemat."
        )


def halaman_rekomendasi(anggaran, ram_min, storage_min, cpu, ram, storage, gpu):
    st.subheader("Rekomendasi Solusi")
    tampilkan_status_bottleneck(cpu, ram, storage, gpu)

    data = daftar_alternatif(anggaran)
    sesuai_anggaran = [item for item in data if item["_harga"] <= anggaran]
    sesuai_kebutuhan = [
        item
        for item in sesuai_anggaran
        if item["RAM (GB)"] >= ram_min and item["SSD (GB)"] >= storage_min
    ]

    if sesuai_kebutuhan:
        terbaik = sesuai_kebutuhan[-1]
        sisa = anggaran - terbaik["_harga"]
        st.success(
            f"Konfigurasi Komputer Machine Learning terpilih: **{terbaik['Nama']}** ({terbaik['CPU']}, "
            f"RAM {terbaik['RAM (GB)']} GB, SSD {terbaik['SSD (GB)']} GB, {terbaik['GPU']}) "
            f"dengan harga {terbaik['Harga']} (sisa anggaran {format_rupiah(sisa)}). "
            f"Memenuhi kebutuhan minimum RAM {ram_min} GB dan storage {storage_min} GB."
        )
    elif sesuai_anggaran:
        terbaik = sesuai_anggaran[-1]
        sisa = anggaran - terbaik["_harga"]
        st.warning(
            f"Konfigurasi yang masuk anggaran adalah **{terbaik['Nama']}** ({terbaik['Harga']}, "
            f"sisa anggaran {format_rupiah(sisa)}), namun kapasitas RAM ({terbaik['RAM (GB)']} GB) "
            f"atau SSD ({terbaik['SSD (GB)']} GB) belum memenuhi kebutuhan minimum ({ram_min} GB RAM / {storage_min} GB storage)."
        )
    else:
        terbaik = data[0]
        selisih = terbaik["_harga"] - anggaran
        st.warning(
            f"Belum ada alternatif yang masuk anggaran. Pilihan terdekat adalah **{terbaik['Nama']}** "
            f"({terbaik['Harga']}), selisih {format_rupiah(selisih)}."
        )

    st.info(
        "Prioritas upgrade yang disarankan untuk beban kerja Komputer Machine Learning: "
        "RAM -> GPU -> Storage NVMe -> CPU."
    )


def main():
    inisialisasi_state()

    st.sidebar.title("🖥️ Computer Architecture ANALYZER")
    st.sidebar.subheader("Identitas mahasiswa")
    nama = st.sidebar.text_input("Nama", value="", placeholder="Masukkan Nama")
    nim = st.sidebar.text_input("NIM", value="", placeholder="Masukkan NIM")
    kelas = st.sidebar.text_input("Kelas", value="", placeholder="Masukkan Kelas")
    anggota = st.sidebar.text_area(
        "Anggota kelompok",
        value="",
        placeholder="Masukkan nama anggota kelompok",
        height=70,
    )
    st.sidebar.caption("Teknik Informatika S-1 | Universitas Pamulang")

    menu = st.sidebar.radio(
        "Menu",
        [
            "Dashboard",
            "Kebutuhan Sistem",
            "Spesifikasi Hardware",
            "I/O dan Interconnection",
            "Analisis Performa",
            "Bottleneck",
            "Alternatif Arsitektur",
            "Rekomendasi",
        ],
    )

    st.sidebar.subheader("Pengaturan kebutuhan sistem")
    anggaran = st.sidebar.number_input(
        "Anggaran (Rp)", min_value=1000000, value=20000000, step=500000
    )
    pengguna = st.sidebar.number_input(
        "Jumlah pengguna / workload", min_value=1, value=100, step=10
    )
    ram_min = st.sidebar.number_input(
        "Kebutuhan RAM (GB)", min_value=4, value=32, step=4
    )
    storage_min = st.sidebar.number_input(
        "Kebutuhan storage (GB)", min_value=100, value=500, step=100
    )

    workload_pilih = st.sidebar.selectbox(
        "Fokus Workload ML",
        [
            "Training & Inference Model",
            "Deep Learning & Computer Vision",
            "Natural Language Processing",
        ],
    )

    preset_pilih = st.sidebar.selectbox(
        "Preset Skenario Simulasi",
        ["Kustom", "Ringan", "Sedang", "Berat"],
    )
    if st.sidebar.button("Terapkan Preset") and preset_pilih != "Kustom":
        terapkan_preset(preset_pilih)

    cpu = st.sidebar.slider("Penggunaan CPU (%)", 0, 100, key="cpu_usage")
    ram = st.sidebar.slider("Penggunaan RAM (%)", 0, 100, key="ram_usage")
    storage = st.sidebar.slider("Penggunaan Storage (%)", 0, 100, key="storage_usage")
    gpu = st.sidebar.slider("Penggunaan GPU (%)", 0, 100, key="gpu_usage")

    tampilkan_header()

    if menu == "Dashboard":
        halaman_dashboard(
            nama, nim, kelas, anggota, cpu, ram, storage, gpu, anggaran, workload_pilih
        )
    elif menu == "Kebutuhan Sistem":
        halaman_kebutuhan_sistem(
            anggaran, pengguna, ram_min, storage_min, workload_pilih
        )
    elif menu == "Spesifikasi Hardware":
        halaman_spesifikasi_hardware()
    elif menu == "I/O dan Interconnection":
        halaman_io_interconnection()
    elif menu == "Analisis Performa":
        halaman_analisis_performa(cpu, ram, storage, gpu)
    elif menu == "Bottleneck":
        halaman_bottleneck(cpu, ram, storage, gpu)
    elif menu == "Alternatif Arsitektur":
        halaman_alternatif_arsitektur(anggaran)
    elif menu == "Rekomendasi":
        halaman_rekomendasi(anggaran, ram_min, storage_min, cpu, ram, storage, gpu)

    tampilkan_footer(nama, nim)


if __name__ == "__main__":
    main()
