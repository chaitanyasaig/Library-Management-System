# 📚 Library Management System (CLI) – Python Project

## 📖 Project Overview

This project is a **Command Line Interface (CLI) based Library Management System** built using **Python**.
It was developed as a practice project to strengthen **core Python programming concepts** such as:

* File Handling
* Functions
* Classes and Object-Oriented Programming
* Conditional Statements
* Loops
* Basic Inventory Management Logic

The system simulates a **simple library environment** where a librarian can manage books, members, and book issuing operations.

---

# 🚀 Features Implemented

## 1️⃣ Add Book

Allows the librarian to add a new book to the system.

### Inputs

* Book ID
* Book Title
* Number of Copies

### Stored In

`books.txt`

### Example Record

```
101,Python Basics,3
```

---

## 2️⃣ View Books

Displays all books available in the library along with the number of copies.

### Example Output

```
101 | Python Basics | Copies: 3
102 | DevOps Guide | Copies: 2
```

---

## 3️⃣ Register Member

Allows registering new members to the library.

### Inputs

* Member ID
* Member Name
* Email (optional depending on implementation)

### Stored In

`members.txt`

### Example

```
1,Ravi,ravi@gmail.com
2,Anil,anil@gmail.com
```

---

## 4️⃣ View Members

Displays all registered members.

### Example Output

```
1 Ravi ravi@gmail.com
2 Anil anil@gmail.com
```

---

## 5️⃣ Issue Book

Allows issuing a book to a registered member.

### Logic Implemented

* Check if the book exists
* Check if copies are available
* Reduce book copies after issuing
* Record transaction in transaction file

### Stored In

`transactions.txt`

### Example Transaction

```
101,1,2026-03-12
```

Meaning:

```
Book ID 101 issued to Member ID 1 on 12 March 2026
```

---

## 6️⃣ Book Availability Check

The system prevents issuing a book if **no copies are available**.

Example:

If copies = 0

Output:

```
Book not available
```

---

## 7️⃣ Search Book (Basic Search)

Allows searching books by **title**.

### Example Input

```
Enter book title to search: Python Basics
```

### Example Output

```
101 Python Basics 3
```

Current implementation supports **basic full-title search**.

---

# 💾 Data Storage

The system uses **text files as a lightweight database**.

| File             | Purpose                    |
| ---------------- | -------------------------- |
| books.txt        | Stores book inventory      |
| members.txt      | Stores registered members  |
| transactions.txt | Stores issued book records |

---

### Example Data Files

#### books.txt

```
101,Python Basics,3
102,DevOps Guide,2
```

#### members.txt

```
1,Ravi,ravi@gmail.com
2,Anil,anil@gmail.com
```

#### transactions.txt

```
101,1,2026-03-12
```

---

# 📂 Project Folder Structure

```
library_system/

│
├── main.py
├── library.py
│
├── books.txt
├── members.txt
├── transactions.txt
│
└── README.md
```

### File Explanation

**main.py**

* Entry point of the program
* Contains menu-driven CLI interface
* Calls functions from `library.py`

**library.py**

Contains core business logic such as:

* Add Book
* View Books
* Register Member
* Issue Book
* Search Book

**books.txt**

Stores book records.

**members.txt**

Stores library member information.

**transactions.txt**

Stores issued book transaction records.

---

# 🧠 Python Concepts Practiced

This project helped practice important Python concepts:

* File handling (`open`, `read`, `write`)
* String manipulation
* Loops (`for`, `while`)
* Conditional logic (`if`, `else`)
* Functions
* Classes and objects
* Basic inventory management
* Simple search logic

---

# 🔮 Future Improvements

Possible improvements for future versions:

* Implement **Return Book feature**
* Add **substring search for books**
* Add **exception handling (try/except)**
* Implement **Search Member**
* Add **Due Date tracking**
* Implement **Overdue detection**
* Replace text files with **SQLite / PostgreSQL**
* Build **REST API using FastAPI**
* Add **Web UI dashboard**
* Containerize using **Docker**

---

# 🎯 Learning Purpose

This project is part of a **Python learning roadmap for DevOps engineers**, focusing on:

* building real-world projects
* strengthening Python fundamentals
* understanding backend logic and data management

---

# 👨‍💻 Author

**Chaitanya Sai Gudimetla**