import  turtle
import pandas as pd

screen = turtle.Screen()
screen.title("USA States Game")

#Import GIF Image
img = "blank_states_img.gif"
screen.addshape(img)
turtle.shape(img)

#Read and Clean Data
df = pd.read_csv("50_states.csv")
df.columns = df.columns.str.strip().str.lower()
df["state"] = df["state"].str.strip().str.title()
df["x"] = df["x"].astype(int)
df["y"] = df["y"].astype(int)

all_states = df.state.to_list()
guessed_states =[]

while len(guessed_states) <50:
    #Guess the State (Text Box)
    answer_state = screen.textinput(
        title =f"{len(guessed_states)}/50 States Correct",
        prompt = "What's another state's name?")
    print(answer_state)

    answer_state = answer_state.strip().title()

    #If guess_state is one of the states in all the states of the 50_states.csv
    if answer_state in all_states and answer_state not in guessed_states:
        guessed_states.append(answer_state)
        state_data = df[df.state == answer_state]

        # Create a turtle to write the state name
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(answer_state, align="center", font=("Arial", 8, "normal"))

print(guessed_states)





screen.exitonclick()



#To get Coordinates of all the States
def get_mouse_click_coordinates(x,y):
    print(x,y)

#turtle.onscreenclick(get_mouse_click_coordinates())

#turtle.mainloop()

