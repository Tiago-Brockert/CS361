from mywardrobe_app import MyWardrobeApp

#this is the entry point for the app

#ATTRIBUTE = MODULARITY: By splitting the main app logic from the main.py "main program runner"
    #and later the additional microservices (like image_microservice.py), I exercise this attribute
    #(even if I'm not extensively using the other modules yet, they'll serve much larger purposes
    #in later sprints). The acceptance criterion for this attribute is proof of program modularity, which
    #you are seeing right now given the fact this is in a separate program!

if __name__ == "__main__":
    app = MyWardrobeApp()
    app.run()
