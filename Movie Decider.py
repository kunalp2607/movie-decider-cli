import pygame
import random
import csv




pygame.init() #Initialises all pygame modules so the library can be used
screen = pygame.display.set_mode((1034,688))
#I chose these dimensions since this was the size of my background image
pygame.display.set_caption("Movie Decider")
#creates a title for the window
background = pygame.image.load("MovieScreen.png")
#loading my background image
x_pos, y_pos = 0, 0
#so my background image fits perfectly on the window


font = pygame.font.SysFont("Calibri", 18, False)

user_notify = ""

wishlist_info = ""
bin_info = ""
info = ""


genre = ""
age = ""
minutes = ""
rating = ""
language = ""
actor = ""
streaming_platform = ""


bin_list = []
wishlist = []
CurrentMovieData = []
ideal_movie = []
shown_movie = []
surprise_me = []


U = 3
PG = 5


with open("MovieData.csv", mode = "r", newline = "") as csvfile:
  csv_reader = csv.DictReader(csvfile)


  for row in csv_reader:
      CurrentMovieData.append(row)


def draw_text(text, font, text_col, x, y):
 text = font.render(text, True, text_col)
 #create text
 screen.blit(text, (x,y))
 #draw text onto the screen


def wrap_text(surface, text, font, colour, x, y, max_width):
   words = text.split(' ')
   # Split the movie info text into individual words
   lines = []
   # So I can store the wrapped lines inside
   current_line = ""
   # So I can create each line


   for word in words:
       test_line = current_line + word + " "
       # adds word to current line
       if font.size(test_line)[0] <= max_width:
           # Checks if the current line fits in width limit
           current_line = test_line
           # the new word is added to the line




       else:
           # if it exceeds the width limit
           lines.append(current_line)
           # add current line to the lines list
           current_line = word + " "
           # Then start a new line with the word
           # that exceeded the limit


   lines.append(current_line)
   # add last line to lines list


   for line in lines:
       text_surface = font.render(line, True, colour)
       surface.blit(text_surface, (x, y))
       y += 18  # next line drawn beneath by 18 in y position
def highlight_button(button, name):
 a, b = pygame.mouse.get_pos() #gets the x and y position of the mouse
 if button.x <= a <= button.x + button.width and button.y <= b <= button.y + button.height:
     # +150 and +30 have been used since those are the dimensions of my button and therefore creates the range
     new_button = pygame.Rect((button.x, button.y), (button.width, button.height))
     pygame.draw.rect(screen, (190, 190, 190), new_button)
     # Makes the button darker shade if mouse is on the button
     pygame.draw.rect(screen, (0, 0, 0), new_button, 3) #draws the rectangle
     button_text = font.render(name, True, "black") #adds the text
     screen.blit(button_text, (button.x + 15, button.y + 10)) #combines the button with the text
clock = pygame.time.Clock()


current_screen = "menu" #This is the starting screen


class Button:
 #Class has been created, so I can easily create new buttons/objects
 def __init__(self, text, x, y, width, height):
 #Initialisation function
    self.text = text  #All the variables taken in
    self.x = x
    self.y = y
    self.width = width
    self.height = height
    self.draw()


 def draw(self): #draw function to draw the buttons
    button_text = font.render(self.text, True, "black")
    #Used to draw the text
    button_rect = pygame.Rect((self.x, self.y), (self.width, self.height))
    #used to draw size of button at position stated
    pygame.draw.rect(screen, (224,224,224), button_rect)
    #the three numbers represent the colour
    pygame.draw.rect(screen, (0,0,0), button_rect, 3)
    #This is to draw a small border around the box
    screen.blit(button_text, (self.x + 15, self.y + 10))
    #To make sure text is inside the button


def menu_screen():
 global current_screen
 menu_title = pygame.image.load("MenuPic.png")
 screen.blit(background, (x_pos, y_pos))
 screen.blit(menu_title, (470,55))


 Start_button = Button("Start", 457, 100, 120, 35 )
 Wishlist_button = Button("Wishlist", 457, 140, 120, 35)
 Surprise_Me_button = Button("Surprise Me", 457, 180, 120, 35 )
 Bin_button = Button("Bin", 457, 220, 120, 35)
 Settings_button = Button("Settings", 457, 260, 120, 35)
 Quit_button = Button("Quit", 457, 300, 120, 35)
 # These are all my objects/buttons




 for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
     if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
         pygame.quit()  # Program stops running
     elif events.type == pygame.MOUSEBUTTONDOWN:  #If the user clicks on the quit button with the mouse
         pos = pygame.mouse.get_pos() # Position of the mouse is stored under the variable pos
         if Quit_button.x <= pos[0] <= Quit_button.x + 120 and Quit_button.y <= pos[1] <= Quit_button.y + 35:
             #Checks if the mouse was clicked over the button and range is created
             pygame.quit()
         elif Start_button.x <= pos[0] <= Start_button.x + 120 and Start_button.y <= pos[1] <= Start_button.y + 35:
             current_screen = "question1"
             #so that while true loop can change the screen
             #since the string in variable has been changed
         elif Wishlist_button.x <= pos[0] <= Wishlist_button.x + 120 and Wishlist_button.y <= pos[1] <= Wishlist_button.y + 35:
             current_screen = "wishlist"
         elif Surprise_Me_button.x <= pos[0] <= Surprise_Me_button.x + 120 and Surprise_Me_button.y <= pos[1] <= Surprise_Me_button.y + 35:
             get_surprise_results()
         elif Bin_button.x <= pos[0] <= Bin_button.x + 120 and Bin_button.y <= pos[1] <= Bin_button.y + 35:
             current_screen = "bin"
         elif Settings_button.x <= pos[0] <= Settings_button.x + 120 and Settings_button.y <= pos[1] <= Settings_button.y + 35:
             current_screen = "settings"



 highlight_button(Bin_button, "Bin")
 highlight_button(Surprise_Me_button, "Surprise Me")
 highlight_button(Settings_button, "Settings")
 highlight_button(Quit_button, "Quit")
 highlight_button(Wishlist_button, "Wishlist")
 highlight_button(Start_button, "Start")



 pygame.display.update()
def wishlist_screen():
 global current_screen
 global wishlist
 global wishlist_info

 screen.blit(background, (x_pos, y_pos))
 wishlist_img = pygame.image.load("WishlistPic.png")
 screen.blit(wishlist_img, (460, 55))


 Menu_button = Button("Menu", 257, 300, 120, 35)
 highlight_button(Menu_button, "Menu")

 #print("There are ", len(wishlist), "In the wishlist")

 y = 100
 for movie in wishlist[0:5]:
     draw_text(movie["Movie_Name"], font, "black", 300, y)
     Remove_Button = Button("Remove", 580, y - 10, 100, 35)
     highlight_button(Remove_Button, "Remove")
     Info_Button = Button("Info", 500, y - 10, 60, 35)
     highlight_button(Info_Button, "Info")
     y = y + 40


 for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
     if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
         pygame.quit()
     elif events.type == pygame.MOUSEBUTTONDOWN:
         pos = pygame.mouse.get_pos()
         if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
             current_screen = "menu"
         if 580 <= pos[0] <= 680 and 90 <= pos[1] <= 125:
             movie = wishlist[0]
             wishlist.remove(movie)
         if 580 <= pos[0] <= 680 and 130 <= pos[1] <= 165:
             movie = wishlist[1]
             wishlist.remove(movie)
         if 580 <= pos[0] <= 680 and 170 <= pos[1] <= 205:
             movie = wishlist[2]
             wishlist.remove(movie)
         if 580 <= pos[0] <= 680 and 210 <= pos[1] <= 245:
             movie = wishlist[3]
             wishlist.remove(movie)
         if 580 <= pos[0] <= 680 and 250 <= pos[1] <= 285:
             movie = wishlist[4]
             wishlist.remove(movie)

         if 500 <= pos[0] <= 560 and 90 <= pos[1] <= 125:
            wishlist_info = "1"
            current_screen = "wishlist_info"
         if 500 <= pos[0] <= 560 and 130 <= pos[1] <= 165:
            wishlist_info = "2"
            current_screen = "wishlist_info"
         if 500 <= pos[0] <= 560 and 170 <= pos[1] <= 205:
            wishlist_info = "3"
            current_screen = "wishlist_info"
         if 500 <= pos[0] <= 560 and 210 <= pos[1] <= 245:
            wishlist_info = "4"
            current_screen = "wishlist_info"
         if 500 <= pos[0] <= 560 and 250 <= pos[1] <= 285:
            wishlist_info = "5"
            current_screen = "wishlist_info"


 pygame.display.update()
