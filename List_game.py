from dis import Positions


game_list = [0,1,2]
def display_game(game_list):
    print("Here is the current list:")
    print(game_list)



def position_choice():
    choice = 'wrong'

    while choice not in ['0','1','2']:
        choice = input("pick a position (0,1,2):")

        if choice not in ['0','1','2']:
            print("Sorry , invalid Choice!")
                  
    return int(choice)


def replace_choice(game_list,position):
    user_placemnt = input("type a string to place at positon: ")

    game_list[position] = user_placemnt

    return game_list





def gameon_choice():
    choice = 'wrong'

    while choice not in ['Y','N']:
        choice = input("Keep Playing (Y,N):")

        if choice not in ['Y','N']:
            print("Sorry , i dont underatand please choose Y or N")

    if choice == "Y":
        return True
    else:
        False        
          


game_on = True
game_list = [0,1,2]

while game_on:
    display_game(game_list)
    position = position_choice()

    game_list = replace_choice(game_list,position)

    display_game(game_list)

    game_on = gameon_choice()