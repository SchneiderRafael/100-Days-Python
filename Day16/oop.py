# from turtle import Turtle, Screen

# timmy = Turtle()
# my_screen = Screen()

# timmy.shape("turtle")
# timmy.color("DarkGreen")

# timmy.forward(100)



# print(my_screen.canvheight)
# my_screen.exitonclick()


from prettytable import PrettyTable

table = PrettyTable()

table.field_names = ["Pokemon Name", "Type"]
table.add_row(["Pikachu", "Eletric"])
table.add_row(["Squirtle", "Water"])
table.add_row(["Charmander", "Fire"])

table.align = "l"

print(table)