def surprise_screen():
 global current_screen
 global surprise_me
 global user_notify

 screen.blit(background, (x_pos, y_pos))
 surprise = pygame.image.load("SurpriseMePic.png")
 screen.blit(surprise, (460, 55))

 x = 275

 draw_text(surprise_me[0]["Movie_Name"], font, "black", x, 110)
 #This will output the name of the movie onto the surprise me screen
 draw_text("Storyline: ", font, "black", x, 150)
 #This will output the string storyline:
 wrap_text(screen, surprise_me[0]["Movie_Info"], font, "black", x, 170, 500)
 #This will output the actual storyline of the movie making sure it stays within the white screen

 Menu_button = Button("Menu", 670, 58, 120, 35)
 highlight_button(Menu_button, "Menu")
 Like_Button = Button("Like", 400, 250, 80, 35)
 highlight_button(Like_Button, "Like")
 Dislike_Button = Button("Dislike", 500, 250, 80, 35)
 highlight_button(Dislike_Button, "Dislike")
 Surprise_Again_Button = Button("Surprise Again", 270, 58, 140, 35)
 highlight_button(Surprise_Again_Button, "Surprise Again")

 for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
     if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
         pygame.quit()
     elif events.type == pygame.MOUSEBUTTONDOWN:
         pos = pygame.mouse.get_pos()
         if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
             current_screen = "menu"
         if Like_Button.x <= pos[0] <= Like_Button.x + 80 and Like_Button.y <= pos[1] <= Like_Button.y + 35:
             surprise_movie_liked = False
             surprise_movie_in_bin = False

             for movie in wishlist:
                 if movie == surprise_me[0]:
                     surprise_movie_liked = True
                     user_notify = "Movie Already Liked"
                     notify_user()
             for movie in bin_list:
                 if movie == surprise_me[0]:
                     surprise_movie_in_bin = True
                     user_notify = "Movie Already In Bin"
                     notify_user()

             if not surprise_movie_liked and not surprise_movie_in_bin:
                 wishlist.append(surprise_me[0])
                 user_notify = "Movie Liked & Added to Wishlist"
                 notify_user()

         if Dislike_Button.x <= pos[0] <= Dislike_Button.x + 80 and Dislike_Button.y <= pos[1] <= Dislike_Button.y + 35:
             surprise_movie_disliked = False
             surprise_movie_in_wishlist = False

             for movie in bin_list:
                 if movie == surprise_me[0]:
                     surprise_movie_disliked = True
                     user_notify = "Movie Already Disliked"
                     notify_user()
             for movie in wishlist:
                 if movie == surprise_me[0]:
                     surprise_movie_in_wishlist = True
                     user_notify = "Movie Already In Wishlist"
                     notify_user()

             if not surprise_movie_disliked and not surprise_movie_in_wishlist:
                 bin_list.append(surprise_me[0])
                 user_notify = "Movie Disliked & Added to Bin"
                 notify_user()

         if (Surprise_Again_Button.x <= pos[0] <= Surprise_Again_Button.x + 120
                 and Surprise_Again_Button.y <= pos[1] <= Surprise_Again_Button.y + 35):
             print("\nSurprise me again button has been clicked")
             get_surprise_results()

 pygame.display.update()
def bin_screen():
 global current_screen
 global bin_info

 screen.blit(background, (x_pos, y_pos))
 bin = pygame.image.load("BinPic.png")
 screen.blit(bin, (460, 55))

 Menu_button = Button("Menu", 257, 300, 120, 35)
 highlight_button(Menu_button, "Menu")

 y = 100
 for movie in bin_list:
     draw_text(movie["Movie_Name"], font, "black", 300, y)
     Remove_Button = Button("Remove", 580, y - 10, 100, 35)
     highlight_button(Remove_Button, "Remove")
     Info_Button = Button("Info", 500, y - 10, 60, 35)
     highlight_button(Info_Button, "Info")
     y = y + 40


 for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
     if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
         pygame.quit()
     elif events.type == pygame.MOUSEBUTTONDOWN:
         pos = pygame.mouse.get_pos()
         if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
             current_screen = "menu"
         if 580 <= pos[0] <= 680 and 90 <= pos[1] <= 125:
             movie = bin_list[0]
             bin_list.remove(movie)
         if 580 <= pos[0] <= 680 and 130 <= pos[1] <= 165:
             movie = bin_list[1]
             bin_list.remove(movie)
         if 580 <= pos[0] <= 680 and 170 <= pos[1] <= 205:
             movie = bin_list[2]
             bin_list.remove(movie)
         if 580 <= pos[0] <= 680 and 210 <= pos[1] <= 245:
             movie = bin_list[3]
             bin_list.remove(movie)
         if 580 <= pos[0] <= 680 and 250 <= pos[1] <= 285:
             movie = bin_list[4]
             bin_list.remove(movie)

         if 500 <= pos[0] <= 560 and 90 <= pos[1] <= 125:
            bin_info = "1"
            current_screen = "bin_info"
         if 500 <= pos[0] <= 560 and 130 <= pos[1] <= 165:
            bin_info = "2"
            current_screen = "bin_info"
         if 500 <= pos[0] <= 560 and 170 <= pos[1] <= 205:
            bin_info = "3"
            current_screen = "bin_info"
         if 500 <= pos[0] <= 560 and 210 <= pos[1] <= 245:
            bin_info = "4"
            current_screen = "bin_info"
         if 500 <= pos[0] <= 560 and 250 <= pos[1] <= 285:
            bin_info = "5"
            current_screen = "bin_info"

 pygame.display.update()
def settings_screen():
 global current_screen
 screen.fill("white")
 screen.blit(background, (x_pos, y_pos))
 settings_img = pygame.image.load("SettingsPic.png")
 screen.blit(settings_img, (460, 55))








 Menu_button = Button("Menu", 257, 300, 120, 35)








 for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
     if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
         pygame.quit()
     elif events.type == pygame.MOUSEBUTTONDOWN:
         pos = pygame.mouse.get_pos()
         if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
             current_screen = "menu"








 highlight_button(Menu_button, "Menu")








 pygame.display.update()


