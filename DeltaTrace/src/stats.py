def avg_speed(df):
    return df["speed"].mean()
def max_speed(df):
    return df["speed"].max()
def min_speed(df):
    return df["speed"].min()

def avg_throttle(df):
    return df["throttle"].mean()

def avg_brake(df):
    return df["brake"].mean()
def max_brake(df):
    return df["brake"].max()

def max_steering_right(df):
    return df["steering"].max()
def max_steering_left(df):
    return df["steering"].min()
def avg_steering(df):
    return df["steering"].mean()

def full_lap_time(df):
    return df["lap_time"].iloc[-1]