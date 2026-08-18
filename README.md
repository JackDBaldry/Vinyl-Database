# Vinyl Records Database

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue)](LICENSE)

Edexcel iGCSE coursework vinyl database in Python.

The program stores information about vinyl albums in a text file and allows the user to add new albums and search for existing ones through a menu-driven interface. Album data is stored in a text file so it is available the next time the program is run.

This project demonstrates key programming concepts such as loops, conditionals, functions, user input/output and file handling.

## 🚀 Quick Start

**On GitHub:**

Click [code/VinylDatabase.ipynb](code/VinylDatabase.ipynb) to view directly.

**In Google Colab:**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JackDBaldry/Vinyl-Database/blob/main/code/VinylDatabase.ipynb)

**Locally:**

Download the file and open with Jupyter Notebook.

**Tests:**

To run all automated tests:

    python -m unittest code/VinylDatabase_TestingSuite.py

## Features

### Highlights

- [Menu](#menu) – Allows the user to select a function and interact with the database.
- [Input Validation](#input-validation) – Prevents the database from breaking when the user enters invalid input.
- [File Handling](#file-handling) – Allows the user to add and save albums to the database.
- [Search Functionality](#search-functionality) – Allows the user to search for previously saved albums.

### Menu

A menu allows the user to select a function and interact with the database.

<img width="1950" height="661" alt="VinyldatabaseMenu" src="https://github.com/user-attachments/assets/4c9a20c2-1d0e-44ab-a209-d314252912be" />

### Input Validation

Looping validation makes sure the database can't break if the user mis-inputs for example a letter instead of a number.

<img width="911" height="648" alt="VinyldatabaseLoopingValidation" src="https://github.com/user-attachments/assets/483435cb-8ef5-444d-932b-6af9c966afad" />

### File Handling

File handling allows the user to add and save albums to the database.

<img width="2014" height="569" alt="VinyldatabaseFileHandling" src="https://github.com/user-attachments/assets/27426fc2-583a-4a77-91f4-2b3c742829aa" />

### Search Functionality

Search functionality allows the user to search for previously saved albums.

<img width="891" height="731" alt="VinlydatabaseSearchFunction" src="https://github.com/user-attachments/assets/b98936e2-99d1-4a00-a12d-46d18e6d9265" />

Written as a Jupyter/Colab notebook.

## Code

[code/VinylDatabase.ipynb](code/VinylDatabase.ipynb) – Interactive notebook

[code/VinylDatabase.py](code/VinylDatabase.py) – Plain Python script

[code/VinylDatabase_TestingSuite.py](code/VinylDatabase_TestingSuite.py) – Plain Python script of automated tests

## Documentation

[docs/VinylDatabasePseudocode.txt](docs/VinylDatabasePseudocode.txt) - Edexcel iGCSE Computer Science standard Pseudocode for the database

**Flowchart**

[docs/VinylDatabaseFlowchart.png](docs/VinylDatabaseFlowchart.png) – Logic flowchart

**Screenshots**

[Screenshots (raw images)](images)

## Challenges

File handling. I learnt about certain areas of CRUD (Create, Read, Update and Delete) as I was creating the program which meant I had to keep learning and adapting the program as I made it.

Search functionality. I learnt about different search techniques and then selected the most appropriate one, which was a linear search (this checks each line one at a time). Since again I was still learning about the different techniques at the time so figuring out which was the best one for this particular program, it was a challenge.

First drafts were done under exam conditions, and it was my first large solo coding project, which gave me the opportunity to see an entire project through from start to finish, which was an interesting challenge. This was also difficult as I had to greatly improve my time management skills. However in the future, I would prioritise time allocation and apply the new skills that I have learned.

## License

This project is licensed under the Apache License 2.0 – see the [LICENSE](LICENSE) file for details.
