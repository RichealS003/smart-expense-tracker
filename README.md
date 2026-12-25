# 💰 Smart Expense Tracker

A beginner-friendly, command-line expense tracking application built with Python. This project is designed to help users record and manage their daily expenses while exploring practical Python programming concepts, data validation, and API integration.

More than just an expense tracker, this project is part of my journey toward becoming a better Python developer through hands-on learning and problem-solving.

## ✨ Project Overview

The Smart Expense Tracker allows users to record expenses with relevant details, including the expense name, amount, currency, category, and purchase date.

The application uses a menu-driven interface, allowing users to navigate between different expense management options.

One of the main goals of this project is to explore how Python can interact with external services, particularly through APIs, to retrieve real-time exchange-rate information and support currency conversion.

## 🚀 Current Features

- **Add Expenses:** Record an expense with its name, amount, currency, category, and purchase date.
- **View Expenses:** Display recorded expenses in an organized expense sheet.
- **Input Validation:** Validate user entries to prevent empty, invalid, or improperly formatted information.
- **Currency Validation:** Check entered currency codes against a predefined list of supported currency codes.
- **Date Handling:** Accept purchase dates in `YYYY-MM-DD` or `DD-MM-YYYY` format, with the option to use the current date.
- **Multiple Currency Support:** Store each expense alongside its individual currency rather than combining different currencies incorrectly.
- **API Integration:** Connect to the Frankfurter API to retrieve exchange-rate information.

## 🌐 My Introduction to APIs

One of the most valuable learning experiences from this project has been my introduction to working with APIs.

Before this project, I had little practical experience with how Python applications communicate with external services. While developing the currency conversion functionality, I began exploring how APIs make it possible for applications to retrieve information from other systems.

I used the [**Frankfurter API**](https://frankfurter.dev/), an exchange-rate API, to experiment with retrieving currency exchange rates.

Through this process, I learned about:

- **APIs:** How applications communicate with external services and exchange information.
- **HTTP GET Requests:** How to request information from an API using Python's `requests` library.
- **Endpoints:** How to work with specific API URLs to request particular information.
- **HTTP Status Codes:** How to check whether a request was successful, including understanding status code `200`.
- **JSON Responses:** How APIs return structured data and how Python can parse that data using `response.json()`.
- **Accessing API Data:** How to retrieve specific values from a JSON response using dictionary keys.
- **Dynamic API Requests:** How to construct API URLs using variables and f-strings instead of hardcoding every request.

For example, I experimented with an API request like:

```python
response = requests.get(
    "https://api.frankfurter.dev/v2/rate/usd/eur"
)

data = response.json()
rate = data["rate"]
```

This helped me understand how an external service can provide data that my Python application can use to perform calculations.

It was a particularly important step in moving from writing Python code that works independently to building applications that interact with external services.

## 🛠️ Technologies and Tools

- **Python 3** – Core programming language.
- **Requests** – Python library used to make HTTP requests and interact with the API.
- **Frankfurter API** – Exchange-rate data provider.
- **Visual Studio Code** – Development environment.
- **Git and GitHub** – Version control and project hosting.

## 🧠 Python Concepts Practiced

While developing this project, I have been putting several Python concepts into practice:

- Variables and data types.
- Conditional statements.
- `while` and `for` loops.
- Functions and function calls.
- Lists and dictionaries.
- Sets and unique-value identification.
- String methods and input validation.
- Exception handling with `try` and `except`.
- Date formatting and parsing using `datetime`.
- Working with external Python libraries.
- Making API requests and processing JSON responses.

I have also been learning how to break down problems, debug unexpected behaviour, and organize code into smaller functions.

## ⚙️ Installation and Setup

To run this project locally:

**1. Clone the repository**

```bash
git clone https://github.com/RichealS003/smart-expense-tracker.git
```

**2. Navigate into the project directory**

```bash
cd smart-expense-tracker/Expense_Tracking
```

**3. Install the required dependency**

```bash
pip install requests
```

**4. Run the application**

```bash
python main.py
```

## 🗺️ Development Roadmap

This project is still under development. My next goals include:

- [ ] Calculate total expenditure.
- [ ] Implement currency conversion across expenses with different currencies.
- [ ] Allow users to select a target currency for conversion.
- [ ] Use historical exchange rates based on each expense's purchase date.
- [ ] Display expenses grouped by category.
- [ ] Identify and display the highest expense.
- [ ] Implement expense deletion.
- [ ] Improve API error handling and validation.
- [ ] Add persistent storage using JSON so expenses remain available after the application closes.
- [ ] Improve the overall user experience.

## 📚 What This Project Means to Me

I started this project as a way to strengthen my Python fundamentals, but it has become an opportunity to explore how different programming concepts work together in a practical application.

It has challenged me to think beyond individual lines of code and consider how data moves through an application, how users interact with it, and how external services can extend its functionality.

My biggest takeaway so far is that learning to code is not just about knowing syntax. It is about understanding problems, experimenting with solutions, debugging mistakes, and continuously improving.

This is a work in progress, and I'm excited to keep building, learning, and documenting that journey.

---

**Status:** 🚧 In Development

**Author:** Richeal Streetor
