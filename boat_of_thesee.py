class Part:
    def __init__(self,name,material):
        self.name=name
        self.material=material
    
    def change_material(self,new_material):
        self.material=new_material
    
    def __str__(self):
        return f"{self.name} in {self.material}"
    

class Ship:
    def __init__(self,name):
        self.name=name
        self.history=[]
        self.__parts={
            "Hull":Part("Hull","Wood"),
            "Mast":Part("Mast","Wood"),
            "Rudder":Part("Rudder","Wood"),
            "Planks":Part("Planks","Wood"),
            "Deck":Part("Deck","Wood"),
            "Keel":Part("Keel","Wood"),
            "Sails":Part("Sails","Canvas"),
            "Bow":Part("Bow","Wood"),
            "Stern":Part("Stern","Wood")
            }
        
    def display_state(self):
        print(f"State of ship: {self.name}")
        for parts in self.__parts.values():
            print(f"-{parts}")
    
    def replace_part(self,part_name,new_part):
        self.__parts[part_name]=new_part
        self.history.append(f"{part_name} replaced by {new_part}")

    
    def change_material(self,part_name,new_material):
        if part_name in self.__parts:
            old_material=self.__parts[part_name].material
            self.__parts[part_name].change_material(new_material)
            self.history.append(f"{part_name} {old_material} changed by {new_material}")

class RacingShip(Ship):
    def __init__(self,name,max_speed):
        super().__init__(name)
        self.max_speed=max_speed
    
    def display_speed(self):
        print(f"Speed max: {self.max_speed}")

        
def menu():
    my_ship=RacingShip("Thesee Ship",45)

    while True:
        print("--Ship Menu--")
        print("1. Display Ship State")
        print("2. Replace a Part")
        print("3. Change a Material")
        print("4. Display Speed")
        print("5. See History")
        print("6. Quit")

        choice=int(input("Make a choice: "))

        if choice==1:
            my_ship.display_state()

        elif choice==2:
            part_name=input("Tap a part to change: ")
            new_part=input("Choose with what to replace this part: ")
            my_ship.replace_part(part_name,Part(part_name,new_part))

        elif choice==3:
           part_name=input("Choose what part to replace: ")
           new_material=input("Choose a new material: ")
           my_ship.change_material(part_name,new_material)
        
        elif choice==4:
            my_ship.display_speed()
        
        elif choice==5:
            print("--History--")
            for history in my_ship.history:
                print(f"-{history}")
        else:
            print("Goodbye!")
            break

menu()

        
            

