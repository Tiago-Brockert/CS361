from image_microservice import display_image_placeholder

class ClothingItem:
    def __init__(self, name: str, description: str | None = None, has_image: bool = False):
        self.name = name
        self.description = description
        self.has_image = has_image

#ATTRIBUTE = RESPONSIVENESS: I can't show this to you all at once, so look out for my loading times over the
    #course of this video! My acceptance criteria is that the load time after every user action should take
    #no longer than 3 seconds.

class MyWardrobeApp:
    """
    Everything in milestone 1
    Implements:
    - Entrance screen with add/view choice
    - Add clothing dialogue
    - Wardrobe screen with view/edit/add/delete/exit
    """
    def __init__(self):
        self.items: list[ClothingItem] = []
        self.running = True

    #MAIN LOOP (IH4)
    def run(self) -> None:
        #keep returning to entrance so familiar features stay available (IH4)
        while self.running:
            self.show_entrance()


    # ENTRANCE SCREEN  (IH1, IH6)
    def show_entrance(self) -> None:
        #IH 1: explain benefits upfront
        print(
            "\nThis is MyWardrobe. Keep track of clothing you own by adding it to wardrobe. "
            "Then, view the contents of your wardrobe at any time!"
        )
        print("This is the Add Clothing page! Follow the instructions to add a new clothes item.")

        #IH6: explicit path through the task
        choice = input('Do you want to add a piece of clothing or view your wardrobe? (type "clothing" or "wardrobe"): ').strip().lower()

        if choice == "clothing":
            self.add_clothing()
        elif choice == "wardrobe":
            self.show_wardrobe()
        else:
            #no new feature, just error correcting
            print('Please type exactly "clothing" or "wardrobe".')


    #ADD CLOTHING (from entrance or from wardrobe)
    #USER STORY 1: "As a user, I want to upload a photo of my clothing item so that it appears in my wardrobe."

    def add_clothing(self, came_from_wardrobe: bool = False) -> None:
        #USER STORY 2: "As a user, I want to be able to name items so that I can identify them easily."
        name = input("What is the name of this item?: ").strip()

        add_desc = input("Would you like to add a description of this item? (Y/N): ").strip().lower()
        description = None
        if add_desc == "y":
            description = input("Insert item description: ")

        add_pic = input("Would you like to add a picture of this item? (Y/N): ").strip().lower()
        has_image = False
        if add_pic == "y":
            has_image = True
            display_image_placeholder(name) #reference microservice

        #store the item!
        self.items.append(ClothingItem(name=name, description=description, has_image=has_image))

        print("Item successfully added!")
        view_now = input("Would you like to view it in wardrobe? (Y/N): ").strip().lower()
        if view_now == "y":
            self.show_wardrobe()
        elif came_from_wardrobe:
            #IH4: keep familiar features available
            self.show_wardrobe()


    #MAIN WARDROBE SCREEN
    #USER STORY 3: "As a user, I want to see all my clothing items in a list so I can browse my wardrobe."
    def show_wardrobe(self) -> None:
        while True:
            #main wardrobe text
            print(
                f"\nYour wardrobe has [{len(self.items)}] items. Here are all of them. "
                "Make edits to any item currently in your wardrobe, or add new items here:"
            )  #IH6: Provide an Explicit Path through the Task

            #show list
            for idx, item in enumerate(self.items, start=1):
                print(f"{idx}. {item.name}")

            command = input(
            #ATTRIBUTE = USABILITY: Because this is the section of the current program that allows you to branch off and
                #do the most, I thought that this would be the best area to introduce many of the usability heuristics
                #in order to simplify the app procedure as much as possible. Here, I provide different searching
                #approaches, and make sure to provide an explicit path for the user to be able to use the program.
                #The acceptance criterion for this is met by fuffilling the quality attributes, which I have listed
                #throughout my code in this section (and many others).
                'Would you like to view, edit, or add/delete an item? (view by typing "view (name or item#)", '
                'edit by typing "edit (name or item#)", add a new one by typing "add", '
                'delete by typing "delete (name or item#)", or leave by typing "exit"): '
            ).strip() #IH5 (Make Undo/Redo and Backtracking Available), IH6 (Provide an Explicit Path through the Task),
            # IH7 (Provide Ways to Try Out Different Approaches). I explain all of this in Assignment 3

            if command == "exit":
                #go back to entrance, IH4
                break

            if command == "add":
                self.add_clothing(came_from_wardrobe=True)
                continue

            parts = command.split(maxsplit=1)
            if len(parts) != 2:
                print("Please follow the format (ex: view 1)")
                continue

            action, target = parts[0].lower(), parts[1].strip()
            item_index = self._find_item_index(target)
            if item_index is None:
                # IH7: user can try name or number
                print("Item not found. You can refer to it by number or by the name shown above.")
                continue

            if action == "view":
                self._view_item(item_index)
            elif action == "edit":
                self._edit_item(item_index)
            elif action == "delete":
                self._delete_item(item_index)
            else:
                print("Unknown action - try view/edit/add/delete/exit.")

    #helper func: find item by number or name (IH7)
    def _find_item_index(self, selector: str) -> int | None:
        #by item #
        if selector.isdigit():
            idx = int(selector) - 1
            if 0 <= idx < len(self.items):
                return idx
            return None

        #by name
        for i, item in enumerate(self.items):
            if item.name.lower() == selector.lower():
                return i

        return None


    # VIEW ITEM + description (IH3)
    def _view_item(self, index: int) -> None:
        item = self.items[index]
        print(f"Item: {item.name}")
        if item.has_image:
            display_image_placeholder(item.name)
        else:
            print("Photo: <display photo>")
        want_desc = input("Would you like to view this item’s description? (Y/N): ").strip().lower() #IH3
        if want_desc == "y":
            if item.description:
                print(f'"{item.description}"')
            else:
                print("No description saved for this item.")


    #EDIT ITEM (IH5)
    def _edit_item(self, index: int) -> None:
        item = self.items[index]
        #USER STORY 4: As a user, I want to rename a clothing item so that I can correct mistakes
        new_name = input("What is the new name of this item?: ").strip()
        item.name = new_name

        new_image = input("Would you like to add a new image for this item? (Y/N): ").strip().lower()
        if new_image == "y":
            item.has_image = True
            display_image_placeholder(item.name)

        new_desc = input("Would you like to add a description for this item? (Y/N): ").strip().lower()
        if new_desc == "y":
            updated_description = input("Insert item description: ").strip()
            item.description = new_desc

        print("Item successfully edited!")
        input("Would you like to view it in wardrobe? (Y/N): ")


    #DELETE ITEM  (IH2 + IH8)
    def _delete_item(self, index: int) -> None:
        confirm = input("Are you sure? Deleting will result in loss of data (Y/N): ").strip().lower() #IH2 + IH8
        if confirm == "y":
            deleted_order = index + 1
            self.items.pop(index)
            print(f"Item {deleted_order} successfully deleted!")
        else:
            print("Delete cancelled.")