"""
Grafikler ve özet dashboard.

Her çizim fonksiyonu kendisine verilen `Axes`'e çizer; böylece aynı fonksiyon
hem tekil PNG hem de dashboard paneli için kullanılır.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mticker  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import seaborn as sns  # noqa: E402

from src import analysis, config  # noqa: E402

TYPE_COLORS = {"film": config.COLOR_MOVIE, "dizi": config.COLOR_SHOW}


def _style() -> None:
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": config.GRID_COLOR,
        "axes.labelcolor": config.TEXT_SECONDARY,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlecolor": config.TEXT_PRIMARY,
        "axes.titlelocation": "left",
        "xtick.color": config.TEXT_SECONDARY,
        "ytick.color": config.TEXT_SECONDARY,
        "grid.color": config.GRID_COLOR,
        "axes.grid.axis": "y",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def _num(x: float) -> str:
    return f"{x:,.0f}".replace(",", ".")


def _tr(country: str) -> str:
    return config.COUNTRY_TR.get(country, country)


# ---------------------------------------------------------------------------
# Grafikler
# ---------------------------------------------------------------------------
def plot_type_split(df: pd.DataFrame, ax: plt.Axes) -> None:
    ov = analysis.overview(df)
    values = [ov["film"], ov["dizi"]]
    wedges, *_ = ax.pie(values, colors=[config.COLOR_MOVIE, config.COLOR_SHOW], startangle=90,
                        counterclock=False,
                        wedgeprops={"width": 0.38, "edgecolor": "white", "linewidth": 2})
    ax.text(0, 0.08, _num(ov["toplam_icerik"]), ha="center", va="center", fontsize=18,
            weight="bold", color=config.TEXT_PRIMARY)
    ax.text(0, -0.16, "içerik", ha="center", fontsize=10, color=config.TEXT_SECONDARY)
    ax.legend(wedges, [f"Film  {_num(ov['film'])} (%{ov['film_orani']})",
                       f"Dizi  {_num(ov['dizi'])} (%{100 - ov['film_orani']:.1f})"],
              loc="center left", bbox_to_anchor=(0.95, 0.5), frameon=False, fontsize=9.5)
    ax.set_title("Film / Dizi Dağılımı")
    ax.set_aspect("equal")


def plot_additions_by_year(df: pd.DataFrame, ax: plt.Axes) -> None:
    yearly = analysis.additions_by_year(df).loc[2014:]
    x = np.arange(len(yearly))
    ax.bar(x, yearly["film"], color=config.COLOR_MOVIE, width=0.65, label="Film")
    ax.bar(x, yearly["dizi"], bottom=yearly["film"], color=config.COLOR_SHOW, width=0.65,
           label="Dizi")
    for xi, total in zip(x, yearly["toplam"]):
        ax.text(xi, total + 25, _num(total), ha="center", fontsize=8.5,
                color=config.TEXT_SECONDARY)
    ax.set_xticks(x, yearly.index)
    ax.set_ylim(0, yearly["toplam"].max() * 1.12)
    ax.set_ylabel("Eklenen içerik")
    ax.set_title("Yıllara Göre Kataloğa Eklenen İçerik")
    ax.legend(loc="upper left", frameon=False)


def plot_top_countries(df: pd.DataFrame, ax: plt.Axes, n: int = 12) -> None:
    top = analysis.top_countries(df, n).iloc[::-1]
    y = np.arange(len(top))
    ax.barh(y, top["film"], color=config.COLOR_MOVIE, height=0.65, label="Film")
    ax.barh(y, top["dizi"], left=top["film"], color=config.COLOR_SHOW, height=0.65,
            label="Dizi")
    for yi, total in zip(y, top["toplam"]):
        ax.text(total + top["toplam"].max() * 0.01, yi, _num(total), va="center", fontsize=8.5,
                color=config.TEXT_SECONDARY)
    labels = [_tr(c) for c in top.index]
    ax.set_yticks(y, labels)
    for tick, country in zip(ax.get_yticklabels(), top.index):
        if country == "Turkey":
            tick.set_color(config.NETFLIX_RED)
            tick.set_fontweight("bold")
    ax.set_xlim(0, top["toplam"].max() * 1.12)
    ax.set_title(f"En Çok İçerik Üreten {n} Ülke")
    ax.legend(loc="lower right", frameon=False)


def plot_top_genres(df: pd.DataFrame, ax: plt.Axes, content_type: str, n: int = 10) -> None:
    g = analysis.top_genres(df, content_type, n).iloc[::-1]
    color = config.COLOR_MOVIE if content_type == "Movie" else config.COLOR_SHOW
    ax.barh(g.index, g["icerik_yuzde"], color=color, height=0.65)
    for i, (pct, cnt) in enumerate(zip(g["icerik_yuzde"], g["adet"])):
        ax.text(pct + 0.6, i, f"%{pct:.0f}  ({_num(cnt)})", va="center", fontsize=8.5,
                color=config.TEXT_SECONDARY)
    ax.set_xlim(0, g["icerik_yuzde"].max() * 1.3)
    ax.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.tick_params(axis="y", labelsize=9)
    ax.set_title(f"En Yaygın {'Film' if content_type == 'Movie' else 'Dizi'} Türleri")
    ax.set_xlabel(f"{'Filmlerin' if content_type == 'Movie' else 'Dizilerin'} yüzdesi")


def plot_rating_groups(df: pd.DataFrame, ax: plt.Axes) -> None:
    r = analysis.rating_distribution(df).drop(index="Derecesiz")
    pct = r[["film", "dizi"]].div(r[["film", "dizi"]].sum()) * 100
    x = np.arange(len(pct))
    w = 0.38
    ax.bar(x - w / 2, pct["film"], w, color=config.COLOR_MOVIE, label="Film")
    ax.bar(x + w / 2, pct["dizi"], w, color=config.COLOR_SHOW, label="Dizi")
    for xi, (f, s) in enumerate(zip(pct["film"], pct["dizi"])):
        ax.text(xi - w / 2, f + 0.8, f"%{f:.0f}", ha="center", fontsize=8.5,
                color=config.TEXT_SECONDARY)
        ax.text(xi + w / 2, s + 0.8, f"%{s:.0f}", ha="center", fontsize=8.5,
                color=config.TEXT_SECONDARY)
    ax.set_xticks(x, pct.index)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_ylim(0, pct.values.max() * 1.15)
    ax.set_title("Hedef Kitle (Yaş Sınırı Grupları)")
    ax.legend(frameon=False)


def plot_movie_duration(df: pd.DataFrame, ax: plt.Axes) -> None:
    m = df.loc[df["type"] == "Movie", "movie_minutes"].dropna()
    ax.hist(m, bins=np.arange(0, 241, 5), color=config.COLOR_MOVIE, edgecolor="white")
    med = m.median()
    ax.axvline(med, color=config.NETFLIX_DARK, ls="--", lw=1.4)
    ax.text(med + 4, ax.get_ylim()[1] * 0.9, f"Medyan: {med:.0f} dk", fontsize=9.5,
            color=config.NETFLIX_DARK)
    ax.set_xlim(0, 240)
    ax.set_xlabel("Film süresi (dakika)")
    ax.set_ylabel("Film sayısı")
    ax.set_title("Film Süresi Dağılımı")


def plot_seasons(df: pd.DataFrame, ax: plt.Axes) -> None:
    s = analysis.season_distribution(df)
    bars = ax.bar(s.index, s["pay_yuzde"], color=config.COLOR_SHOW, width=0.6)
    ax.bar_label(bars, labels=[f"%{v:.0f}" for v in s["pay_yuzde"]], fontsize=9,
                 color=config.TEXT_SECONDARY, padding=2)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_xlabel("Sezon sayısı")
    ax.set_ylim(0, s["pay_yuzde"].max() * 1.15)
    ax.set_title("Dizilerin Sezon Sayısı")


def plot_release_lag(df: pd.DataFrame, ax: plt.Axes) -> None:
    lag = analysis.release_vs_added(df)
    x = np.arange(len(lag))
    w = 0.38
    ax.bar(x - w / 2, lag["film_yuzde"], w, color=config.COLOR_MOVIE, label="Film")
    ax.bar(x + w / 2, lag["dizi_yuzde"], w, color=config.COLOR_SHOW, label="Dizi")
    ax.set_xticks(x, lag.index, fontsize=9)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_xlabel("Yapım yılı ile Netflix'e eklenme arasındaki süre")
    ax.set_title("İçerikler Netflix'e Ne Kadar Yeni Geliyor?")
    ax.legend(frameon=False)


def plot_monthly_pattern(df: pd.DataFrame, ax: plt.Axes) -> None:
    m = analysis.additions_by_month(df)
    avg = m["pay_yuzde"].mean()
    colors = [config.NETFLIX_RED if v > avg else "#bdbdbd" for v in m["pay_yuzde"]]
    ax.bar([n[:3] for n in m.index], m["pay_yuzde"], color=colors, width=0.65)
    ax.axhline(avg, color=config.TEXT_SECONDARY, ls="--", lw=1)
    ax.text(11.4, avg + 0.15, "ortalama", fontsize=8.5, ha="right", color=config.TEXT_SECONDARY)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_title("Hangi Ay Daha Çok İçerik Ekleniyor?")


def plot_genre_heatmap(df: pd.DataFrame, ax: plt.Axes) -> None:
    trends = analysis.genre_trends(df, analysis.top_genres(df, n=10).index.tolist())
    sns.heatmap(trends.T, ax=ax, cmap="Reds", annot=True, fmt=".0f", linewidths=0.5,
                linecolor="white", cbar_kws={"label": "Eklenen içeriğin %'si"})
    ax.set_xlabel("")
    ax.set_ylabel("")
    ax.tick_params(axis="y", rotation=0, labelsize=9)
    ax.set_title("Türlerin Yıllık Eklenen İçerikteki Payı (%)")


def plot_country_growth(df: pd.DataFrame, ax: plt.Axes) -> None:
    growth = analysis.country_growth(df)
    for i, col in enumerate(growth.columns):
        ax.plot(growth.index, growth[col], marker="o", lw=2.2, ms=5,
                color=config.CATEGORICAL_PALETTE[i], label=_tr(col))
    ax.set_xticks(growth.index)
    ax.set_ylabel("Eklenen içerik")
    ax.set_title("Ülkelere Göre Yıllık Eklenen İçerik")
    ax.legend(frameon=False, fontsize=9, ncol=2)


def plot_rating_by_country(df: pd.DataFrame, ax: plt.Axes) -> None:
    r = analysis.rating_by_country(df).drop(columns="Derecesiz")
    r.index = [_tr(c) for c in r.index]
    colors = ["#4fb3d9", "#00b894", "#f2a600", config.NETFLIX_RED]
    left = np.zeros(len(r))
    for col, color in zip(r.columns, colors):
        ax.barh(r.index, r[col], left=left, color=color, label=col, height=0.65)
        for yi, (lv, v) in enumerate(zip(left, r[col])):
            if v >= 8:
                ax.text(lv + v / 2, yi, f"{v:.0f}", ha="center", va="center", fontsize=8,
                        color="white", weight="bold")
        left += r[col].values
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_title("Ülkelere Göre Hedef Kitle Dağılımı")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=4, frameon=False,
              fontsize=8.5)


def plot_turkey(df: pd.DataFrame, ax: plt.Axes) -> None:
    tr = analysis.country_spotlight(df, "Turkey")
    years = tr["yillara_gore"]
    bars = ax.bar([str(y) for y in years], list(years.values()), color=config.NETFLIX_RED,
                  width=0.6)
    ax.bar_label(bars, fontsize=9, color=config.TEXT_SECONDARY, padding=2)
    ax.set_ylim(0, max(years.values()) * 1.2)
    ax.set_title(f"Türkiye: Yıllara Göre Eklenen İçerik ({tr['icerik']} yapım)")
    ax.set_ylabel("İçerik sayısı")


def plot_keywords(df: pd.DataFrame, ax: plt.Axes) -> None:
    kw = analysis.description_keywords(df, n=15).iloc[::-1]
    ax.barh(kw["kelime"], kw["icerik_yuzde"], color=config.NETFLIX_DARK, height=0.65)
    ax.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.set_title("Açıklamalarda En Sık Geçen Kelimeler")
    ax.set_xlabel("Kelimenin geçtiği içeriklerin yüzdesi")


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------
def _kpi(ax: plt.Axes, title: str, value: str, sub: str) -> None:
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, color="#f6f6f6"))
    ax.add_patch(plt.Rectangle((0, 0), 0.025, 1, transform=ax.transAxes,
                               color=config.NETFLIX_RED))
    ax.text(0.08, 0.72, title, fontsize=10, color=config.TEXT_SECONDARY, transform=ax.transAxes)
    ax.text(0.08, 0.36, value, fontsize=19, weight="bold", color=config.TEXT_PRIMARY,
            transform=ax.transAxes)
    ax.text(0.08, 0.12, sub, fontsize=8.5, color=config.TEXT_SECONDARY, transform=ax.transAxes)


def create_dashboard(df: pd.DataFrame, path: Path) -> Path:
    ov = analysis.overview(df)
    yearly = analysis.additions_by_year(df)
    tr = analysis.country_spotlight(df, "Turkey")

    fig = plt.figure(figsize=(18, 13.5))
    gs = fig.add_gridspec(4, 4, height_ratios=[0.38, 1, 1, 1], hspace=0.45, wspace=0.35,
                          top=0.90, left=0.07, right=0.97)
    fig.suptitle("Netflix Kataloğu – Özet Dashboard", x=0.07, y=0.965, ha="left",
                 fontsize=22, weight="bold", color=config.TEXT_PRIMARY)
    fig.text(0.07, 0.925, f"{_num(ov['toplam_icerik'])} film ve dizi · {ov['ulke_sayisi']} ülke"
             f" · kataloğa eklenme: {ov['ilk_eklenme'][:4]} – {ov['son_eklenme'][:4]}",
             fontsize=11, color=config.TEXT_SECONDARY)

    _kpi(fig.add_subplot(gs[0, 0]), "Film oranı", f"%{ov['film_orani']}",
         f"{_num(ov['film'])} film / {_num(ov['dizi'])} dizi")
    _kpi(fig.add_subplot(gs[0, 1]), "2016 → 2019 büyüme",
         f"{yearly.loc[2019, 'toplam'] / yearly.loc[2016, 'toplam']:.1f}x",
         f"Yıllık eklenen içerik: {yearly.loc[2016, 'toplam']} → {_num(yearly.loc[2019, 'toplam'])}")
    _kpi(fig.add_subplot(gs[0, 2]), "Medyan film süresi", f"{ov['medyan_film_suresi']:.0f} dk",
         f"Dizilerin %{ov['tek_sezon_dizi_orani']}'i tek sezon")
    _kpi(fig.add_subplot(gs[0, 3]), "Türkiye", f"{tr['icerik']} yapım",
         f"Ülkeler arasında {tr['ulke_sirasi']}. sırada")

    plot_additions_by_year(df, fig.add_subplot(gs[1, :2]))
    plot_type_split(df, fig.add_subplot(gs[1, 2:]))
    plot_top_countries(df, fig.add_subplot(gs[2, :2]))
    plot_rating_groups(df, fig.add_subplot(gs[2, 2:]))
    plot_top_genres(df, fig.add_subplot(gs[3, :2]), "Movie")
    plot_top_genres(df, fig.add_subplot(gs[3, 2:]), "TV Show")

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=110, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def create_all_figures(df: pd.DataFrame, out_dir: Path = config.FIGURES_DIR) -> list[Path]:
    _style()
    out_dir.mkdir(parents=True, exist_ok=True)
    specs = [
        ("01_film_dizi_dagilimi.png", (8, 5.5), lambda ax: plot_type_split(df, ax)),
        ("02_yillara_gore_eklenen.png", (11, 5.5), lambda ax: plot_additions_by_year(df, ax)),
        ("03_ulkeler.png", (10, 6.5), lambda ax: plot_top_countries(df, ax)),
        ("04_film_turleri.png", (10, 6), lambda ax: plot_top_genres(df, ax, "Movie")),
        ("05_dizi_turleri.png", (10, 6), lambda ax: plot_top_genres(df, ax, "TV Show")),
        ("06_hedef_kitle.png", (10, 5.5), lambda ax: plot_rating_groups(df, ax)),
        ("07_film_suresi.png", (10, 5.5), lambda ax: plot_movie_duration(df, ax)),
        ("08_sezon_sayisi.png", (9, 5), lambda ax: plot_seasons(df, ax)),
        ("09_eklenme_gecikmesi.png", (11, 5.5), lambda ax: plot_release_lag(df, ax)),
        ("10_aylik_desen.png", (10, 5), lambda ax: plot_monthly_pattern(df, ax)),
        ("11_tur_trendleri.png", (11, 6.5), lambda ax: plot_genre_heatmap(df, ax)),
        ("12_ulke_buyumesi.png", (11, 5.5), lambda ax: plot_country_growth(df, ax)),
        ("13_ulkelere_gore_hedef_kitle.png", (11, 6), lambda ax: plot_rating_by_country(df, ax)),
        ("14_turkiye.png", (9, 5), lambda ax: plot_turkey(df, ax)),
        ("15_anahtar_kelimeler.png", (9, 6), lambda ax: plot_keywords(df, ax)),
    ]
    paths = [create_dashboard(df, out_dir / "00_dashboard.png")]
    for name, size, draw in specs:
        fig, ax = plt.subplots(figsize=size)
        draw(ax)
        fig.tight_layout()
        fig.savefig(out_dir / name, dpi=config.FIGURE_DPI, facecolor="white")
        plt.close(fig)
        paths.append(out_dir / name)
    return paths