def question1_screen():
 global current_screen
 global screen
 global font
 global genre
 global user_notify

 print("The user is now at", current_screen)

 genre_text = "click here to type answer..."
 input_rect = pygame.Rect(300, 150, 200, 40)
 colour_active = pygame.Color("lightskyblue3")
 colour_passive = pygame.Color(190, 190, 190)
 colour = colour_passive

 active = False


 run = True
 while run:
     screen.blit(background, (x_pos, y_pos))
     questions_title = pygame.image.load("QuestionsPic.png")
     screen.blit(questions_title, (460, 55))




     draw_text("Question 1: What Genre of Movie would you like to watch?", font, "black", 300, 100)


     Menu_button = Button("Menu", 680, 55, 100, 35)
     highlight_button(Menu_button, "Menu")
     I_Dont_Mind = Button("I Dont Mind", 520, 150, 200, 40)
     highlight_button(I_Dont_Mind, "I Dont Mind")
     Restart_Q = Button("Restart Q", 410, 200, 90, 60)
     highlight_button(Restart_Q, "Restart Q")
     Stop_Q = Button("Stop Q", 520, 200, 90, 60)
     highlight_button(Stop_Q, "Stop Q")
     Next_Q = Button("Next Q", 630, 200, 90, 60)
     highlight_button(Next_Q, "Next Q")

     for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
         if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
             pygame.quit()

         if events.type == pygame.MOUSEBUTTONDOWN:
             pos = pygame.mouse.get_pos()
             if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                 current_screen = "menu" #go to menu screen
                 run = False
             if I_Dont_Mind.x <= pos[0] <= I_Dont_Mind.x + 200 and I_Dont_Mind.y <= pos[1] <= I_Dont_Mind.y + 40:
                 genre_text = "" #since the user doesn't have a preference
                 genre = genre_text #genre should then be empty
                 current_screen = "question2" #go to next question
                 run = False
             if Restart_Q.x <= pos[0] <= Restart_Q.x + 90 and Restart_Q.y <= pos[1] <= Restart_Q.y + 60:
                 genre = genre_text
                 genre_text = ""
                 current_screen = "question1" #since the user wants to restart the process
                 run = False
             if Stop_Q.x <= pos[0] <= Stop_Q.x + 90 and Stop_Q.y <= pos[1] <= Stop_Q.y + 60:
                 genre = genre_text
                 genre_text = ""
                 get_results() #user does not want to answer anymore questions
                 run = False
             if Next_Q.x <= pos[0] <= Next_Q.x + 90 and Next_Q.y <= pos[1] <= Next_Q.y + 60:
                 if genre_text == "click here to type answer..." or genre_text == "":
                     user_notify = "No Answer"
                     notify_user()
                 else:
                    genre = genre_text
                    genre_text = ""
                    current_screen = "question2" #go to the next question
                    run = False
             if input_rect.x <= pos[0] <= input_rect.x + 200 and input_rect.y <= pos[1] <= input_rect.y + 32:
                 genre_text = ""
                 active = True
             else:
                 active = False


         if events.type == pygame.KEYDOWN:
             # event for if a key is pressed
             if events.key == pygame.K_BACKSPACE:
                 # backspace key
                 genre_text = genre_text[:-1]
                 # removes last character of user_input
             elif events.key == pygame.K_RETURN:
                 # enter key
                 # so I can test to see if it works
                 if genre_text == "click here to type answer..." or genre_text == "":
                     user_notify = "No Answer"
                     notify_user()
                 else:
                    genre = genre_text
                    genre_text = ""
                    # so user input is removed
                    # when screen is switched
                    current_screen = "question2"
                    run = False
                    # exit the loop
             else:
                 genre_text += events.unicode
                 # enters character to user input


         if active:
             colour = colour_active
             # colour when user_input has been clicked
         else:
             colour = colour_passive
             # colour when user_input has been clicked


         pygame.draw.rect(screen, colour, input_rect)  # draw input box
         pygame.draw.rect(screen, (0, 0, 0), input_rect, 3)
         # draw border for input box
         text_surface = font.render(genre_text, True, (0, 0, 0))
         # create surface for user input text to be written on
         screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
         # combine the user input text to the input box
         pygame.display.flip()


 pygame.display.update()
def question2_screen():
 global current_screen
 global screen
 global font
 global age
 global user_notify

 age_text = "click here to type answer..."
 input_rect = pygame.Rect(300, 150, 200, 40)
 colour_active = pygame.Color("lightskyblue3")
 colour_passive = pygame.Color(190, 190, 190)
 colour = colour_passive

 active = False

 run = True
 while run:
     screen.fill("white")
     screen.blit(background, (x_pos, y_pos))
     questions_title = pygame.image.load("QuestionsPic.png")
     screen.blit(questions_title, (460, 55))

     draw_text("Question 2: What is your age?", font, "black", 300, 100)

     Menu_button = Button("Menu", 680, 55, 100, 35) #So user can go to menu
     highlight_button(Menu_button, "Menu")
     Prev_Q = Button("Prev Q", 300, 200, 90, 60) #
     highlight_button(Prev_Q, "Prev Q")
     Restart_Q = Button("Restart Q", 410, 200, 90, 60)
     highlight_button(Restart_Q, "Restart Q")
     Next_Q = Button("Next Q", 630, 200, 90, 60)
     highlight_button(Next_Q, "Next Q")

     for events in pygame.event.get():
         if events.type == pygame.QUIT:
             pygame.quit()
         if events.type == pygame.MOUSEBUTTONDOWN:
             pos = pygame.mouse.get_pos()
             if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                 current_screen = "menu"
                 run = False
             if Prev_Q.x <= pos[0] <= Prev_Q.x + 90 and Prev_Q.y <= pos[1] <= Prev_Q.y + 60:
                 age = age_text
                 age_text = ""
                 current_screen = "question1"
                 run = False
             if Next_Q.x <= pos[0] <= Next_Q.x + 90 and Next_Q.y <= pos[1] <= Next_Q.y + 60:
                 if age_text == "click here to type answer..." or age_text == "":
                     user_notify = "No Answer"
                     notify_user()
                 else:
                    age = age_text
                    age_text = ""
                    current_screen = "question3" #go to the next question
                    run = False
             if Restart_Q.x <= pos[0] <= Restart_Q.x + 90 and Restart_Q.y <= pos[1] <= Restart_Q.y + 60:
                 age = age_text
                 age_text = ""
                 current_screen = "question1"
                 run = False
             if input_rect.x <= pos[0] <= input_rect.x + 140 and input_rect.y <= pos[1] <= input_rect.y + 32:
                 age_text = ""
                 active = True
             else:
                 active = False


         if events.type == pygame.KEYDOWN:
             if events.key == pygame.K_BACKSPACE:
                 age_text = age_text[:-1]
             elif events.key == pygame.K_RETURN:
                 if age_text == "click here to type answer..." or age_text == "":
                     user_notify = "No Answer"
                     notify_user()
                 else:
                    age = age_text
                    age_text = ""
                    current_screen = "question3"
                    run = False
             else:
                 age_text += events.unicode

         if active:
             colour = colour_active
         else:
             colour = colour_passive


         pygame.draw.rect(screen, colour, input_rect)
         pygame.draw.rect(screen, (0, 0, 0), input_rect, 3)
         text_surface = font.render(age_text, True, (0, 0, 0))
         screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
         input_rect.w = max(200, text_surface.get_width() + 10)
         pygame.display.flip()


 pygame.display.update()
def question3_screen():
 global current_screen
 global screen
 global font
 global minutes
 global user_notify

 print("The user is currently at", current_screen)

 input_rect = pygame.Rect(300, 150, 200, 40)
 colour_active = pygame.Color("lightskyblue3")
 colour_passive = pygame.Color(190, 190, 190)
 colour = colour_passive
 minutes_text = "click here to type answer..."

 active = False


 run = True
 while run:
     screen.fill("white")
     screen.blit(background, (x_pos, y_pos))
     questions_title = pygame.image.load("QuestionsPic.png")
     screen.blit(questions_title, (460, 55))


     draw_text("Question 3: What is your ideal movie length in minutes?", font, "black", 300, 100)


     Menu_button = Button("Menu", 680, 55, 100, 35)
     highlight_button(Menu_button, "Menu")
     I_Dont_Mind = Button("I Dont Mind", 520, 150, 200, 40)
     highlight_button(I_Dont_Mind, "I Dont Mind")
     Prev_Q = Button("Prev Q", 300, 200, 90, 60)
     highlight_button(Prev_Q, "Prev Q")
     Restart_Q = Button("Restart Q", 410, 200, 90, 60)
     highlight_button(Restart_Q, "Restart Q")
     Stop_Q = Button("Stop Q", 520, 200, 90, 60)
     highlight_button(Stop_Q, "Stop Q")
     Next_Q = Button("Next Q", 630, 200, 90, 60)
     highlight_button(Next_Q, "Next Q")


     for events in pygame.event.get():
         if events.type == pygame.QUIT:
             pygame.quit()
         if events.type == pygame.MOUSEBUTTONDOWN:
             pos = pygame.mouse.get_pos()
             if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                 # if menu button is clicked
                 current_screen = "menu"
                 # user is taken to menu screen
                 run = False
             if I_Dont_Mind.x <= pos[0] <= I_Dont_Mind.x + 200 and I_Dont_Mind.y <= pos[1] <= I_Dont_Mind.y + 40:
                 # if I don't mind button is clicked
                 minutes_text = ""
                 #since the user does not have a preference minutes_text is set to nothing
                 minutes = minutes_text
                 current_screen = "question4"
                 #user will be taken to next menu screen
                 run = False
             if Prev_Q.x <= pos[0] <= Prev_Q.x + 90 and Prev_Q.y <= pos[1] <= Prev_Q.y + 60:
                 # If previous question buttons is clicked
                 current_screen = "question2"
                 # user will be taken to the previous question screen
                 run = False
             if Restart_Q.x <= pos[0] <= Restart_Q.x + 90 and Restart_Q.y <= pos[1] <= Restart_Q.y + 60:
                 # If restart button is clicked
                 current_screen = "question1"
                 # user will be taken to the first question screen
                 run = False
             if Stop_Q.x <= pos[0] <= Stop_Q.x + 90 and Stop_Q.y <= pos[1] <= Stop_Q.y + 60:
                 print("Stop Question button has been clicked")
                 # If stop questions button is clicked
                 if minutes_text == "click here to type answer...":
                      minutes_text = ""
                      minutes = minutes_text
                 else:
                     minutes = minutes_text
                     minutes_text = ""
                 get_results()
                 # get movie results for user
                 run = False
             if Next_Q.x <= pos[0] <= Next_Q.x + 90 and Next_Q.y <= pos[1] <= Next_Q.y + 60:
                 print("Next Question button has been clicked")
                 # If next question button is clicked
                 if minutes_text == "click here to type answer..." or minutes_text == "":
                     user_notify = "No Answer"
                     notify_user()
                 else:
                    minutes = minutes_text
                    minutes_text = ""
                    current_screen = "question4"
                    # user is taken to the next question screen
                    run = False
             if input_rect.x <= pos[0] <= input_rect.x + 140 and input_rect.y <= pos[1] <= input_rect.y + 32:
                 minutes_text = ""
                 active = True
             else:
                 active = False


         if events.type == pygame.KEYDOWN:
             if events.key == pygame.K_BACKSPACE:
                 minutes_text = minutes_text[:-1]
             elif events.key == pygame.K_RETURN:
                 if minutes_text == "click here to type answer..." or minutes_text == "":
                     user_notify = "No Answer"
                     notify_user()
                 else:
                    minutes = minutes_text
                    minutes_text = ""
                    print("\nThe current screen is", current_screen)
                    current_screen = "question4"
                    run = False
             else:
                 minutes_text += events.unicode


         if active:
             colour = colour_active
         else:
             colour = colour_passive


         pygame.draw.rect(screen, colour, input_rect)
         pygame.draw.rect(screen, (0, 0, 0), input_rect, 3)
         text_surface = font.render(minutes_text, True, (0, 0, 0))
         screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
         input_rect.w = max(200, text_surface.get_width() + 10)
         pygame.display.flip()



 pygame.display.update()
