# Challenge01 – Montana County Lookup

A **console-based Python application** that allows users to search Montana counties using a **license plate prefix**.  
Users can choose to display the county name, county seat (city), or both through a simple menu-driven interface.

This project demonstrates:
- Object-Oriented Programming (OOP)
- File I/O with CSV files
- Input validation
- Menu-based program flow

---

## 📁 Project Structure

```
.
├── challenge01.py        # Main program logic and user interface
├── county.py             # County class definition
├── doc/
│   └── MontanaCounties.csv   # CSV file containing county data
└── README.md             # Project documentation
```

---

## 🧠 How the Program Works

1. The program loads Montana county data from a CSV file.
2. The user is presented with a menu of options:
   - Display county name
   - Display county seat (city)
   - Display both
   - Quit the program
3. The user enters a license plate prefix.
4. The program searches the data and displays the requested information.

---

## ▶️ How to Run

### Requirements
- Python 3.10 or higher

### Steps

1. Clone or download the project files.
2. Make sure `MontanaCounties.csv` is located inside the `doc/` folder.
3. Run the program from the terminal:

```bash
python challenge01.py
```

---

## 🧾 Sample Output

```
WELCOME TO THE CHALLENGE 01
1. Display County name
2. Display County Seat(city) name
3. Display both County and County Seat(city) names
4. Quit Program

Please enter your License plate's prefix:
``

---

## 🧱 Classes

### `County`
Represents a Montana county with:
- County name
- County seat (city)
- License plate prefix

### `Challenge01`
Handles:
- Loading data from the CSV file
- User interaction and menu system
- Searching counties by prefix

---

## 👤 Author

**Andrias Zelele**  
Computer Science Student

---

## 📌 Notes

- License plate prefixes range from **1–56**
- Input validation prevents invalid or non-numeric entries
- Designed for educational purposes

---

## 📜 License

This project is intended for academic and educational use.
