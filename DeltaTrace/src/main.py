from loader import load_data
import stats
import visualizer
import comparator
import analyzer
df1 = load_data("../data/lap1.csv")
df2 = load_data("../data/lap2.csv")

# print(df1.head())
# print(stats.avg_speed(df1))
# print(stats.max_speed(df1))
# print(comparator.compare_avg_speed(df1, df2))
# print(stats.full_lap_time(df1))

# visualizer.plot_overview(df1)

analyzer.analyze_sectors(df1,df2)