def question4_screen():
  global current_screen
  global screen
  global font
  global rating
  global user_notify

  print("The user is now at", current_screen)
  print("The user has entered", minutes, "minutes")

  input_rect = pygame.Rect(300, 150, 200, 40)
  colour_active = pygame.Color("lightskyblue3")
  colour_passive = pygame.Color(190, 190, 190)
  colour = colour_passive
  rating_text = "click here to type answer..."

  active = False

  run = True
  while run:
      screen.fill("white")
      screen.blit(background, (x_pos, y_pos))
      questions_title = pygame.image.load("QuestionsPic.png")
      screen.blit(questions_title, (460, 55))

      draw_text("Question 4: What is your ideal movie rating?", font, "black", 300, 100)

      Menu_button = Button("Menu", 680, 55, 100, 35)
      highlight_button(Menu_button, "Menu")
      I_Dont_Mind = Button("I Dont Mind", 520, 150, 200, 40)
      highlight_button(I_Dont_Mind, "I Dont Mind")
      Prev_Q = Button("Prev Q", 300, 200, 90, 60)
      highlight_button(Prev_Q, "Prev Q")
      Restart_Q = Button("Restart Q", 410, 200, 90, 60)
      highlight_button(Restart_Q, "Restart Q")
      Stop_Q = Button("Stop Q", 520, 200, 90, 60)
      highlight_button(Stop_Q, "Stop Q")
      Next_Q = Button("Next Q", 630, 200, 90, 60)
      highlight_button(Next_Q, "Next Q")

      for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
          if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
              pygame.quit()
          if events.type == pygame.MOUSEBUTTONDOWN:
              pos = pygame.mouse.get_pos()
              if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                  current_screen = "menu"
                  run = False
              if I_Dont_Mind.x <= pos[0] <= I_Dont_Mind.x + 200 and I_Dont_Mind.y <= pos[1] <= I_Dont_Mind.y + 40:
                  rating_text = ""
                  rating = rating_text
                  current_screen = "question5"
                  run = False
              if Prev_Q.x <= pos[0] <= Prev_Q.x + 90 and Prev_Q.y <= pos[1] <= Prev_Q.y + 60:
                  rating = rating_text
                  rating_text = ""
                  current_screen = "question3"
                  run = False
              if Restart_Q.x <= pos[0] <= Restart_Q.x + 90 and Restart_Q.y <= pos[1] <= Restart_Q.y + 60:
                  rating = rating_text
                  rating_text = ""
                  current_screen = "question1"
                  run = False
              if Stop_Q.x <= pos[0] <= Stop_Q.x + 90 and Stop_Q.y <= pos[1] <= Stop_Q.y + 60:
                  if rating_text == "click here to type answer...":
                      rating_text = ""
                      rating = rating_text
                  else:
                      rating = rating_text
                      rating_text = ""
                  get_results()
                  run = False
              if Next_Q.x <= pos[0] <= Next_Q.x + 90 and Next_Q.y <= pos[1] <= Next_Q.y + 60:
                  if rating_text == "click here to type answer..." or rating_text == "":
                    user_notify = "No Answer"
                    notify_user()
                  else:
                    rating = rating_text
                    rating_text = ""
                    current_screen = "question5"
                    run = False
              if input_rect.x <= pos[0] <= input_rect.x + 140 and input_rect.y <= pos[1] <= input_rect.y + 32:
                  rating_text = ""
                  active = True
              else:
                  active = False

          if events.type == pygame.KEYDOWN:
              if events.key == pygame.K_BACKSPACE:
                  rating_text = rating_text[:-1]
              elif events.key == pygame.K_RETURN:
                  if rating_text == "click here to type answer..." or rating_text == "":
                    user_notify = "No Answer"
                    notify_user()
                  else:
                    rating = rating_text
                    rating_text = ""
                    print("\nThe current screen is", current_screen)
                    current_screen = "question5"
                    run = False
              else:
                  rating_text += events.unicode

          if active:
              colour = colour_active
          else:
              colour = colour_passive

          pygame.draw.rect(screen, colour, input_rect)
          pygame.draw.rect(screen, (0, 0, 0), input_rect, 3)
          text_surface = font.render(rating_text, True, (0, 0, 0))
          screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
          input_rect.w = max(200, text_surface.get_width() + 10)
          pygame.display.flip()

  pygame.display.update()
def question5_screen():
  global current_screen
  global screen
  global font
  global language
  global user_notify

  input_rect = pygame.Rect(300, 150, 200, 40)
  colour_active = pygame.Color("lightskyblue3")
  colour_passive = pygame.Color(190, 190, 190)
  colour = colour_passive
  language_text = "click here to type answer..."


  active = False

  run = True
  while run:
      screen.fill("white")
      screen.blit(background, (x_pos, y_pos))
      questions_title = pygame.image.load("QuestionsPic.png")
      screen.blit(questions_title, (460, 55))

      draw_text("Question 5: What would you like the language of the movie to be?", font, "black", 300, 100)

      Menu_button = Button("Menu", 680, 55, 100, 35)
      highlight_button(Menu_button, "Menu")
      I_Dont_Mind = Button("I Dont Mind", 520, 150, 200, 40)
      highlight_button(I_Dont_Mind, "I Dont Mind")
      Prev_Q = Button("Prev Q", 300, 200, 90, 60)
      highlight_button(Prev_Q, "Prev Q")
      Restart_Q = Button("Restart Q", 410, 200, 90, 60)
      highlight_button(Restart_Q, "Restart Q")
      Stop_Q = Button("Stop Q", 520, 200, 90, 60)
      highlight_button(Stop_Q, "Stop Q")
      Next_Q = Button("Next Q", 630, 200, 90, 60)
      highlight_button(Next_Q, "Next Q")

      for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
          if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
              pygame.quit()
          if events.type == pygame.MOUSEBUTTONDOWN:
              pos = pygame.mouse.get_pos()
              if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                  current_screen = "menu"
                  run = False
              if I_Dont_Mind.x <= pos[0] <= I_Dont_Mind.x + 200 and I_Dont_Mind.y <= pos[1] <= I_Dont_Mind.y + 40:
                  language_text = ""
                  language = language_text
                  current_screen = "question6"
                  run = False
              if Prev_Q.x <= pos[0] <= Prev_Q.x + 90 and Prev_Q.y <= pos[1] <= Prev_Q.y + 60:
                  language = language_text
                  language_text = ""
                  current_screen = "question4"
                  run = False
              if Restart_Q.x <= pos[0] <= Restart_Q.x + 90 and Restart_Q.y <= pos[1] <= Restart_Q.y + 60:
                  language = language_text
                  language_text = ""
                  current_screen = "question1"
                  run = False
              if Stop_Q.x <= pos[0] <= Stop_Q.x + 90 and Stop_Q.y <= pos[1] <= Stop_Q.y + 60:
                  if language_text == "click here to type answer...":
                      language_text = ""
                      language = language_text
                  else:
                      language = language_text
                      language_text = ""
                  get_results()
                  run = False
              if Next_Q.x <= pos[0] <= Next_Q.x + 90 and Next_Q.y <= pos[1] <= Next_Q.y + 60:
                  if language_text == "click here to type answer..." or language_text == "":
                      user_notify = "No Answer"
                      notify_user()
                  else:
                    language = language_text
                    language_text = ""
                    current_screen = "question6"
                    run = False
              if input_rect.x <= pos[0] <= input_rect.x + 140 and input_rect.y <= pos[1] <= input_rect.y + 32:
                  language_text = ""
                  active = True
              else:
                  active = False

          if events.type == pygame.KEYDOWN:
              if events.key == pygame.K_BACKSPACE:
                  language_text = language_text[:-1]
              elif events.key == pygame.K_RETURN:
                  if language_text == "click here to type answer..." or language_text == "":
                      user_notify = "No Answer"
                      notify_user()
                  else:
                    language = language_text
                    language_text = ""
                    print("\nThe current screen is", current_screen)
                    current_screen = "question6"
                    run = False
              else:
                  language_text += events.unicode

          if active:
              colour = colour_active
          else:
              colour = colour_passive

          pygame.draw.rect(screen, colour, input_rect)
          pygame.draw.rect(screen, (0, 0, 0), input_rect, 3)
          text_surface = font.render(language_text, True, (0, 0, 0))
          screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
          input_rect.w = max(200, text_surface.get_width() + 10)
          pygame.display.flip()

  pygame.display.update()
