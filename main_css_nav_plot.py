if __name__ == "__main__":
    import pandas as pd

    ret_file = "data/rets_ALL.csim.main.csv"
    ret_df = pd.read_csv(ret_file)
    ret_df = ret_df.set_index("trade_date")  # type: ignore
    nav_df = (1 + ret_df).cumprod()
    print(nav_df)

    css_file = "data/css.main.csv"
    css_df = pd.read_csv(css_file, parse_dates=["datetime"])
    css_df.index = css_df["datetime"].map(lambda z: z.strftime("%Y-%m-%d"))  # type: ignore

    print(css_df)

    data = pd.merge(
        left=nav_df[["open"]],
        right=css_df[["css"]],
        left_index=True,
        right_index=True,
        how="left",
    )

    print(data)

    from husfort.qplot import CPlotLinesWithBars

    artist = CPlotLinesWithBars(
        plot_data=data,
        line_cols=["open"],
        bar_cols=["css"],
        line_color=["#A52A2A"],
        bar_color=["#1E90FF"],
        fig_name="nav_css_plot",
        fig_save_dir="data",
    )
    artist.plot()
    artist.set_axis_x(
        xtick_count=64,
        xtick_label_rotation=90,
    )
    artist.save_and_close()
