import stats
def compare_avg_speed(df1, df2):
    avg1 = stats.avg_speed(df1)
    avg2 = stats.avg_speed(df2)

    print(f"Lap 1 avg speed: {avg1:.2f} km/h")
    print(f"Lap 2 avg speed: {avg2:.2f} km/h")

    if avg1 > avg2:
        print("Lap 1 had higher average speed")
    elif avg2 > avg1:
        print("Lap 2 had higher average speed")
    else:
        print("Both laps have same average speed")

def compare_max_speed(df1, df2):
    max1 = stats.max_speed(df1)
    max2 = stats.max_speed(df2)

    print(f"Lap 1 max speed: {max1:.2f} km/h")
    print(f"Lap 2 max speed: {max2:.2f} km/h")

    if max1 > max2:
        print("Lap 1 had higher max speed")
    elif max2 > max1:
        print("Lap 2 had higher max speed")
    else:
        print("Both laps have same max speed")

def compare_avg_throttle(df1, df2):
    avg1 = stats.avg_throttle(df1)
    avg2 = stats.avg_throttle(df2)

    print(f"Lap 1 avg throttle: {avg1:.2f} %")
    print(f"Lap 2 avg throttle: {avg2:.2f} %")

    if avg1 > avg2:
        print("Lap 1 had higher average throttle")
    elif avg2 > avg1:
        print("Lap 2 had higher average throttle")
    else:
        print("Both laps have same average throttle")

def compare_avg_brake(df1, df2):
    avg1 = stats.avg_brake(df1)
    avg2 = stats.avg_brake(df2)

    print(f"Lap 1 avg brake: {avg1:.2f} %")
    print(f"Lap 2 avg brake: {avg2:.2f} %")

    if avg1 > avg2:
        print("Lap 1 had higher average brake")
    elif avg2 > avg1:
        print("Lap 2 had higher average brake")
    else:
        print("Both laps have same average brake")

def compare_max_brake(df1, df2):
    max1 = stats.max_brake(df1)
    max2 = stats.max_brake(df2)

    print(f"Lap 1 max brake: {max1:.2f} %")
    print(f"Lap 2 max brake: {max2:.2f} %")

    if max1 > max2:
        print("Lap 1 had higher max brake")
    elif max2 > max1:
        print("Lap 2 had higher max brake")
    else:
        print("Both laps have same max brake")

def compare_max_steering_right(df1, df2):
    max1 = stats.max_steering_right(df1)
    max2 = stats.max_steering_right(df2)

    print(f"Lap 1 max steering right: {max1:.2f} °")
    print(f"Lap 2 max steering right: {max2:.2f} °")

    if max1 > max2:
        print("Lap 1 had higher max steering right")
    elif max2 > max1:
        print("Lap 2 had higher max steering right")
    else:
        print("Both laps have same max steering right")

def compare_max_steering_left(df1, df2):
    max1 = stats.max_steering_left(df1)
    max2 = stats.max_steering_left(df2)

    print(f"Lap 1 max steering left: {max1:.2f} °")
    print(f"Lap 2 max steering left: {max2:.2f} °")

    if max1 < max2:
        print("Lap 1 had higher max steering left")
    elif max2 < max1:
        print("Lap 2 had higher max steering left")
    else:
        print("Both laps have same max steering left")


def compare_avg_steering(df1, df2):
    avg1 = stats.avg_steering(df1)
    avg2 = stats.avg_steering(df2)

    print(f"Lap 1 avg steering: {avg1:.2f} °")
    print(f"Lap 2 avg steering: {avg2:.2f} °")

    if avg1 > avg2:
        print("Lap 1 had higher average steering")
    elif avg2 > avg1:
        print("Lap 2 had higher average steering")
    else:
        print("Both laps have same average steering")

def compare_full_lap_time(df1, df2):
    flt1 = stats.full_lap_time(df1)
    flt2 = stats.full_lap_time(df2)

    print(f"Lap 1 full lap time: {flt1:.4f} s")
    print(f"Lap 2 full lap time: {flt1:.4f} s")

    if flt1 < flt2:
        print("Lap 1 had better full lap time")
    elif flt2 < flt1:
        print("Lap 2 had better full lap time")
    else:
        print("Both laps have same full lap time")