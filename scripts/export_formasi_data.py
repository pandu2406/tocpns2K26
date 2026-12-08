import json
import os
import openpyxl

EXCEL_PATH = r"C:\Users\Pandu\.gemini\antigravity\scratch\cpns-2026-mapping\output\Pemetaan_Formasi_CPNS_2026.xlsx"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(OUT_DIR, exist_ok=True)


def normalize_jenjang(raw_val):
    s = str(raw_val or "").strip().upper()
    if not s:
        return "Lainnya"
    if "SLTA" in s or "SMA" in s or "SMK" in s:
        return "SLTA / SMA / SMK"
    if "S-3" in s or "S3" in s or "SUBSPESIALIS" in s or "S-2" in s or "S2" in s or "SPESIALIS" in s:
        return "S-2 / Spesialis / S-3"
    if "PROFESI" in s:
        return "Profesi"
    if "D-III" in s or "D3" in s:
        return "D-III"
    if "S-1" in s or "S1" in s or "D-IV" in s or "D4" in s:
        return "D-IV / S-1"
    return "Lainnya"


def safe_int(v):
    if v is None or v == "":
        return 0
    if isinstance(v, (int, float)):
        return int(v)
    try:
        return int(str(v).replace(",", "").strip())
    except Exception:
        return 0


def safe_str(v):
    if v is None:
        return ""
    return str(v).strip()


def read_sheet_dicts(wb, sheet_name):
    ws = wb[sheet_name]
    rows_iter = ws.iter_rows(values_only=True)
    headers = [safe_str(h) for h in next(rows_iter)]
    out = []
    for r in rows_iter:
        if not any(r):
            continue
        obj = {}
        for idx, h in enumerate(headers):
            obj[h] = r[idx] if idx < len(r) else None
        out.append(obj)
    return out


