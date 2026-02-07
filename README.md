<div align="center">

# ⚓ Ship of Theseus - OOP Philosophy Project

<img src="https://media.giphy.com/media/3o7TKSjRrfIPjeiVyM/giphy.gif" width="300"/>

### A Python Implementation of the Famous Philosophical Paradox

[![Python](https://img.shields.io/badge/Python-3.7+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OOP](https://img.shields.io/badge/Paradigm-OOP-green?style=for-the-badge)](https://en.wikipedia.org/wiki/Object-oriented_programming)
[![Philosophy](https://img.shields.io/badge/Topic-Philosophy-purple?style=for-the-badge)](https://en.wikipedia.org/wiki/Ship_of_Theseus)

[About](#-about) • [Installation](#-installation) • [Usage](#-usage) • [Philosophy](#-the-paradox) • [Technical Details](#-technical-details)

---

</div>

## 📖 About

**Ship of Theseus** is an interactive Python program that explores the famous philosophical paradox through Object-Oriented Programming. The paradox asks: *If all parts of a ship are gradually replaced, is it still the same ship?*

This project demonstrates:
- 🏗️ **Object-Oriented Programming** concepts (classes, inheritance, encapsulation)
- 📜 **Historical tracking** of modifications
- 🔄 **Dynamic object modification** (reference vs replacement)
- 🎯 **Interactive menu system** for user engagement

<div align="center">
  <img src="https://media.giphy.com/media/l0HlNQ03J5JxX6lva/giphy.gif" width="400"/>
</div>

---

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher

### Setup

1. **Clone or download the repository**
```bash
git clone https://github.com/mahira-manico/boat_of_thesee.git
cd boat_of_thesee
```

2. **Run the program**
```bash
python boat_of_thesee.py
```

That's it! No external dependencies required. ✨

---

## 🎮 Usage

### Running the Program

```bash
python boat_of_thesee.py
```

### Interactive Menu

The program presents an interactive menu with 6 options:

```
--Ship Menu--
1. Display Ship State
2. Replace a Part
3. Change a Material
4. Display Speed
5. See History
6. Quit
```

### Menu Options Explained

| Option | Action | Example |
|--------|--------|---------|
| **1. Display Ship State** | Shows all current parts and materials | Lists Hull, Mast, Rudder, etc. |
| **2. Replace a Part** | Completely replaces a part with a new one | Replace "Hull" with "Hull" in "Steel" |
| **3. Change a Material** | Modifies the material of an existing part | Change "Mast" from "Wood" to "Metal" |
| **4. Display Speed** | Shows the maximum speed of the racing ship | Speed max: 45 |
| **5. See History** | Displays all modifications made to the ship | Timeline of all changes |
| **6. Quit** | Exits the program | - |

### Example Session

```python
Make a choice: 1
State of ship: Thesee Ship
-Hull in Wood
-Mast in Wood
-Rudder in Wood
-Planks in Wood
-Deck in Wood
-Keel in Wood
-Sails in Canvas
-Bow in Wood
-Stern in Wood

Make a choice: 3
Choose what part to replace: Mast
Choose a new material: Steel

Make a choice: 5
--History--
-Mast Wood changed by Steel
```

---

## 🤔 The Paradox

### Ship of Theseus - Philosophical Context

The **Ship of Theseus** is a thought experiment that raises the question of identity over time:

> *"The ship wherein Theseus and the youth of Athens returned from Crete had thirty oars, and was preserved by the Athenians... for they took away the old planks as they decayed, putting in new and stronger timber in their places."*
> 
> — **Plutarch**

### The Question

If every single part of the ship is gradually replaced, is it still the same ship?

### Related Questions This Program Explores

1. **Identity through change** - When does something stop being "itself"?
2. **Reference vs Replacement** - Does modifying vs replacing make a difference?
3. **History and continuity** - Does the history of changes matter?

### In Programming Terms

- **Modifying a reference** (`change_material`) = Same object, different properties
- **Replacing an object** (`replace_part`) = New object entirely
- **History tracking** = Memory of transformations

---

## 🏗️ Technical Details

### Project Structure

```
ship-of-theseus/
│
├── ship.py          # Main program with all classes
└── README.md        # This file
```

### Class Architecture

```
Part (Base Component)
├── name: str
├── material: str
└── Methods:
    ├── change_material()
    └── __str__()

Ship (Main Class)
├── name: str
├── history: list
├── __parts: dict (private)
└── Methods:
    ├── display_state()
    ├── replace_part()
    └── change_material()

RacingShip (Inherits from Ship)
├── max_speed: int
└── Methods:
    └── display_speed()
```

---

## 💻 Code Breakdown

### 1. Part Class

```python
class Part:
    def __init__(self, name, material):
        self.name = name
        self.material = material
```

**Purpose**: Represents an individual ship component  
**Key Feature**: Can modify its material through reference

---

### 2. Ship Class

```python
class Ship:
    def __init__(self, name):
        self.__parts = {
            "Hull": Part("Hull", "Wood"),
            "Mast": Part("Mast", "Wood"),
            # ... 9 parts total
        }
```

**Purpose**: Manages the entire ship and its parts  
**Key Features**:
- 🔒 **Private dictionary** (`__parts`) for encapsulation
- 📜 **History tracking** of all modifications
- 🔄 **Two modification methods**:
  - `replace_part()` - Creates new Part instance
  - `change_material()` - Modifies existing Part by reference

---

### 3. RacingShip Class (Inheritance)

```python
class RacingShip(Ship):
    def __init__(self, name, max_speed):
        super().__init__(name)
        self.max_speed = max_speed
```

**Purpose**: Specialized ship with additional attributes  
**Demonstrates**: Inheritance and extension of base class

---

## 🎓 Learning Objectives

This project teaches:

### Object-Oriented Programming
- ✅ **Classes and Objects** - Creating blueprints and instances
- ✅ **Encapsulation** - Private attributes with `__parts`
- ✅ **Inheritance** - `RacingShip` extends `Ship`
- ✅ **Composition** - `Ship` contains `Part` objects

### Python Concepts
- ✅ **Dictionaries** - Storing and managing parts
- ✅ **Lists** - Tracking history chronologically
- ✅ **String formatting** - `__str__()` method and f-strings
- ✅ **User input handling** - Interactive menu system

### Software Design
- ✅ **Separation of concerns** - Parts, Ship, and UI separated
- ✅ **State management** - Tracking object changes over time
- ✅ **Reference vs Value** - Understanding object modification

---

## 🔬 Philosophy Meets Code

### The Two Approaches

**Option 1: Replace the Part (New Object)**
```python
my_ship.replace_part("Mast", Part("Mast", "Steel"))
# Creates an entirely new Part instance
# Is this a "different" mast?
```

**Option 2: Change Material (Modify Reference)**
```python
my_ship.change_material("Mast", "Steel")
# Modifies the existing Part instance
# Is this the "same" mast with new material?
```

## 🎨 Features

### Current Features
- ✅ Interactive menu system
- ✅ 9 different ship parts
- ✅ Material modification (by reference)
- ✅ Part replacement (new instance)
- ✅ Complete history tracking
- ✅ Inheritance demonstration (RacingShip)
- ✅ Encapsulation (private `__parts` dictionary)

## 🤝 Contributing

This is an educational project, but contributions are welcome!

Ideas for contributions:
- 💡 Add more ship parts
- 📊 Implement statistics (% of original parts)
- 💾 Add save/load functionality
- 🎨 Create a GUI version
- 📖 Add more philosophical paradoxes

---

## 📄 License

This project is for educational purposes.

---

## 👤 Author

**Mahira Manico**
- GitHub: [@mahira-manico](https://github.com/mahira-manico)

---

## 🙏 Acknowledgments

- Inspired by the ancient Greek philosophical paradox
- Created as part of Object-Oriented Programming studies at **La Plateforme_**
- Special thanks to Plutarch for documenting the original paradox

---

<div align="center">

### ⚓ "The ship wherein Theseus sailed is still the same ship... or is it?" 

<img src="https://media.giphy.com/media/3o7abKhOpu0NwenH3O/giphy.gif" width="200"/>

**Made with 🧠 and Python by Mahira**

</div>