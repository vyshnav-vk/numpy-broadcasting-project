# NumPy Broadcasting Project

This project demonstrates NumPy broadcasting operations using Python. It includes examples of scalar broadcasting, row-wise broadcasting, column-wise broadcasting, and multi-dimensional broadcasting.

---

## 📌 Project Structure

```
numpy_projects/
│
├── src/
│   └── numpy_broadcasting.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Features

* Scalar broadcasting
* Row-wise broadcasting
* Column-wise broadcasting
* Different dimension broadcasting
* Clean modular Python structure
* Virtual environment setup
* requirements.txt for dependencies

---

## ⚙️ Setup Instructions

### 1. Clone repository

```
git clone https://github.com/yourusername/numpy-broadcasting-project.git
cd numpy-broadcasting-project
```

---

### 2. Create Virtual Environment

```
python -m venv venv
```

Activate (Windows):

```
venv\Scripts\activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Run the Program

```
python src/numpy_broadcasting.py
```

---

## 📊 Broadcasting Examples Included

### 1. Scalar Broadcasting

Adds scalar value to array

Example:

```
[1 2 3] + 5 → [6 7 8]
```

---

### 2. Row Broadcasting

```
(2x3) + (1x3)
```

Example:

```
[[1 2 3]
 [4 5 6]]

+
[10 20 30]
```

---

### 3. Column Broadcasting

```
(2x3) + (2x1)
```

---

### 4. Different Dimension Broadcasting

```
(3,) + (3,1)
```

---

## 🧠 NumPy Broadcasting Rules

NumPy compares shapes from right to left.

Two dimensions are compatible when:

* They are equal
* One of them is 1

Example:

```
(2,3)
(3,)
-----
(2,3)
```

---

## 📦 Requirements

```
numpy
```

Install using:

```
pip install numpy
```

---

## 🛠️ Technologies Used

* Python
* NumPy
* VS Code
* Git
* Virtual Environment

---

## 📌 Output Example

```
Broadcast scalar to array:
[6 7 8]

Row broadcasting:
[[11 22 33]
 [14 25 36]]

Column broadcasting:
[[11 12 13]
 [24 25 26]]

Different dimension broadcasting:
[[11 12 13]
 [21 22 23]
 [31 32 33]]
```

---

## 👨‍💻 Author

Your Name

---

## 📄 License

This project is for educational purposes.
