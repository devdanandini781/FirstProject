
# RUDHRA AI - Knowledge Agent

## 1. Project Overview

The RUDHRA AI Knowledge Agent is a Python-based
module developed as part of RUDHRA AI, a multi-agent
AI desktop and web automation assistant.

The main purpose of this module is to read,
process, organize, store and retrieve useful
information from text documents.

This project is an initial prototype of the
Knowledge Agent.

It uses Python file handling, JSON storage,
text processing and keyword-based information
retrieval.

---

## 2. Project Objectives

The main objectives of this project are:

- Read information from text documents.
- Extract and organize document content.
- Divide content into separate paragraphs.
- Store extracted information in JSON format.
- Load previously stored knowledge.
- Retrieve relevant information using keywords.
- Return search results to the user.

---

## 3. Features

### Document Reading
Reads text content from a `.txt` file using
Python file handling.

### Text Processing
Extracts paragraphs and removes unnecessary
whitespace.

### Knowledge Storage
Stores extracted information in a structured
JSON file.

### Knowledge Loading
Loads previously stored information from
the JSON file.

### Information Retrieval
Searches stored knowledge using keyword matching.

### Result Ranking
Sorts retrieved paragraphs according to
the number of matching keywords.

### Error Handling
Handles missing input text files using
FileNotFoundError.

---

## 4. Technologies Used

- Python
- JSON
- Regular Expressions
- File Handling
- Python Data Structures

### Python Modules

| Module | Purpose |
|--------|---------|
| json | Store and retrieve structured data |
| os | Check whether the JSON file exists |
| re | Extract words from search queries |

All modules used in this prototype are
available in Python's standard library.

No external packages are required.

---

## 5. Project Structure

RUDHRA_Knowledge_Agent/

    |
    |-- knowledge_agent.py
    |
    |-- knowledge.txt
    |
    |-- knowledge.json
    |
    |-- README.md

### File Description

**knowledge_agent.py**

Contains the main Python program and all
Knowledge Agent functions.

**knowledge.txt**

Contains the sample information that the
Knowledge Agent reads and processes.

**knowledge.json**

Stores extracted knowledge in structured
JSON format. This file is generated
automatically when the program runs.

**README.md**

Contains project documentation and
instructions.

---

## 6. How the Knowledge Agent Works

The Knowledge Agent follows these steps:

1. Reads the knowledge.txt file.
2. Extracts its complete content.
3. Divides the content into paragraphs.
4. Removes unnecessary whitespace.
5. Stores the paragraphs in knowledge.json.
6. Loads stored information from JSON.
7. Accepts a search query from the user.
8. Matches query keywords with stored paragraphs.
9. Calculates a matching score.
10. Sorts results according to their scores.
11. Displays relevant information to the user.

---

## 7. Installation and Setup

### Step 1: Install Python

Install Python 3 on your computer.

Download:
https://www.python.org/downloads/

### Step 2: Clone the Repository

```bash
git clone https://github.com/devdanandini781/FirstProject.git
```

### Step 3: Open the Project Folder

```bash
cd FirstProject
```

### Step 4: Run the Python Program

```bash
python knowledge_agent.py
```

---

## 8. Sample Input

The knowledge.txt file contains information
about Python, Artificial Intelligence,
Machine Learning and RUDHRA AI.

Example:

Python is a high-level programming language.

Python is used for artificial intelligence,
machine learning, web development and automation.

Machine Learning is a subset of
Artificial Intelligence.

RUDHRA AI is a multi-agent AI assistant.

---

## 9. Sample Execution

### Example 1

Input:

What is Python?

Output:

Retrieved Information:

Python is a high-level programming language.

### Example 2

Input:

What is Machine Learning?

Output:

Retrieved Information:

Machine Learning is a subset of
Artificial Intelligence.

### Example 3

Input:

What is RUDHRA AI?

Output:

Retrieved Information:

RUDHRA AI is a multi-agent AI assistant.
It uses different agents to perform different tasks.

Note: The actual results depend on keyword
matching between the query and stored paragraphs.

---

## 10. Main Functions

The project contains the following functions:

### 1. read_document(file_path)

Reads content from the specified text file.

### 2. extract_information(content)

Divides document content into paragraphs
and extracts meaningful text blocks.

### 3. store_knowledge(information)

Stores extracted paragraphs in JSON format.

### 4. load_knowledge()

Loads previously stored information
from the JSON file.

### 5. retrieve_information(query)

Searches stored paragraphs by matching
keywords with the user's query.

### 6. main()

Controls the complete execution of
the Knowledge Agent.

---

## 11. Current Limitations

- Currently supports only `.txt` documents.
- Uses basic keyword-based searching.
- Does not understand the actual meaning
  or context of queries.
- Does not support PDF or Word documents.
- Does not use AI or machine learning models.
- Does not currently communicate with
  RUDHRA Core.

---

## 12. Future Enhancements

The following features can be implemented
in future development phases:

- PDF document text extraction.
- Word document text extraction.
- Advanced text processing.
- SQLite database integration.
- Semantic search implementation.
- Improved information retrieval.
- API development for agent communication.
- Integration with RUDHRA Core.

---

## 13. Development Status

Project: RUDHRA AI

Module: Knowledge Agent

Developer Role: Knowledge Agent Developer

Development Stage: Initial Python Prototype

Status: Basic document reading, knowledge
storage and keyword-based retrieval implemented.

---

## 14. Conclusion

The RUDHRA AI Knowledge Agent is an initial
prototype designed to read, organize, store
and retrieve information from text documents.

This project demonstrates the practical use
of Python file handling, JSON, regular
expressions and basic information retrieval.

It provides a foundation for developing
an advanced Knowledge Agent that can
eventually communicate with RUDHRA Core.

---
a
## 15. Repository

GitHub Repository:

https://github.com/devdanandini781/FirstProject
