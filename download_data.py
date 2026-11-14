"""Download the open data for Challenge 3 (tourist housing, VUT) into ./data/reto3/.

These files are not versioned: they are large and the GVA registry lists
individual dwellings (address and cadastral reference).

Sources:
  - GVA open data, registry of tourist dwellings in the Valencian Community
    https://dadesobertes.gva.es/dataset/tur-gestur-vt
  - INE, experimental statistics on tourist dwellings
    https://www.ine.es/experimental/viv_turistica/exp_viv_turistica_tablas.htm
    table 39363 (dwellings and places) and table 39366 (% of total dwellings)

Note: both sources are updated periodically, so the files you download may
contain newer periods/records than the ones used in the original analysis.
"""
import urllib.request
from pathlib import Path

FILES = {
    "lista-de-viviendas-turisticas.csv":
        "https://dadesobertes.gva.es/dataset/758f8f8e-c5af-4622-b268-a6c591710a51/resource/"
        "b1bdc28e-9813-422a-ab7a-63c21290493d/download/lista-de-viviendas-turisticas.csv",
    "ine_vut.csv": "https://www.ine.es/jaxiT3/files/t/es/csv_bdsc/39363.csv?nocab=1",
    "porcentaje_ine_vut.csv": "https://www.ine.es/jaxiT3/files/t/es/csv_bdsc/39366.csv?nocab=1",
    "exp_viv_turistica_tabla5_NOV2025.xlsx":
        "https://www.ine.es/experimental/viv_turistica/exp_viv_turistica_tabla5_NOV2025.xlsx",
}


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "data" / "reto3"
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        target = out_dir / name
        if target.exists():
            print(f"[skip] {name} already exists")
            continue
        print(f"[get ] {name} ...", flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data download script)"})
        with urllib.request.urlopen(req) as resp, open(target, "wb") as f:
            f.write(resp.read())
        print(f"       {target.stat().st_size / 1e6:.1f} MB")
    print(f"Done. Files in {out_dir}")


if __name__ == "__main__":
    main()