def main():
    print(f"Reading {EXCEL_PATH} ...")
    wb = openpyxl.load_workbook(EXCEL_PATH, read_only=True, data_only=True)

    ringkasan = []
    for r in read_sheet_dicts(wb, "Ringkasan_Instansi"):
        ringkasan.append({
            "instansi": safe_str(r.get("Instansi")),
            "tahun": safe_str(r.get("Tahun Dokumen")),
            "dasar": safe_str(r.get("Dasar KepmenPANRB / Pengumuman")),
            "totalResmi": safe_int(r.get("Total Formasi Resmi")),
            "totalTerekstrak": safe_int(r.get("Total Terekstrak")),
            "umum": safe_int(r.get("Umum")),
            "cumlaude": safe_int(r.get("Cumlaude")),
            "disabilitas": safe_int(r.get("Disabilitas")),
            "papua": safe_int(r.get("Putra/Putri Papua")),
            "jumlahBaris": safe_int(r.get("Jumlah Baris Data")),
            "jabatanUnik": safe_int(r.get("Jabatan Unik")),
            "unitUnik": safe_int(r.get("Unit Penempatan Unik")),
            "pgUmum": safe_str(r.get("Passing Grade Umum 2026")),
            "cutoff2024": safe_str(r.get("Historis Cutoff SKD 2024 (P/L)")),
            "minSkd2024": safe_int(r.get("Min. Range SKD 2024")) if r.get("Min. Range SKD 2024") is not None else None,
            "targetAman2026": safe_str(r.get("Estimasi Target Aman SKD 2026 (+10%)")),
            "polaPenempatan": safe_str(r.get("Ringkasan Pola Penempatan")),
            "sumberFile": safe_str(r.get("Sumber File")),
        })

    passing_grade = []
    for r in read_sheet_dicts(wb, "Passing_Grade_dan_Skor_SKD"):
        passing_grade.append({
            "bagian": safe_str(r.get("Bagian / Kelompok")),
            "kategori": safe_str(r.get("Kategori Kebutuhan / Instansi")),
            "twkMin": safe_str(r.get("TWK Min.")),
            "tiuMin": safe_str(r.get("TIU Min.")),
            "tkpMin": safe_str(r.get("TKP Min.")),
            "kumulatifMin": safe_str(r.get("Total Kumulatif Min. / Cutoff 2024")),
            "batasAngka": r.get("Batas Min. Acuan (Angka)"),
            "targetAman": safe_str(r.get("Estimasi Target Aman SKD 2026 (+10%)")),
            "keterangan": safe_str(r.get("Keterangan & Ketentuan (KepmenPANRB 674/2026 & Acuan Historis 2024 + 10%)")),
        })

    kemenkeu_ref = []
    for r in read_sheet_dicts(wb, "KEMENKEU_Ref_Eselon_I"):
        kemenkeu_ref.append({
            "instansi": safe_str(r.get("Instansi")),
            "tahun": safe_str(r.get("Tahun Dokumen")),
            "nomorSk": safe_str(r.get("Nomor Pengumuman / SK")),
            "jabatan": safe_str(r.get("Jabatan")),
            "jenjang": safe_str(r.get("Jenjang")),
            "kualifikasi": safe_str(r.get("Kualifikasi Pendidikan")),
            "eselon1": safe_str(r.get("Unit Eselon I / Wilayah / Kelompok")),
            "unitPenempatan": safe_str(r.get("Unit Penempatan")),
            "wilayah": safe_str(r.get("Wilayah / Provinsi Lokasi")),
            "umum": safe_int(r.get("Umum")),
            "cumlaude": safe_int(r.get("Cumlaude")),
            "disabilitas": safe_int(r.get("Disabilitas")),
            "papua": safe_int(r.get("Putra/Putri Papua")),
            "kalimantan": safe_int(r.get("Putra/Putri Kalimantan")),
            "total": safe_int(r.get("Total Formasi")),
            "catatan": safe_str(r.get("Catatan")),
            "sumberFile": safe_str(r.get("Sumber File")),
        })

    inventaris = []
    for r in read_sheet_dicts(wb, "Inventaris_File_Drive"):
        inventaris.append({
            "folder": safe_str(r.get("Folder / Subfolder")),
            "namaFile": safe_str(r.get("Nama File")),
            "tipe": safe_str(r.get("Tipe")),
            "driveId": safe_str(r.get("Google Drive ID")),
            "kategori": safe_str(r.get("Kategori")),
            "keterangan": safe_str(r.get("Keterangan Isi")),
        })

    master = []
    instansi_set = set()
    jenjang_set = set()
    total_formasi_sum = 0
    for r in read_sheet_dicts(wb, "Master_Formasi_Penempatan"):
        inst = safe_str(r.get("Instansi"))
        jenj = safe_str(r.get("Jenjang"))
        jg = normalize_jenjang(jenj)
        tot = safe_int(r.get("Total Formasi"))
        instansi_set.add(inst)
        jenjang_set.add(jg)
        total_formasi_sum += tot
        master.append({
            "instansi": inst,
            "tahun": safe_str(r.get("Tahun Dokumen")),
            "nomorSk": safe_str(r.get("Nomor Pengumuman / SK")),
            "jabatan": safe_str(r.get("Jabatan")),
            "jenjang": jenj,
            "jenjangGroup": jg,
            "kualifikasi": safe_str(r.get("Kualifikasi Pendidikan")),
            "eselon1": safe_str(r.get("Unit Eselon I / Wilayah / Kelompok")),
            "unit": safe_str(r.get("Unit Penempatan")),
            "wilayah": safe_str(r.get("Wilayah / Provinsi Lokasi")),
            "umum": safe_int(r.get("Umum")),
            "cumlaude": safe_int(r.get("Cumlaude")),
            "disabilitas": safe_int(r.get("Disabilitas")),
            "papua": safe_int(r.get("Putra/Putri Papua")),
            "kalimantan": safe_int(r.get("Putra/Putri Kalimantan")),
            "total": tot,
            "gaji": safe_str(r.get("Rentang Penghasilan")),
            "catatan": safe_str(r.get("Catatan")),
            "sumber": safe_str(r.get("Sumber File")),
        })

    rekap = []
    for r in read_sheet_dicts(wb, "Rekap_Penempatan"):
        rekap.append({
            "instansi": safe_str(r.get("Instansi")),
            "eselon1": safe_str(r.get("Unit Eselon I / Wilayah / Kelompok")),
            "unit": safe_str(r.get("Unit Penempatan")),
            "wilayah": safe_str(r.get("Wilayah / Provinsi Lokasi")),
            "total": safe_int(r.get("Total Formasi")),
            "umum": safe_int(r.get("Umum")),
            "cumlaude": safe_int(r.get("Cumlaude")),
            "disabilitas": safe_int(r.get("Disabilitas")),
            "papua": safe_int(r.get("Putra/Putri Papua")),
            "jumlahJabatan": safe_int(r.get("Jumlah Jenis Jabatan")),
            "daftarJabatan": safe_str(r.get("Daftar Jabatan")),
        })

    overview_payload = {
        "totals": {
            "instansiCount": len(ringkasan),
            "masterRows": len(master),
            "rekapRows": len(rekap),
            "totalFormasi": total_formasi_sum,
            "kemenkeuRefRows": len(kemenkeu_ref),
            "inventarisRows": len(inventaris),
        },
        "facets": {
            "instansi": sorted(x for x in instansi_set if x),
            "jenjangGroups": [
                "SLTA / SMA / SMK",
                "D-III",
                "D-IV / S-1",
                "Profesi",
                "S-2 / Spesialis / S-3",
                "Lainnya",
            ],
        },
        "ringkasanInstansi": ringkasan,
        "passingGrade": passing_grade,
        "kemenkeuRefEselonI": kemenkeu_ref,
        "inventarisDrive": inventaris,
    }

    with open(os.path.join(OUT_DIR, "formasi_overview.json"), "w", encoding="utf-8") as f:
        json.dump(overview_payload, f, ensure_ascii=False)
    with open(os.path.join(OUT_DIR, "formasi_master.json"), "w", encoding="utf-8") as f:
        json.dump(master, f, ensure_ascii=False)
    with open(os.path.join(OUT_DIR, "formasi_rekap.json"), "w", encoding="utf-8") as f:
        json.dump(rekap, f, ensure_ascii=False)

    print(
        f"Exported successfully: {len(ringkasan)} instansi, {len(master)} master rows ({total_formasi_sum} formasi), "
        f"{len(rekap)} rekap rows, {len(passing_grade)} PG rows, {len(kemenkeu_ref)} kemenkeu ref, {len(inventaris)} drive files."
    )


if __name__ == "__main__":
    main()
