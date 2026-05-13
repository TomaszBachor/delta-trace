def save_analysis(text, file_name):
    with open(file_name, "a") as file:
        file.write(text)