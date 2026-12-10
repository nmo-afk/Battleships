# Battleships

![Python](https://img.shields.io/badge/Python-3-blue)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)
![Status](https://img.shields.io/badge/Status-Completed-green)

## About the Project

I originally developed this program as my final project for CSCI 1250 at Louisiana State University Alexandria in December 2026.

When looking at the assignment brief, I knew I wanted to set myself a goal to go beyond the minimum requirements right from the get-go. One of the first things I thought about was creating as faithful a recreation of Battleships as possible, from how the columns are labelled to how hits, misses and sunken ships are displayed.

I wanted to make sure the game was as customizable as possible, so instead of hard-coding things like the dimensions of the grid or the number of ships, I wanted to give the user as much control over the program as possible. I also wanted to give the user the option of playing individually against a computer-generated grid or against another user.

What ended up being particularly interesting to me was how much of the mathematics behind the program I had to figure out given some of the constraints of the assignment.

## Features

- Customizable grid dimensions
- Single-player and local multiplayer game modes
- Easy, medium and hard difficulty settings
- Randomized and manual ship placement
- Dynamic alphabetical column labels (A-Z, AA, AB, etc.)
- Hit, miss and sunken ship indicators
- Input and coordinate validation
- Repeated guess detection
- Individual player statistics
- Replayability
- Windows batch file launcher

## Gameplay

### Single Player

You begin by choosing the dimensions of the grid, with a minimum of 4 rows and 4 columns. You then choose a difficulty, which determines the range of possible ships that can be placed throughout the grid.

The number of ships is randomized within that range, and the number of attempts you have to sink all the ships is determined by the dimensions of the grid, the number of ships and the difficulty you selected.

![Single Player](screenshots/01-single-player-setup.png)

### Multiplayer

In multiplayer mode, both players are able to set up their own individual grids. Each player takes turns placing their ships, with the program determining which directions are available given the position of the ship and any other ships already on the grid.

![Manual Ship Placement](screenshots/04-manual-ship-placement.png)

One issue with having two users playing on the same computer is obviously that you don't want either user to see the other user's grid. I ended up creating a keyboard handover function that prints blank lines to hide the previous player's board from immediate view.

Although you can still scroll up and see the previous messages, it gives the impression of a privacy screen.

Once both players have set up their grids, the program randomly selects who goes first, and both players take turns until one of them has sunk all of the other player's ships.

![Multiplayer](screenshots/06-multiplayer-gameplay.png)

### Gameplay Statistics

Throughout the game, I wanted the user to have access to statistics on how they were performing rather than just knowing whether or not they had hit a ship.

The program keeps track of:

- Attempts used
- Attempts remaining (single-player)
- Successful hits
- Misses
- Shooting accuracy
- Ships sunk

At the conclusion of the game, the program reveals the final boards and displays the final statistics for each player.

![Multiplayer Results](screenshots/07-multiplayer-results.png)

## Challenges Encountered and How I Addressed Them

### Storing the Grid Without Lists or Arrays

Probably the biggest mathematical hurdle of this project was finding a way to store a customizable number of cells without the use of lists or arrays.

I needed to find a way to assign every cell a unique numerical index regardless of the dimensions of the grid and then use those indices to record and retrieve individual cell states.

To assign each cell a numerical position, I used:

```python
position = (row - 1) * columns + column
```

I ended up using binary representation, building on what we had learned about binary numbers earlier in the course.

Instead of storing the individual cells separately, I was able to represent the entire board as an integer, using powers of two to represent each individual cell.

So, for example, if the value of the board is 5, its binary representation would be 101. This means that the cells at positions 0 and 2 are occupied, whereas the cell at position 1 is empty.

To retrieve the value of any individual cell, I used integer division and modulo:

```python
value = (grid // (2 ** position)) % 2
```

I then applied this same method to store previous guesses.

Another challenge this introduced was how to identify individual ships rather than just knowing which cells were occupied. I ended up using two additional integers to record the starting positions of horizontal and vertical ships. This allowed me to determine which other cell belonged to the same ship and whether or not the entire ship had been sunk.

This is probably the aspect of the program I am most proud of, especially given how much I was able to do with a relatively simple application of binary representation.

### Dynamic Grid Display and Column Labelling

Given that I wanted the user to be able to determine the dimensions of the grid, I also needed to find a way around the 26-column limit if only one letter was used to represent each column.

I ended up implementing a system similar to the column labels used in spreadsheets, where Z is followed by AA, AB, AC and so on.

This was achieved using integer division, remainders and character conversion. I then implemented the reverse of this process so that coordinates entered by the user could be converted back into numerical indices.

![Advanced Grid Customization](screenshots/08-custom-grid.png)

### Difficulty and Game Balancing

Given that the dimensions of the grid are determined by the user, I needed to find a way to make the difficulty and number of attempts relative to the size of the grid instead of relying on fixed values.

I determined my own thresholds for the percentage of the grid that could be occupied by ships.

| Difficulty | Target maximum grid occupancy |
|------------|------------------------------|
| Hard       | 15%                          |
| Medium     | 30%                          |
| Easy       | 50%                          |

These percentages are used to calculate the range of possible ships, accounting for the fact that each ship occupies two cells and that at least one ship must be placed.

I also wanted to maintain the original five-attempt scenario required by the assignment while allowing the number of attempts to scale alongside the dimensions of the grid.

### Input Validation and Error Handling

Given the amount of customization I wanted to make available to the user, there were also a lot of opportunities for things to go wrong if the user entered an unexpected input.

I tried to think of as many scenarios as I could that could potentially stop the program and instead of having them crash the program, I wanted to find a way to direct the user back to the input.

I created reusable validation functions using loops, Boolean logic and exception handling to accomplish this.

These functions are used throughout the program to validate things like grid dimensions, coordinates, ship placement, repeated guesses and player names.

![Input Validation](screenshots/02-input-validation.png)

### Modularization

One of the challenges of having two game modes was finding a way to reuse as much of the program as possible instead of having to write two almost entirely separate programs.

I wanted to implement as much modularization as possible, not only to make things easier for myself when developing the program but also to make it easier to revisit and add to the program in the future.

Breaking the program down into smaller functions made it much easier to isolate issues when something wasn't working as intended.

It also meant that a lot of the functions I had already written could be reused when I started implementing multiplayer.

## How to Run the Program

### Requirements

- Python 3
- No additional Python packages required

### Windows

Download or clone the repository and run the following batch file:

```text
Play_Battleships.bat
```

I included a batch file to make it easier to launch the program outside of IDLE and to provide a better display when handing over between players.

### Command Line

The program can also be run directly using:

```bash
python Final_Project_Battleships.py
```

Or, depending on your system:

```bash
python3 Final_Project_Battleships.py
```

## Project Structure

```text
Battleships/
├── Final_Project_Battleships.py
├── Play_Battleships.bat
├── README.md
├── .gitignore
├── docs/
└── screenshots/
```

## Project Report

As part of my final project, I also put together a report going into more detail about my objectives, the functionality of the program, the challenges I encountered and how I went about addressing them.

The report also contains additional gameplay screenshots and references to some of the resources I used when developing the program.

[View the original project report](docs/Project%20Report.pdf)

## Lessons Learned

There were quite a few lessons I learned throughout this project, starting with how much I value modularization and how manageable a relatively large program can become by breaking it down into smaller tasks.

I also learned a lot about the value of properly naming functions and keeping track of the variables I was using, especially as the program became larger.

What I particularly enjoyed was being able to take some of the mathematical concepts I was already familiar with and finding practical applications for them within a program.

## Future Enhancements

There is honestly so much I can think of that I may want to revisit as practice to add to this program.

My main one would be an active computer opponent that replaces the second user and makes guesses of its own. Especially an intelligent one that would not just be random in its choices.

Given my interest in mathematics, statistics and data analytics, I think it would be particularly interesting to explore how probability could be used to determine which cells are most likely to contain ships given the information already available to the player.

Other things I would like to explore include:

- A graphical user interface instead of relying on text-based grids
- Actual multiplayer privacy and potentially online play
- Ships of different sizes and configurations
- More advanced gameplay statistics
- Automated testing

## Skills Developed

- Python
- Binary arithmetic and data representation
- Mathematical problem-solving
- Algorithm design
- Modular programming
- Statistical calculations
- Input validation and exception handling
- Testing and debugging
- Technical documentation

## Author

**Nicolas Mateo Ovalle**

Louisiana State University Alexandria

CSCI 1250 - Fall 2026
