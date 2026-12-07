rating =int(input())
match rating:
    case 1:
        print("poor")
    case 2:
        print("Average")
    case 3:
        print("goog")
    case 4:
        print("very good")
    case 5:
        print("excellent")
    case _:
        print("invalid")
