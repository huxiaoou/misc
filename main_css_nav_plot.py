import pandas as pd
from argparse import ArgumentParser
from husfort.qplot import CPlotLinesWithBars


def parse_args():
    parser = ArgumentParser()
    parser.add_argument(
        "-s", "--sector", type=str, required=True, choices=("mkt", "aug", "agr", "mtl", "blk", "chm", "oil")
    )
    parser.add_argument("--since", type=str, required=True)
    parser.add_argument("--tag", type=str, required=True, choices=("sgn", "sgn2", "abs", "adj"))
    return parser.parse_args()


def get_nav_df(sector: str) -> pd.DataFrame:
    if sector == "mkt":
        ret_file = "data/rets_ALL.csim.main.csv"
    else:
        ret_file = "data/perf_sector_ret.opn-open_major.main.csv"
    ret_df = pd.read_csv(ret_file)
    ret_df = ret_df.set_index("trade_date")  # type: ignore
    if sector == "mkt":
        ret_df = ret_df.rename(columns={"open": sector})
    else:
        ret_df.columns = [z.lower() for z in ret_df.columns]
    nav_df = (1 + ret_df).cumprod()
    return nav_df


def get_css_df(tag: str) -> pd.DataFrame:
    css_file = f"data/css.main.{tag}.csv"
    css_df = pd.read_csv(css_file, parse_dates=["datetime"])
    css_df = pd.pivot_table(data=css_df, values="csv", index="datetime", columns="code")
    css_df.index = css_df.index.map(lambda z: z.strftime("%Y-%m-%d"))  # type: ignore
    css_df = css_df.rolling(window=5).mean()
    return css_df


def plot_nav_css(data: pd.DataFrame, sector: str, tag: str):
    artist = CPlotLinesWithBars(
        plot_data=data,
        line_cols=[f"{sector}_nav"],
        bar_cols=[f"{sector}_csv"],
        line_color=["#A52A2A"],
        bar_color=["#1E90FF"],
        bar_alpha=0.6,
        fig_name=f"nav_css_{sector}_{tag}_plot",
        fig_save_dir="data",
    )
    artist.plot()
    artist.set_axis_x(
        xtick_count=32,
        xtick_label_rotation=90,
    )
    artist.set_legend()
    artist.save_and_close()
    return


if __name__ == "__main__":
    args = parse_args()
    sector = args.sector
    before = args.since
    tag = args.tag

    nav_df = get_nav_df(sector=sector)
    print(nav_df)

    css_df = get_css_df(tag=tag)
    print(css_df)

    plot_data = pd.merge(
        left=nav_df[[sector]],
        right=css_df[[sector]],
        left_index=True,
        right_index=True,
        how="left",
        suffixes=("_nav", "_csv"),
    ).truncate(before=before)
    print(plot_data)

    plot_nav_css(plot_data, sector, tag=tag)
