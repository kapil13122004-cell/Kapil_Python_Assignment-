role = input("Enter user role (admin, user, guest): ")

match role:
    case "admin":
        print("Full access: You can view, edit, and delete everything.")
    case "user":
        print("Standard access: You can view and edit your own data.")
    case "guest":
        print("Limited access: You can only view public content.")
    case _:
        print("Invalid role! Please enter admin, user, or guest.")
