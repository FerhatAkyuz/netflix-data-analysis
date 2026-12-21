"""
Proje genelinde kullanılan sabitler ve ayarlar.
"""
from pathlib import Path

# ---------------------------------------------------------------------------
# Dosya yolları
# ---------------------------------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = ROOT_DIR / "data" / "raw" / "netflix_titles.csv"
PROCESSED_DATA_PATH = ROOT_DIR / "data" / "processed" / "netflix_clean.csv"
REPORTS_DIR = ROOT_DIR / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
TABLES_DIR = REPORTS_DIR / "tables"
REPORT_PATH = REPORTS_DIR / "analysis_report.md"

# ---------------------------------------------------------------------------
# Veri şeması
# ---------------------------------------------------------------------------
EXPECTED_COLUMNS = [
    "show_id", "type", "title", "director", "cast", "country", "date_added",
    "release_year", "rating", "duration", "listed_in", "description",
]
CONTENT_TYPES = ["Movie", "TV Show"]
DATE_ADDED_FORMAT = "%B %d, %Y"  # "August 14, 2020"

# Veri seti 16 Ocak 2021'de kesiliyor: 2021 yılı eksik olduğu için
# yıllık trend analizlerinde son tam yıl 2020 kabul edilir.
LAST_FULL_YEAR = 2020

# ---------------------------------------------------------------------------
# Yaş sınırı (rating) grupları
# ---------------------------------------------------------------------------
# ABD TV ve sinema derecelendirmeleri izleyici kitlesine göre gruplanır.
RATING_GROUPS = {
    "TV-Y": "Çocuk", "TV-Y7": "Çocuk", "TV-Y7-FV": "Çocuk", "TV-G": "Çocuk", "G": "Çocuk",
    "TV-PG": "Aile", "PG": "Aile",
    "TV-14": "Genç (14+)", "PG-13": "Genç (14+)",
    "TV-MA": "Yetişkin (17+)", "R": "Yetişkin (17+)", "NC-17": "Yetişkin (17+)",
    "NR": "Derecesiz", "UR": "Derecesiz",
}
RATING_GROUP_ORDER = ["Çocuk", "Aile", "Genç (14+)", "Yetişkin (17+)", "Derecesiz"]

# Ülke adlarının Türkçe karşılıkları (grafiklerde kullanılır)
COUNTRY_TR = {
    "United States": "ABD", "India": "Hindistan", "United Kingdom": "Birleşik Krallık",
    "Canada": "Kanada", "France": "Fransa", "Japan": "Japonya", "Spain": "İspanya",
    "South Korea": "Güney Kore", "Germany": "Almanya", "Mexico": "Meksika",
    "China": "Çin", "Australia": "Avustralya", "Egypt": "Mısır", "Turkey": "Türkiye",
    "Hong Kong": "Hong Kong", "Italy": "İtalya", "Brazil": "Brezilya",
    "Argentina": "Arjantin", "Taiwan": "Tayvan", "Nigeria": "Nijerya",
    "Indonesia": "Endonezya", "Philippines": "Filipinler", "Belgium": "Belçika",
    "Thailand": "Tayland", "Colombia": "Kolombiya", "Netherlands": "Hollanda",
}

MONTH_NAMES_TR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
                  "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

# Açıklama metni kelime analizi için çıkarılacak yaygın İngilizce kelimeler
STOPWORDS = set("""
a an the and or but if of to in on at by for with from as is are was were be been being
his her their its this that these those he she they them it we you your our who whom whose
which what when where while into after before over under about against between through during
up down out off than then so not no nor only own same too very can will just one two three
new life must takes finds help gets becomes young man woman find more high
years lives series after soon
""".split())

# ---------------------------------------------------------------------------
# Grafik ayarları
# ---------------------------------------------------------------------------
NETFLIX_RED = "#E50914"
NETFLIX_DARK = "#221f1f"
COLOR_MOVIE = "#E50914"
COLOR_SHOW = "#257de0"
CATEGORICAL_PALETTE = ["#E50914", "#257de0", "#f2a600", "#00b894", "#6a4ce2",
                       "#ee7fac", "#4fb3d9", "#a0785a", "#8c8c8c", "#008a17"]
TEXT_PRIMARY = "#191919"
TEXT_SECONDARY = "#666666"
GRID_COLOR = "#e6e6e6"
FIGURE_DPI = 150
