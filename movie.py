MENU_PROMPT="enter 'a' to add a movie , 'L' to see your movies, 'f' to find a movie by title, or 'q' to quit: "
selection =input(MENU_PROMPT)
MOVIES=[]

def Add_Movie():
                  movie_title=input("Enter title: ")
                  movie_Director=input("Enter Director: ")
                  movie_Release_year=input("Enter Release year : ")
                  MOVIES.append(  {"Title" :movie_title,
                  "Director":movie_Director,
                  "release Year":movie_Release_year
                  })   


def list_Movie():
      print("list of movies you have aleready wached are :")
      for movie in MOVIES:
         text= f"title :{movie["Title"]} ,directed by :{movie["Director"]} , year :{movie["release Year"]}"
         print(text)

         
def find_movie():
      movie_to_search=input("title u want to search for: ")
      for movie in MOVIES:
            if movie_to_search==movie["Title"]:
                 print(movie)


while selection !='q':
    if selection=='a':
        Add_Movie()
    elif selection=='l':
        list_Movie()  
    elif selection=='f':
        find_movie()
    else:
      print("Unknown command. please try again. ")
      
      
    selection=input(MENU_PROMPT)