def question6_screen():
  global current_screen
  global screen
  global font
  global actor
  global user_notify

  input_rect = pygame.Rect(300, 150, 200, 40)
  colour_active = pygame.Color("lightskyblue3")
  colour_passive = pygame.Color(190, 190, 190)
  colour = colour_passive
  actor_text = "click here to type answer..."

  active = False

  run = True
  while run:
      screen.fill("white")
      screen.blit(background, (x_pos, y_pos))
      questions_title = pygame.image.load("QuestionsPic.png")
      screen.blit(questions_title, (460, 55))


      wrap_text(screen, "Question 6: What would you like the main character to be a particular actor?", font, "black", 300, 100, 500)


      Menu_button = Button("Menu", 680, 55, 100, 35)
      highlight_button(Menu_button, "Menu")
      I_Dont_Mind = Button("I Dont Mind", 520, 150, 200, 40)
      highlight_button(I_Dont_Mind, "I Dont Mind")
      Prev_Q = Button("Prev Q", 300, 200, 90, 60)
      highlight_button(Prev_Q, "Prev Q")
      Restart_Q = Button("Restart Q", 410, 200, 90, 60)
      highlight_button(Restart_Q, "Restart Q")
      Stop_Q = Button("Stop Q", 520, 200, 90, 60)
      highlight_button(Stop_Q, "Stop Q")
      Next_Q = Button("Next Q", 630, 200, 90, 60)
      highlight_button(Next_Q, "Next Q")

      for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
          if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
              pygame.quit()
          if events.type == pygame.MOUSEBUTTONDOWN:
              pos = pygame.mouse.get_pos()
              if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                  current_screen = "menu"
                  run = False
              if I_Dont_Mind.x <= pos[0] <= I_Dont_Mind.x + 200 and I_Dont_Mind.y <= pos[1] <= I_Dont_Mind.y + 40:
                  actor_text = ""
                  actor = actor_text
                  current_screen = "question7"
                  run = False
              if Prev_Q.x <= pos[0] <= Prev_Q.x + 90 and Prev_Q.y <= pos[1] <= Prev_Q.y + 60:
                  actor = actor_text
                  actor_text = ""
                  current_screen = "question5"
                  run = False
              if Restart_Q.x <= pos[0] <= Restart_Q.x + 90 and Restart_Q.y <= pos[1] <= Restart_Q.y + 60:
                  actor = actor_text
                  actor_text = ""
                  current_screen = "question1"
                  run = False
              if Stop_Q.x <= pos[0] <= Stop_Q.x + 90 and Stop_Q.y <= pos[1] <= Stop_Q.y + 60:
                  if actor_text == "click here to type answer...":
                      actor_text = ""
                      actor = actor_text
                  else:
                      actor = actor_text
                      actor_text = ""
                  get_results()
                  run = False
              if Next_Q.x <= pos[0] <= Next_Q.x + 90 and Next_Q.y <= pos[1] <= Next_Q.y + 60:
                  if actor_text == "click here to type answer..." or actor_text == "":
                      user_notify = "No Answer"
                      notify_user()
                  else:
                    actor = actor_text
                    actor_text = ""
                    current_screen = "question7"
                    run = False
              if input_rect.x <= pos[0] <= input_rect.x + 140 and input_rect.y <= pos[1] <= input_rect.y + 32:
                  actor_text = ""
                  active = True
              else:
                  active = False

          if events.type == pygame.KEYDOWN:
              if events.key == pygame.K_BACKSPACE:
                  actor_text = actor_text[:-1]
              elif events.key == pygame.K_RETURN:
                  if actor_text == "click here to type answer..." or actor_text == "":
                      user_notify = "No Answer"
                      notify_user()
                  else:
                    actor = actor_text
                    actor_text = ""
                    print("\nThe current screen is", current_screen)
                    current_screen = "question7"
                    run = False
              else:
                  actor_text += events.unicode

          if active:
              colour = colour_active
          else:
              colour = colour_passive

          pygame.draw.rect(screen, colour, input_rect)
          pygame.draw.rect(screen, (0, 0, 0), input_rect, 3)
          text_surface = font.render(actor_text, True, (0, 0, 0))
          screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
          input_rect.w = max(200, text_surface.get_width() + 10)
          pygame.display.flip()

  pygame.display.update()
