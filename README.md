
# 📚 Bookify - Library Management System

A Library Management System built using Python,
Object-Oriented Programming (OOP), and Gradio.

## Features

- Add and manage books.
- Register Normal and Premium members.
- Borrow available books.
- Return borrowed books.
- Track book availability.
- View library statistics through a dashboard.
- Manage borrowing limits for different membership types.

## Technologies

- Python
- Object-Oriented Programming (OOP)
- Gradio
- Git & GitHub

## Project Structure

```text
Bookify/
├── models/
│   ├── book.py
│   ├── member.py
│   └── library.py
├── interface/
│   └── app.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Bookify.git
```

Navigate to the project:

```bash
cd Bookify
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

The application will run locally using Gradio.
