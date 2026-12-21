"""
Netflix Data Analysis - uçtan uca analiz akışı.

Çalıştırma:
    python main.py              # tüm adımlar
    python main.py --no-figures # grafikler hariç (hızlı)
"""
import argparse
import time

from src import analysis, config
from src.cleaning import clean, cleaning_summary
from src.data_loader import data_quality_report, load_raw
from src.report import write_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Netflix kataloğu analizi")
    parser.add_argument("--no-figures", action="store_true", help="Grafikleri üretme")
    args = parser.parse_args()
    start = time.perf_counter()

    print("📥 [1/5] Veri yükleniyor...")
    raw = load_raw()
    print(f"   {len(raw):,} kayıt, {raw.shape[1]} sütun")

    print("🔎 [2/5] Veri kalitesi kontrol ediliyor...")
    quality = data_quality_report(raw)
    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    quality.to_csv(config.TABLES_DIR / "veri_kalitesi.csv", encoding="utf-8")
    worst = quality.sort_values("eksik_yuzde", ascending=False).head(3)
    for col, row in worst.iterrows():
        print(f"   {col:<12} %{row['eksik_yuzde']:.1f} eksik")

    print("🧹 [3/5] Veri temizleniyor...")
    df = clean(raw)
    info = cleaning_summary(raw, df)
    config.PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(config.PROCESSED_DATA_PATH, index=False, encoding="utf-8")
    print(f"   {config.PROCESSED_DATA_PATH.relative_to(config.ROOT_DIR)}")

    if not args.no_figures:
        from src.visualization import create_all_figures
        print("📊 [4/5] Grafikler oluşturuluyor...")
        paths = create_all_figures(df)
        print(f"   {len(paths)} grafik -> reports/figures/")
    else:
        print("⏭️  [4/5] Grafikler atlandı")

    print("📝 [5/5] Rapor yazılıyor...")
    write_report(df, info)
    print("   reports/analysis_report.md + reports/tables/*.csv")

    ov = analysis.overview(df)
    tr = analysis.country_spotlight(df, "Turkey")
    print("\n" + "=" * 56)
    print(" NETFLIX KATALOĞU – ÖZET")
    print("=" * 56)
    print(f" Toplam içerik        : {ov['toplam_icerik']:,}")
    print(f" Film / Dizi          : {ov['film']:,} / {ov['dizi']:,}")
    print(f" Ülke / Tür sayısı    : {ov['ulke_sayisi']} / {ov['tur_sayisi']}")
    print(f" Medyan film süresi   : {ov['medyan_film_suresi']:.0f} dk")
    print(f" Türkiye              : {tr['icerik']} yapım ({tr['ulke_sirasi']}. sıra)")
    print("=" * 56)
    print(f"✅ Tamamlandı ({time.perf_counter() - start:.1f} sn)\n")


if __name__ == "__main__":
    main()