def question7_screen():
  global current_screen
  global screen
  global font
  global streaming_platform
  global user_notify

  input_rect = pygame.Rect(300, 150, 200, 40)
  colour_active = pygame.Color("lightskyblue3")
  colour_passive = pygame.Color(190, 190, 190)
  colour = colour_passive
  streaming_platform_text = "click here to type answer..."

  active = False

  run = True
  while run:
      screen.fill("white")
      screen.blit(background, (x_pos, y_pos))
      questions_title = pygame.image.load("QuestionsPic.png")
      screen.blit(questions_title, (460, 55))

      wrap_text(screen,"Question 7: Which streaming platform would you like the movie to be available on?", font, "black", 300, 100, 500)

      Menu_button = Button("Menu", 680, 55, 100, 35)
      highlight_button(Menu_button, "Menu")
      I_Dont_Mind = Button("I Dont Mind", 520, 150, 200, 40)
      highlight_button(I_Dont_Mind, "I Dont Mind")
      Prev_Q = Button("Prev Q", 300, 200, 90, 60)
      highlight_button(Prev_Q, "Prev Q")
      Restart_Q = Button("Restart Q", 410, 200, 90, 60)
      highlight_button(Restart_Q, "Restart Q")
      Stop_Q = Button("Stop Q", 520, 200, 90, 60)
      highlight_button(Stop_Q, "Stop Q")
      Next_Q = Button("Next Q", 630, 200, 90, 60)
      highlight_button(Next_Q, "Next Q")


      for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
          if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
              pygame.quit()
          if events.type == pygame.MOUSEBUTTONDOWN:
              pos = pygame.mouse.get_pos()
              if Menu_button.x <= pos[0] <= Menu_button.x + 120 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                  current_screen = "menu"
                  run = False
              if I_Dont_Mind.x <= pos[0] <= I_Dont_Mind.x + 200 and I_Dont_Mind.y <= pos[1] <= I_Dont_Mind.y + 40:
                  streaming_platform_text = ""
                  streaming_platform = streaming_platform_text
                  get_results()
                  run = False
              if Prev_Q.x <= pos[0] <= Prev_Q.x + 90 and Prev_Q.y <= pos[1] <= Prev_Q.y + 60:
                  streaming_platform = streaming_platform_text
                  streaming_platform_text = ""
                  current_screen = "question6"
                  run = False
              if Restart_Q.x <= pos[0] <= Restart_Q.x + 90 and Restart_Q.y <= pos[1] <= Restart_Q.y + 60:
                  streaming_platform = streaming_platform_text
                  streaming_platform_text = ""
                  current_screen = "question1"
                  run = False
              if Stop_Q.x <= pos[0] <= Stop_Q.x + 90 and Stop_Q.y <= pos[1] <= Stop_Q.y + 60:
                  if streaming_platform_text == "click here to type answer...":
                      streaming_platform_text = ""
                      streaming_platform = streaming_platform_text
                  else:
                      streaming_platform = streaming_platform_text
                      streaming_platform_text = ""
                  get_results()
                  run = False
              if Next_Q.x <= pos[0] <= Next_Q.x + 90 and Next_Q.y <= pos[1] <= Next_Q.y + 60:
                  if streaming_platform_text == "click here to type answer..." or streaming_platform_text == "":
                     user_notify = "No Answer"
                     notify_user()
                  else:
                     streaming_platform = streaming_platform_text
                     streaming_platform_text = ""
                     get_results()
                     run = False
              if input_rect.x <= pos[0] <= input_rect.x + 140 and input_rect.y <= pos[1] <= input_rect.y + 32:
                  streaming_platform_text = ""
                  active = True
              else:
                  active = False


          if events.type == pygame.KEYDOWN:
              if events.key == pygame.K_BACKSPACE:
                  streaming_platform_text = streaming_platform_text[:-1]
              elif events.key == pygame.K_RETURN:
                  if streaming_platform_text == "click here to type answer..." or streaming_platform_text == "":
                     user_notify = "No Answer"
                     notify_user()
                  else:
                    streaming_platform = streaming_platform_text
                    streaming_platform_text = ""
                    print("\nThe current screen is", current_screen)
                    get_results()
                    run = False
              else:
                  streaming_platform_text += events.unicode

          if active:
              colour = colour_active
          else:
              colour = colour_passive

          pygame.draw.rect(screen, colour, input_rect)
          pygame.draw.rect(screen, (0, 0, 0), input_rect, 3)
          text_surface = font.render(streaming_platform_text, True, (0, 0, 0))
          screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
          input_rect.w = max(200, text_surface.get_width() + 10)
          pygame.display.flip()

  pygame.display.update()

def results_screen():
    global current_screen
    global screen
    global font
    global run
    global info
    global user_notify



    screen.blit(background, (x_pos, y_pos))
    results_title = pygame.image.load("ResultsPic.png")
    screen.blit(results_title, (460, 65))


    y = 140
    for movie in shown_movie:
      draw_text(movie["Movie_Name"], font, "black", 250, y)
      y = y + 70

    draw_text("Here are your three movies to choose from:", font, "black", 370, 100)

    Finish_button = Button("Finish", 700, 55, 80, 35)
    highlight_button(Finish_button, "Finish")
    Restart_button = Button("Restart", 250, 55, 80, 35)
    highlight_button(Restart_button, "Restart")

    Movie_Change_0 = Button("Change Movie", 250, 160, 150, 40)
    highlight_button(Movie_Change_0, "Change Movie")
    Movie_Change_1 = Button("Change Movie", 250, 230, 150, 40)
    highlight_button(Movie_Change_1, "Change Movie")
    Movie_Change_2 = Button("Change Movie", 250, 300, 150, 40)
    highlight_button(Movie_Change_2, "Change Movie")

    Info_1 = Button("Info", 500, 140, 70, 60)
    highlight_button(Info_1, "Info")
    Info_2 = Button("Info", 500, 210, 70, 60)
    highlight_button(Info_2, "Info")
    Info_3 = Button("Info", 500, 280, 70, 60)
    highlight_button(Info_3, "Info")
    Like_1 = Button("Like", 600, 140, 70, 60)
    highlight_button(Like_1, "Like")
    Like_2 = Button("Like", 600, 210, 70, 60)
    highlight_button(Like_2, "Like")
    Like_3 = Button("Like", 600, 280, 70, 60)
    highlight_button(Like_3, "Like")
    Dislike_1 = Button("Dislike", 700, 140, 70, 60)
    highlight_button(Dislike_1, "Dislike")
    Dislike_2 = Button("Dislike", 700, 210, 70, 60)
    highlight_button(Dislike_2, "Dislike")
    Dislike_3 = Button("Dislike", 700, 280, 70, 60)
    highlight_button(Dislike_3, "Dislike")

    for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
        if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
            pygame.quit()
        if events.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            if Finish_button.x <= pos[0] <= Finish_button.x + 80 and Finish_button.y <= pos[1] <= Finish_button.y + 35:
                for movie in ideal_movie:
                    ideal_movie.remove(movie)
                    CurrentMovieData.append(movie)
                current_screen = "menu"
            if Restart_button.x <= pos[0] <= Restart_button.x + 80 and Restart_button.y <= pos[1] <= Restart_button.y + 35:
                for movie in ideal_movie:
                    ideal_movie.remove(movie)
                    CurrentMovieData.append(movie)
                current_screen = "question1"

            if Info_1.x <= pos[0] <= Info_1.x + 70 and Info_1.y <= pos[1] <= Info_1.y + 60:
                # if the user clicks on the first (top) info button
                info = "1"
                # global variable info set to "1"
                current_screen = "info"
                # user is then taken to the info screen
            if Info_2.x <= pos[0] <= Info_2.x + 70 and Info_2.y <= pos[1] <= Info_2.y + 60:
                info = "2"
                current_screen = "info"
            if Info_3.x <= pos[0] <= Info_3.x + 70 and Info_3.y <= pos[1] <= Info_3.y + 60:
                info = "3"
                current_screen = "info"

            if Like_1.x <= pos[0] <= Like_1.x + 70 and Like_1.y <= pos[1] <= Like_1.y + 60:
                movie_two_liked = False
                movie_two_in_bin = False

                for movie in wishlist:
                    if movie == shown_movie[0]:
                        movie_two_liked = True
                        user_notify = "Movie Already Liked"
                        notify_user()
                for movie in bin_list:
                    if movie == shown_movie[0]:
                        movie_two_in_bin = True
                        user_notify = "Movie Already In Bin"
                        notify_user()

                if not movie_two_liked and not movie_two_in_bin:
                    wishlist.append(shown_movie[0])
                    user_notify = "Movie Liked & Added to Wishlist"
                    notify_user()
            if Like_2.x <= pos[0] <= Like_2.x + 70 and Like_2.y <= pos[1] <= Like_2.y + 60:
                movie_two_liked = False
                movie_two_in_bin = False

                for movie in wishlist:
                    if movie == shown_movie[1]:
                        movie_two_liked = True
                        user_notify = "Movie Already Liked"
                        notify_user()
                for movie in bin_list:
                    if movie == shown_movie[1]:
                        movie_two_in_bin = True
                        user_notify = "Movie Already In Bin"
                        notify_user()

                if not movie_two_liked and not movie_two_in_bin:
                    wishlist.append(shown_movie[1])
                    user_notify = "Movie Liked & Added to Wishlist"
                    notify_user()
            if Like_3.x <= pos[0] <= Like_3.x + 70 and Like_3.y <= pos[1] <= Like_3.y + 60:
                movie_three_liked = False
                movie_three_in_bin = False
                for movie in wishlist:
                    if movie == shown_movie[2]:
                        movie_three_liked = True
                        user_notify = "Movie Already Liked"
                        notify_user()
                for movie in bin_list:
                    if movie == shown_movie[2]:
                        movie_three_in_bin = True
                        user_notify = "Movie Already In Bin"
                        notify_user()
                if not movie_three_liked and not movie_three_in_bin:
                    wishlist.append(shown_movie[2])
                    user_notify = "Movie Liked & Added to Wishlist"
                    notify_user()

            if Dislike_1.x <= pos[0] <= Dislike_1.x + 70 and Dislike_1.y <= pos[1] <= Dislike_1.y + 60:
                # If the user clicks the first (top) dislike button
                print("\nFirst dislike button has been clicked")
                movie_one_disliked = False
                movie_one_in_wishlist = False
                # Originally set to has not been disliked

                for movie in bin_list:
                    # checks each movie in bin list
                    if movie == shown_movie[0]:
                        # if movie in list, is the movie being disliked
                        print("Movie is already in bin")
                        # Output this message in the console
                        movie_one_disliked = True
                        # Change to movie has been disliked
                        print("Name of Movie: ", shown_movie[0]["Movie_Name"])
                        user_notify = "Movie Already Disliked"
                        notify_user()
                for movie in wishlist:
                    # checks each movie in wishlist
                    if movie == shown_movie[0]:
                        # if movie in list, is the movie being disliked
                        print("Movie is already in wishlist")
                        # Output this message in the console
                        movie_one_in_wishlist = True
                        # Change to movie is already in wishlist
                        user_notify = "Movie Already In Wishlist"
                        notify_user()

                if not movie_one_disliked and not movie_one_in_wishlist:
                    # if movie was not in list (therefore not disliked)
                    print("Movie is now in bin")
                    bin_list.append(shown_movie[0])
                    # Add to the bin list
                    print("Name of Movie: ", shown_movie[0]["Movie_Name"])
                    user_notify = "Movie Disliked & Added to Bin"
                    notify_user()
            if Dislike_2.x <= pos[0] <= Dislike_2.x + 70 and Dislike_2.y <= pos[1] <= Dislike_2.y + 60:
                movie_three_disliked = False
                movie_three_in_wishlist = False

                for movie in bin_list:
                    if movie == shown_movie[1]:
                        movie_three_disliked = True
                        user_notify = "Movie Already Disliked"
                        notify_user()

                for movie in wishlist:
                    if movie == shown_movie[1]:
                        movie_three_in_wishlist = True
                        user_notify = "Movie Already In Wishlist"
                        notify_user()

                if not movie_three_disliked and not movie_three_in_wishlist:
                    bin_list.append(shown_movie[1])
                    user_notify = "Movie Disliked & Added to Bin"
                    notify_user()
            if Dislike_3.x <= pos[0] <= Dislike_3.x + 70 and Dislike_3.y <= pos[1] <= Dislike_3.y + 60:
                movie_three_disliked = False
                movie_three_in_wishlist = False
                for movie in bin_list:
                    if movie == shown_movie[2]:
                        movie_three_disliked = True
                        user_notify = "Movie Already Disliked"
                        notify_user()
                for movie in wishlist:
                    if movie == shown_movie[2]:
                        movie_three_in_wishlist = True
                        user_notify = "Movie Already In Wishlist"
                        notify_user()
                if not movie_three_disliked and not movie_three_in_wishlist:
                    bin_list.append(shown_movie[2])
                    user_notify = "Movie Disliked & Added to Bin"
                    notify_user()

            if Movie_Change_0.x <= pos[0] <= Movie_Change_0.x + 150 and Movie_Change_0.y <= pos[1] <= Movie_Change_0.y + 40:
                if len(ideal_movie) < 1:
                    user_notify = "No more ideal movies left"
                    notify_user()

                else:
                    # If the first (top) change movie button is clicked
                    shown_movie.pop(0)
                    # removes first movie from the results screen
                    new_movie = random.sample(ideal_movie, k=1)
                    # randomly finds movie from movies left in the ideal_movie list
                    # k=1 since I only want to find one movie
                    shown_movie.insert(0, new_movie[0])
                    # insert this movie in the position where the old movie used to be
                    for movie in new_movie:
                        ideal_movie.remove(movie)
                        # remove new shown movie from ideal movie list
                        # so it is not shown to the user again
            if Movie_Change_1.x <= pos[0] <= Movie_Change_1.x + 150 and Movie_Change_1.y <= pos[1] <= Movie_Change_1.y + 40:
            #If middle (second) movie change button is clicked
                print("Middle Movie Change button  has been clicked")
                print("There are ", len(ideal_movie), " movies left")
                if len(ideal_movie) < 1:
                #If there are no more ideal movies left
                    user_notify = "No more ideal movies left"
                    #set user_notify to appropriate message
                    print(user_notify)
                    notify_user()
                    #call function to notify user on the results screen
                else:
                    shown_movie.pop(1)
                    new_movie = random.sample(ideal_movie, k=1)
                    shown_movie.insert(1, new_movie[0])
                    for movie in new_movie:
                        ideal_movie.remove(movie)
            if Movie_Change_2.x <= pos[0] <= Movie_Change_2.x + 150 and Movie_Change_2.y <= pos[1] <= Movie_Change_2.y + 40:
                if len(ideal_movie) < 1:
                    user_notify = "No more ideal movies left"
                    notify_user()

                else:
                    shown_movie.pop(2)
                    new_movie = random.sample(ideal_movie, k=1)
                    shown_movie.insert(2, new_movie[0])
                    for movie in new_movie:
                        ideal_movie.remove(movie)

            pygame.display.flip()


    pygame.display.update()

