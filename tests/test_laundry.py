import pytest
from src.laundry import (
    hitung_total_bayar,
    cek_diskon_member,
    validasi_kode_transaksi,
)

def test_hitung_total_bayar_valid():
    assert hitung_total_bayar(5.0, "cuci_komplit") == 35000
    assert hitung_total_bayar(3.0, "setrika_saja") == 15000

def test_hitung_total_bayar_berat_tidak_valid():
    with pytest.raises(ValueError):
        hitung_total_bayar(0, "cuci_komplit")

def test_hitung_total_bayar_layanan_tidak_valid():
    with pytest.raises(ValueError):
        hitung_total_bayar(2.0, "cuci_kilat")

def test_cek_diskon_member():
    assert cek_diskon_member(40000, True) == 36000
    assert cek_diskon_member(20000, True) == 20000
    assert cek_diskon_member(40000, False) == 40000

def test_validasi_kode_transaksi():
    assert validasi_kode_transaksi("TRX-102") is True
    assert validasi_kode_transaksi("ORD-102") is False