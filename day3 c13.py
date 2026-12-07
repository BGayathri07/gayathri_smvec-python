screen =input("enter screen name:")
match screen:   
    case "home":
        print("opening home page")
    case "profile":
        print("opening profile page")
    case "message":
        print("opening message page")
    case _:
        print("default")