def no_movies():
    global current_screen

    print("The current screen is the ", current_screen, " screen")

    screen.blit(background, (x_pos, y_pos))
    results_title = pygame.image.load("ResultsPic.png")
    screen.blit(results_title, (460, 65))

    wrap_text(screen, "Unfortunately we could not find any movies for you to watch based on your preferences",
              font, "black", 350, 150, 400)

    Menu_button = Button("Menu", 700, 55, 80, 35)
    highlight_button(Menu_button, "Menu")
    Restart_button = Button("Restart", 250, 55, 80, 35)
    highlight_button(Restart_button, "Restart")

    for events in pygame.event.get():
        if events.type == pygame.QUIT:
            pygame.quit()
        if events.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            if Menu_button.x <= pos[0] <= Menu_button.x + 80 and Menu_button.y <= pos[1] <= Menu_button.y + 35:
                #if the user clicks on the menu button
                current_screen = "menu"
                #they will be taken back to the menu screen
            if Restart_button.x <= pos[0] <= Restart_button.x + 80 and Restart_button.y <= pos[1] <= Restart_button.y + 35:
                #if the user clicks on the restart button
                current_screen = "question1"
                #they will go back to question one

    pygame.display.update()

def info_screen():
  global current_screen
  global screen

  screen.blit(background, (x_pos, y_pos))

  Results_button = Button("Results", 700, 55, 80, 35)
  highlight_button(Results_button, "Results")

  x = 275

  if info == "1":
      #if the user clicked on the first (top) info button
      draw_text(shown_movie[0]["Movie_Name"], font, "black", x, 110)
      #Draw (Output) The name of the first movie
      draw_text("Storyline: ", font, "black", x, 150)
      #Then draw (Output) The above
      draw_text("Where to watch: ", font, "black", x, 240)
      draw_text(shown_movie[0]["Movie_Stream_Plat"], font, "black", 410, 240)
      draw_text("Main actor: ", font, "black", x, 220)
      draw_text(shown_movie[0]["Movie_Actor"], font, "black", 375, 220)
      wrap_text(screen, shown_movie[0]["Movie_Info"], font, "black", x, 170, 500)
      #Then draw the actual storyline(movie_info) for the top movie will then be output
  if info == "2":
      draw_text(shown_movie[1]["Movie_Name"], font, "black", x, 110)
      draw_text("Storyline: ", font, "black", x, 150)
      draw_text("Where to watch: ", font, "black", x, 240)
      draw_text(shown_movie[1]["Movie_Stream_Plat"], font, "black", 410, 240)
      draw_text("Main actor: ", font, "black", x, 220)
      draw_text(shown_movie[1]["Movie_Actor"], font, "black", 375, 220)
      wrap_text(screen, shown_movie[1]["Movie_Info"], font, "black", x, 170, 500)
  if info == "3":
      draw_text(shown_movie[2]["Movie_Name"], font, "black", x, 110)
      draw_text("Storyline: ", font, "black", x, 150)
      draw_text("Where to watch: ", font, "black", x, 240)
      draw_text(shown_movie[2]["Movie_Stream_Plat"], font, "black", 410, 240)
      draw_text("Main actor: ", font, "black", x, 220)
      draw_text(shown_movie[2]["Movie_Actor"], font, "black", 375, 220)
      wrap_text(screen, shown_movie[2]["Movie_Info"], font, "black", x, 170, 500)

  for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
      if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
          pygame.quit()
      if events.type == pygame.MOUSEBUTTONDOWN:
          pos = pygame.mouse.get_pos()
          if Results_button.x <= pos[0] <= Results_button.x + 70 and Results_button.y <= pos[1] <= Results_button.y + 60:
              #If the user clicks on the results button
              current_screen = "results"
              # user will be taken back to the results screen

  pygame.display.update()
