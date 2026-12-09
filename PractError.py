
def read_number(filename):
    try:
        with open(filename, "r") as f:
            text = f.read()
        num=int(text.strip())

    except FileNotFoundError:
     print("Sorry,File was not found")
    except ValueError:
     print("ValueError occured!")
    else:
     return num


    