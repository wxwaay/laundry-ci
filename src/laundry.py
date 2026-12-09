TARIF_LAYANAN = {
    "cuci_komplit": 9000,
    "setrika_saja": 5000,
    "cuci_kering": 6000,
}

def hitung_total_bayar(berat_kg: float, layanan: str) -> int:
    if berat_kg <= 0:
        raise ValueError("Berat cucian harus lebih dari 0 kg")
    if layanan not in TARIF_LAYANAN:
        raise ValueError("Jenis layanan tidak tersedia")
    return int(berat_kg * TARIF_LAYANAN[layanan])

def cek_diskon_member(total_bayar: int, is_member: bool) -> int:
    if is_member and total_bayar >= 30000:
        return int(total_bayar * 0.9)  # Diskon 10%
    return total_bayar

def validasi_kode_transaksi(kode: str) -> bool:
    return kode.startswith("TRX-") and len(kode) >= 7