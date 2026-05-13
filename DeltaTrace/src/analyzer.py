import stats
import visualizer
import exporter

def analyze_lap_time(df1, df2):

    lap1_time = stats.full_lap_time(df1)
    lap2_time = stats.full_lap_time(df2)

    delta = abs(lap1_time - lap2_time)

    if lap1_time < lap2_time:
        return f"Lap 1 was faster by {delta:.3f} seconds"

    elif lap2_time < lap1_time:
        return f"Lap 2 was faster by {delta:.3f} seconds"

    else:
        return "Both laps have identical lap times"
    
def analyze_speed(df1, df2):

    avg1 = stats.avg_speed(df1)
    avg2 = stats.avg_speed(df2)

    delta = abs(avg1 - avg2)

    if avg1 > avg2:
        return f"Lap 1 carried higher average speed by {delta:.2f} km/h"

    elif avg2 > avg1:
        return f"Lap 2 carried higher average speed by {delta:.2f} km/h"

    else:
        return "Both laps had identical average speed"
    
def analyze_throttle(df1, df2):

    throttle1 = stats.avg_throttle(df1)
    throttle2 = stats.avg_throttle(df2)

    if throttle1 > throttle2:
        return "Lap 1 had more aggressive throttle application"

    elif throttle2 > throttle1:
        return "Lap 2 had more aggressive throttle application"

    else:
        return "Both laps had similar throttle usage"
    
def analyze_braking(df1, df2):

    brake1 = stats.avg_brake(df1)
    brake2 = stats.avg_brake(df2)

    if brake1 > brake2:
        return "Lap 1 used more braking input"

    elif brake2 > brake1:
        return "Lap 2 used more braking input"

    else:
        return "Both laps used similar braking input"
    
def analyze_sectors(df1, df2):

    sector_size = 200

    max_distance = min(
        df1["distance"].max(),
        df2["distance"].max()
    )

    current = 0

    while current < max_distance:

        end = current + sector_size

        sector1 = df1[
            (df1["distance"] >= current) &
            (df1["distance"] < end)
        ]

        sector2 = df2[
            (df2["distance"] >= current) &
            (df2["distance"] < end)
        ]

        if sector1.empty or sector2.empty:
            current += sector_size
            continue
        
        time1 = sector1["lap_time"].iloc[-1] - sector1["lap_time"].iloc[0]
        time2 = sector2["lap_time"].iloc[-1] - sector2["lap_time"].iloc[0]

        delta = abs(time1 - time2)


        report = ""
        report += f"\nSector {current}-{end}m\n"

        if time1 < time2:
            report += f"Lap 1 faster by {delta:.3f}s\n"

        elif time2 < time1:
            report += f"Lap 2 faster by {delta:.3f}s\n"

        else:
            report += "Both laps equal\n"

        report += analyze_speed(sector1, sector2) + "\n"
        report += analyze_throttle(sector1, sector2) + "\n"
        report += analyze_braking(sector1, sector2) + "\n"
        exporter.save_analysis(report, "../reports/analysis.txt")
        visualizer.graph_sector_speed(sector1, sector2)
        visualizer.graph_sector_overview(sector1, sector2)
        current += sector_size