def wishlist_info_screen():
    global current_screen
    global screen

    screen.blit(background, (x_pos, y_pos))

    Wishlist_button = Button("Wishlist", 700, 55, 80, 35)
    highlight_button(Wishlist_button, "Wishlist")

    x = 275

    if wishlist_info == "1":
        draw_text(wishlist[0]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, wishlist[0]["Movie_Info"], font, "black", x, 170, 500)
        draw_text("Where to watch: ", font, "black", x, 240)
        draw_text(wishlist[0]["Movie_Stream_Plat"], font, "black", 410, 240)
        draw_text("Main actor: ", font, "black", x, 220)
        draw_text(wishlist[0]["Movie_Actor"], font, "black", 375, 220)
    if wishlist_info == "2":
        draw_text(wishlist[1]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, wishlist[1]["Movie_Info"], font, "black", x, 170, 500)
        draw_text("Where to watch: ", font, "black", x, 240)
        draw_text(wishlist[1]["Movie_Stream_Plat"], font, "black", 410, 240)
        draw_text("Main actor: ", font, "black", x, 220)
        draw_text(wishlist[1]["Movie_Actor"], font, "black", 375, 220)
    if wishlist_info == "3":
        draw_text(wishlist[2]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, wishlist[2]["Movie_Info"], font, "black", x, 170, 500)
        draw_text("Where to watch: ", font, "black", x, 240)
        draw_text(wishlist[2]["Movie_Stream_Plat"], font, "black", 410, 240)
        draw_text("Main actor: ", font, "black", x, 220)
        draw_text(wishlist[2]["Movie_Actor"], font, "black", 375, 220)
    if wishlist_info == "4":
        draw_text(wishlist[3]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, wishlist[3]["Movie_Info"], font, "black", x, 170, 500)
        draw_text("Where to watch: ", font, "black", x, 240)
        draw_text(wishlist[3]["Movie_Stream_Plat"], font, "black", 410, 240)
        draw_text("Main actor: ", font, "black", x, 220)
        draw_text(wishlist[3]["Movie_Actor"], font, "black", 375, 220)
    if wishlist_info == "5":
        draw_text(wishlist[4]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, wishlist[4]["Movie_Info"], font, "black", x, 170, 500)
        draw_text("Where to watch: ", font, "black", x, 240)
        draw_text(wishlist[4]["Movie_Stream_Plat"], font, "black", 410, 240)
        draw_text("Main actor: ", font, "black", x, 220)
        draw_text(wishlist[4]["Movie_Actor"], font, "black", 375, 220)


    for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
        if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
            pygame.quit()
        if events.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            if Wishlist_button.x <= pos[0] <= Wishlist_button.x + 70 and Wishlist_button.y <= pos[1] <= Wishlist_button.y + 60:
                current_screen = "wishlist"

    pygame.display.update()
def bin_info_screen():
    global current_screen
    global screen

    screen.blit(background, (x_pos, y_pos))

    Bin_button = Button("Bin", 700, 55, 80, 35)
    highlight_button(Bin_button, "Bin")

    x = 275

    if bin_info == "1":
        draw_text(bin_list[0]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, bin_list[0]["Movie_Info"], font, "black", x, 170, 500)
    if bin_info == "2":
        draw_text(bin_list[1]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, bin_list[1]["Movie_Info"], font, "black", x, 170, 500)
    if bin_info == "3":
        draw_text(bin_list[2]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, bin_list[2]["Movie_Info"], font, "black", x, 170, 500)
    if bin_info == "4":
        draw_text(bin_list[3]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, bin_list[3]["Movie_Info"], font, "black", x, 170, 500)
    if bin_info == "5":
        draw_text(bin_list[4]["Movie_Name"], font, "black", x, 110)
        draw_text("Storyline: ", font, "black", x, 150)
        wrap_text(screen, bin_list[4]["Movie_Info"], font, "black", x, 170, 500)

    for events in pygame.event.get():  # Used to handle events such as quiting the game or using the mouse
        if events.type == pygame.QUIT:  # If the user closes the window using the red exit tab
            pygame.quit()
        if events.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            if Bin_button.x <= pos[0] <= Bin_button.x + 70 and Bin_button.y <= pos[1] <= Bin_button.y + 60:
                current_screen = "bin"

    pygame.display.update()


def get_results():
 global current_screen
 global ideal_movie
 global shown_movie

 for movie in CurrentMovieData:
     if movie["Movie_Genre"].lower() == genre.lower() or genre == "":
         if int(movie["Movie_Age_Req"]) <= int(age):
            if minutes == "" or int(minutes) - 15 <= int(movie["Movie_Runtime"]) <= int(minutes) + 15:
              if rating == "" or float(rating) - 1 <= float(movie["Movie_Rating"]) <= float(rating) + 1 :
                  if movie["Movie_Language"].lower() == language.lower() or language == "":
                      if movie["Movie_Actor"].lower() == actor.lower() or actor == "":
                          if movie["Movie_Stream_Plat"].lower()  == streaming_platform.lower() or streaming_platform == "":
                              CurrentMovieData.remove(movie)
                              ideal_movie.append(movie)
 print("\nThe user is now getting results... ")
 if len(ideal_movie) < 3:
     current_screen = "no_movies"
 elif len(ideal_movie) >= 3:
     shown_movie = random.sample(ideal_movie, k=3)  # k=3 so it will give me exactly 3 movies
     for movie in shown_movie:
         ideal_movie.remove(movie)
     current_screen = "results"
def get_surprise_results():
    global current_screen
    global surprise_me

    surprise_me = random.sample(CurrentMovieData, k=1)
    print("\n This is your surprise me movie")
    for movie in surprise_me:
        CurrentMovieData.remove(movie)
        print(movie)
    current_screen = "surprise"


def notify_user():
    if user_notify == "Movie Disliked & Added to Bin":
        draw_text("Movie Disliked & Added to Bin", font, "red", 535, 120)
        pygame.display.update()
        pygame.time.delay(1000)

    if user_notify == "Movie Liked & Added to Wishlist":
        draw_text("Movie Liked & Added to Wishlist", font, "green", 530, 120)
        pygame.display.update()
        pygame.time.delay(1000)

    if user_notify == "Movie Already Liked":
        draw_text("Movie Liked already ", font, "orange", 520, 120)
        pygame.display.update()
        pygame.time.delay(1000)

    if user_notify == "Movie Already In Bin":
        draw_text("Movie Already in Bin", font, "purple", 562, 120)
        pygame.display.update()
        pygame.time.delay(1000)

    if user_notify == "Movie Already Disliked":
        draw_text("Movie Disliked already", font, "orange", 560, 120)
        pygame.display.update()
        pygame.time.delay(1000)

    if user_notify == "Movie Already In Wishlist":
        draw_text("Movie Already in Wishlist", font, "purple", 550, 120)
        pygame.display.update()
        pygame.time.delay(1000)

    if user_notify == "No more ideal movies left":
        draw_text("No more ideal movies left", font, "blue", 250, 120)
        pygame.display.update()
        pygame.time.delay(1000)

    if user_notify == "No Answer":
        draw_text("You did not answer question", font, "blue", 300, 133)
        pygame.display.update()
        pygame.time.delay(1000)

runs = True
while runs:
 for events in pygame.event.get():
 #event handler
     if events.type == pygame.QUIT:
     #if user press the quit button on window
         pygame.quit()
         #program ends
         exit()

 if current_screen == "menu":
     menu_screen()
 elif current_screen == "results":
     results_screen()
 elif current_screen == "wishlist":
     wishlist_screen()
 elif current_screen == "surprise":
     surprise_screen()
 elif current_screen == "bin":
     bin_screen()
 elif current_screen == "settings":
     settings_screen()
 elif current_screen == "question1":
     question1_screen()
 elif current_screen == "question2":
     question2_screen()
 elif current_screen == "question3":
     question3_screen()
 elif current_screen == "question4":
     question4_screen()
 elif current_screen == "question5":
     question5_screen()
 elif current_screen == "question6":
     question6_screen()
 elif current_screen == "question7":
     question7_screen()
 elif current_screen == "results":
     results_screen()
 elif current_screen == "info":
     info_screen()
 elif current_screen == "wishlist_info":
     wishlist_info_screen()
 elif current_screen == "bin_info":
     bin_info_screen()
 elif current_screen == "no_movies":
     no_movies()

























