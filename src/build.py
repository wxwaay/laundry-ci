import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from src.laundry import TARIF_LAYANAN


def format_rp(nominal: int) -> str:
    return f"Rp {nominal:,}".replace(",", ".")


def build_site() -> None:
    dist_dir = Path("dist")
    dist_dir.mkdir(exist_ok=True)

    commit_sha = os.environ.get("GITHUB_SHA", "local")[:7]
    wib = timezone(timedelta(hours=7))
    build_time = datetime.now(wib).strftime("%d %b %Y, %H:%M WIB")
    tarif_json = json.dumps(TARIF_LAYANAN)

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Kalkulator Laundry Kiloan — CI/CD Live</title>
  <style>
    * {{ box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }}
    body {{
      margin: 0; min-height: 100vh; display: flex; align-items: center;
      justify-content: center; background: #0f172a; color: #e2e8f0; padding: 20px;
    }}
    .card {{
      width: 100%; max-width: 460px; background: #1e293b; border: 1px solid #334155;
      border-radius: 16px; padding: 28px; box-shadow: 0 20px 40px rgba(0,0,0,0.4);
    }}
    .badge {{
      display: inline-block; background: rgba(16,185,129,0.15); color: #34d399;
      border: 1px solid #10b981; border-radius: 999px; font-size: 12px;
      padding: 4px 12px; font-weight: 600; margin-bottom: 12px;
    }}
    h1 {{ margin: 0 0 6px; font-size: 22px; color: #f8fafc; }}
    .subtitle {{ margin: 0 0 20px; font-size: 13px; color: #94a3b8; }}
    label {{ display: block; font-size: 13px; margin: 14px 0 6px; color: #cbd5e1; }}
    input[type="number"], input[type="text"], select {{
      width: 100%; padding: 10px 12px; border-radius: 8px;
      border: 1px solid #475569; background: #0f172a; color: #f8fafc; font-size: 14px;
    }}
    .checkbox-row {{ display: flex; align-items: center; gap: 8px; margin-top: 14px; font-size: 13px; }}
    button {{
      width: 100%; margin-top: 18px; padding: 12px; border: none; border-radius: 8px;
      background: #2563eb; color: #fff; font-size: 15px; font-weight: 600; cursor: pointer;
    }}
    button:hover {{ background: #1d4ed8; }}
    .result {{
      margin-top: 18px; padding: 14px; border-radius: 10px; background: #0f172a;
      border: 1px solid #334155; font-size: 14px; line-height: 1.7; display: none;
    }}
    .err {{ color: #f87171; }}
    .ok {{ color: #34d399; font-weight: 600; }}
    .footer {{
      margin-top: 20px; padding-top: 14px; border-top: 1px solid #334155;
      font-size: 11px; color: #94a3b8; text-align: center;
    }}
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">LIVE • GitHub Actions CD</span>
    <h1>Kalkulator Laundry Kiloan</h1>
    <p class="subtitle">Wahyu Setyawan (06.2025.1.82010) — Komputasi Awan P</p>

    <label for="kode">Kode Transaksi (contoh: TRX-102)</label>
    <input type="text" id="kode" value="TRX-102" placeholder="TRX-xxx" />

    <label for="berat">Berat Cucian (kg)</label>
    <input type="number" id="berat" value="5" min="0.5" step="0.5" />

    <label for="layanan">Jenis Layanan</label>
    <select id="layanan">
      <option value="cuci_komplit">Cuci Komplit — {format_rp(TARIF_LAYANAN["cuci_komplit"])}/kg</option>
      <option value="setrika_saja">Setrika Saja — {format_rp(TARIF_LAYANAN["setrika_saja"])}/kg</option>
      <option value="cuci_kering">Cuci Kering — {format_rp(TARIF_LAYANAN["cuci_kering"])}/kg</option>
    </select>

    <div class="checkbox-row">
      <input type="checkbox" id="member" />
      <label for="member" style="margin:0;">Pelanggan Member (diskon 10% min. Rp 30.000)</label>
    </div>

    <button onclick="hitung()">Hitung Total Bayar</button>

    <div id="hasil" class="result"></div>

    <div class="footer">
      Versi Deploy Commit: <strong>{commit_sha}</strong><br />
      Build Time: {build_time}
    </div>
  </div>

  <script>
    const TARIF = {tarif_json};
    function addRow(parent, text, cls) {{
      const el = document.createElement("div");
      el.textContent = text;
      if (cls) el.className = cls;
      parent.appendChild(el);
    }}
    function hitung() {{
      const kode = document.getElementById("kode").value.trim();
      const berat = parseFloat(document.getElementById("berat").value);
      const layanan = document.getElementById("layanan").value;
      const isMember = document.getElementById("member").checked;
      const box = document.getElementById("hasil");
      box.replaceChildren();
      box.style.display = "block";

      if (!kode.startsWith("TRX-") || kode.length < 7) {{
        addRow(box, "Kode transaksi tidak valid (diawali TRX- dan min. 7 karakter).", "err");
        return;
      }}
      if (isNaN(berat) || berat <= 0) {{
        addRow(box, "Berat cucian harus lebih dari 0 kg.", "err");
        return;
      }}

      const subtotal = Math.trunc(berat * TARIF[layanan]);
      const diskon = isMember && subtotal >= 30000;
      const total = diskon ? Math.trunc(subtotal * 0.9) : subtotal;

      addRow(box, "Kode: " + kode);
      addRow(box, "Subtotal: Rp " + subtotal.toLocaleString("id-ID"));
      addRow(box, "Diskon Member: " + (diskon ? "10% (Aktif)" : "Tidak ada"));
      addRow(box, "Total Bayar: Rp " + total.toLocaleString("id-ID"), "ok");
    }}
  </script>
</body>
</html>
"""
    (dist_dir / "index.html").write_text(html, encoding="utf-8")
    print(f"Build sukses: dist/index.html (commit {commit_sha})")


if __name__ == "__main__":
    build_site()