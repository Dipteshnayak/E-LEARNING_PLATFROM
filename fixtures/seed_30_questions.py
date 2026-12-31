"""
Seed script: Add 30 questions to each course quiz.
Deletes existing questions first, then inserts fresh 30 per quiz.
Run:  python fixtures/seed_30_questions.py
"""
import os, sys, django

# Setup Django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elearning.settings.development')
django.setup()

from apps.quizzes.models import Quiz, Question, Option

# ─── Python Questions ────────────────────────────────────────
PYTHON_QUESTIONS = [
    {
        "text": "What is the output of print(type(5))?",
        "options": [
            ("&lt;class 'int'&gt;", True),
            ("&lt;class 'float'&gt;", False),
            ("&lt;class 'str'&gt;", False),
            ("&lt;class 'number'&gt;", False),
        ],
        "explanation": "In Python, 5 is an integer literal, so type(5) returns <class 'int'>."
    },
    {
        "text": "Which keyword is used to define a function in Python?",
        "options": [
            ("def", True),
            ("func", False),
            ("function", False),
            ("define", False),
        ],
        "explanation": "The 'def' keyword is used to define a function in Python."
    },
    {
        "text": "What does the len() function return when called on a string 'Hello'?",
        "options": [
            ("5", True),
            ("4", False),
            ("6", False),
            ("Error", False),
        ],
        "explanation": "'Hello' has 5 characters, so len('Hello') returns 5."
    },
    {
        "text": "Which of the following is a mutable data type in Python?",
        "options": [
            ("List", True),
            ("Tuple", False),
            ("String", False),
            ("Integer", False),
        ],
        "explanation": "Lists are mutable — you can change their elements after creation."
    },
    {
        "text": "What is the output of print(2 ** 3)?",
        "options": [
            ("8", True),
            ("6", False),
            ("9", False),
            ("5", False),
        ],
        "explanation": "** is the exponentiation operator. 2 ** 3 = 2×2×2 = 8."
    },
    {
        "text": "How do you start a comment in Python?",
        "options": [
            ("# (hash symbol)", True),
            ("// (double slash)", False),
            ("/* */", False),
            ("-- (double dash)", False),
        ],
        "explanation": "Python uses the # symbol to start single-line comments."
    },
    {
        "text": "What is the correct way to create a dictionary in Python?",
        "options": [
            ("{'key': 'value'}", True),
            ("['key': 'value']", False),
            ("('key': 'value')", False),
            ("<'key': 'value'>", False),
        ],
        "explanation": "Dictionaries use curly braces {} with key-value pairs separated by colons."
    },
    {
        "text": "Which method is used to add an element to the end of a list?",
        "options": [
            ("append()", True),
            ("add()", False),
            ("insert()", False),
            ("push()", False),
        ],
        "explanation": "list.append(x) adds element x to the end of the list."
    },
    {
        "text": "What does the 'break' statement do in a loop?",
        "options": [
            ("Exits the loop immediately", True),
            ("Skips the current iteration", False),
            ("Restarts the loop", False),
            ("Does nothing", False),
        ],
        "explanation": "'break' terminates the nearest enclosing loop immediately."
    },
    {
        "text": "What is the output of print('Hello' + ' ' + 'World')?",
        "options": [
            ("Hello World", True),
            ("HelloWorld", False),
            ("Hello + World", False),
            ("Error", False),
        ],
        "explanation": "The + operator concatenates strings. 'Hello' + ' ' + 'World' = 'Hello World'."
    },
    {
        "text": "Which built-in function is used to get user input in Python 3?",
        "options": [
            ("input()", True),
            ("raw_input()", False),
            ("scanf()", False),
            ("read()", False),
        ],
        "explanation": "input() reads a line of text from standard input in Python 3."
    },
    {
        "text": "What is a tuple in Python?",
        "options": [
            ("An immutable ordered sequence", True),
            ("A mutable ordered sequence", False),
            ("An unordered collection of unique elements", False),
            ("A key-value mapping", False),
        ],
        "explanation": "Tuples are immutable ordered sequences, defined with parentheses ()."
    },
    {
        "text": "What does the 'continue' statement do inside a loop?",
        "options": [
            ("Skips the rest of the current iteration and goes to the next", True),
            ("Exits the loop", False),
            ("Restarts the loop from the beginning", False),
            ("Pauses the loop", False),
        ],
        "explanation": "'continue' skips the remaining code in the current iteration and proceeds to the next."
    },
    {
        "text": "How do you create a virtual environment in Python?",
        "options": [
            ("python -m venv myenv", True),
            ("python create venv myenv", False),
            ("pip install venv myenv", False),
            ("python --venv myenv", False),
        ],
        "explanation": "The 'python -m venv myenv' command creates a virtual environment named myenv."
    },
    {
        "text": "What is the output of bool(0)?",
        "options": [
            ("False", True),
            ("True", False),
            ("0", False),
            ("None", False),
        ],
        "explanation": "0 is a falsy value in Python, so bool(0) returns False."
    },
    {
        "text": "Which operator is used for floor division in Python?",
        "options": [
            ("//", True),
            ("/", False),
            ("%", False),
            ("**", False),
        ],
        "explanation": "// performs floor division, discarding the decimal part."
    },
    {
        "text": "What is a lambda function in Python?",
        "options": [
            ("A small anonymous function defined with the lambda keyword", True),
            ("A function that takes no arguments", False),
            ("A recursive function", False),
            ("A built-in Python function", False),
        ],
        "explanation": "Lambda functions are small, anonymous functions written in a single line using the lambda keyword."
    },
    {
        "text": "What is the purpose of the 'self' parameter in Python class methods?",
        "options": [
            ("It refers to the current instance of the class", True),
            ("It refers to the parent class", False),
            ("It is a reserved keyword that must be used", False),
            ("It refers to the class itself, not the instance", False),
        ],
        "explanation": "'self' refers to the current instance and allows access to instance attributes and methods."
    },
    {
        "text": "Which of the following is used to handle exceptions in Python?",
        "options": [
            ("try-except", True),
            ("try-catch", False),
            ("try-handle", False),
            ("do-except", False),
        ],
        "explanation": "Python uses try-except blocks for exception handling."
    },
    {
        "text": "What is the output of list(range(5))?",
        "options": [
            ("[0, 1, 2, 3, 4]", True),
            ("[1, 2, 3, 4, 5]", False),
            ("[0, 1, 2, 3, 4, 5]", False),
            ("[5]", False),
        ],
        "explanation": "range(5) generates numbers from 0 to 4 (5 is excluded)."
    },
    {
        "text": "What does the strip() method do on a string?",
        "options": [
            ("Removes leading and trailing whitespace", True),
            ("Removes all spaces from the string", False),
            ("Splits the string into a list", False),
            ("Converts the string to lowercase", False),
        ],
        "explanation": "strip() removes whitespace (or specified characters) from both ends of a string."
    },
    {
        "text": "What is inheritance in Python OOP?",
        "options": [
            ("A mechanism where a child class acquires properties of a parent class", True),
            ("A way to hide data within a class", False),
            ("A method to create multiple instances", False),
            ("A way to define abstract classes", False),
        ],
        "explanation": "Inheritance allows a child class to inherit attributes and methods from a parent class."
    },
    {
        "text": "What is the output of 'Python'[1:4]?",
        "options": [
            ("yth", True),
            ("Pyt", False),
            ("ytho", False),
            ("Python", False),
        ],
        "explanation": "String slicing [1:4] extracts characters at indices 1, 2, 3 → 'y', 't', 'h'."
    },
    {
        "text": "Which method is used to convert a string to uppercase?",
        "options": [
            ("upper()", True),
            ("toUpper()", False),
            ("capitalize()", False),
            ("upcase()", False),
        ],
        "explanation": "The upper() method returns the string with all characters converted to uppercase."
    },
    {
        "text": "What is a decorator in Python?",
        "options": [
            ("A function that modifies the behavior of another function", True),
            ("A type of loop", False),
            ("A way to define constants", False),
            ("A data structure", False),
        ],
        "explanation": "Decorators wrap a function, modifying its behavior without permanently changing it."
    },
    {
        "text": "What is the difference between '==' and 'is' in Python?",
        "options": [
            ("'==' compares values, 'is' compares identity (memory address)", True),
            ("They are exactly the same", False),
            ("'==' compares identity, 'is' compares values", False),
            ("'is' can only be used with numbers", False),
        ],
        "explanation": "'==' checks value equality; 'is' checks if both variables point to the same object in memory."
    },
    {
        "text": "What does *args do in a function definition?",
        "options": [
            ("Allows the function to accept any number of positional arguments", True),
            ("Makes all arguments required", False),
            ("Accepts only keyword arguments", False),
            ("Limits the function to one argument", False),
        ],
        "explanation": "*args collects extra positional arguments into a tuple."
    },
    {
        "text": "What is a generator in Python?",
        "options": [
            ("A function that uses yield to return values one at a time", True),
            ("A function that generates random numbers", False),
            ("A class that creates objects automatically", False),
            ("A module for generating reports", False),
        ],
        "explanation": "Generators use yield to lazily produce values one at a time, saving memory."
    },
    {
        "text": "What is the output of print(type([]))?",
        "options": [
            ("<class 'list'>", True),
            ("<class 'tuple'>", False),
            ("<class 'dict'>", False),
            ("<class 'set'>", False),
        ],
        "explanation": "[] creates an empty list, so type([]) returns <class 'list'>."
    },
    {
        "text": "Which of the following opens a file for reading in Python?",
        "options": [
            ("open('file.txt', 'r')", True),
            ("open('file.txt', 'w')", False),
            ("open('file.txt', 'a')", False),
            ("open('file.txt', 'x')", False),
        ],
        "explanation": "Mode 'r' opens a file for reading (default mode)."
    },
]

# ─── Django Questions ────────────────────────────────────────
DJANGO_QUESTIONS = [
    {
        "text": "What does MVT stand for in Django?",
        "options": [
            ("Model-View-Template", True),
            ("Model-View-Type", False),
            ("Module-View-Template", False),
            ("Model-Variable-Template", False),
        ],
        "explanation": "Django follows the MVT (Model-View-Template) architectural pattern."
    },
    {
        "text": "Which command creates a new Django project?",
        "options": [
            ("django-admin startproject myproject", True),
            ("django-admin create myproject", False),
            ("python django startproject myproject", False),
            ("django new myproject", False),
        ],
        "explanation": "'django-admin startproject' is the command to create a new Django project."
    },
    {
        "text": "What is the purpose of models.py in a Django app?",
        "options": [
            ("To define database tables as Python classes", True),
            ("To handle URL routing", False),
            ("To render HTML templates", False),
            ("To configure project settings", False),
        ],
        "explanation": "models.py contains Django model classes that map to database tables."
    },
    {
        "text": "Which command is used to apply database migrations in Django?",
        "options": [
            ("python manage.py migrate", True),
            ("python manage.py makemigrations", False),
            ("python manage.py syncdb", False),
            ("python manage.py dbapply", False),
        ],
        "explanation": "'migrate' applies pending migrations to the database."
    },
    {
        "text": "What does {% csrf_token %} do in a Django template?",
        "options": [
            ("Protects against Cross-Site Request Forgery attacks", True),
            ("Encrypts form data", False),
            ("Validates user session", False),
            ("Creates a cookie token", False),
        ],
        "explanation": "{% csrf_token %} inserts a hidden field with a CSRF token for security."
    },
    {
        "text": "What is the Django ORM?",
        "options": [
            ("Object-Relational Mapping — lets you interact with the database using Python objects", True),
            ("A JavaScript framework bundled with Django", False),
            ("A type of middleware", False),
            ("A template rendering engine", False),
        ],
        "explanation": "Django's ORM maps Python classes to database tables and provides a query API."
    },
    {
        "text": "Which file contains the URL patterns for a Django app?",
        "options": [
            ("urls.py", True),
            ("views.py", False),
            ("routes.py", False),
            ("paths.py", False),
        ],
        "explanation": "urls.py defines URL patterns that map URLs to views."
    },
    {
        "text": "What is a Django migration?",
        "options": [
            ("A file that records changes to models and applies them to the database schema", True),
            ("A way to move data between servers", False),
            ("A backup of the database", False),
            ("A method to import data from CSV files", False),
        ],
        "explanation": "Migrations track model changes and apply corresponding schema modifications to the database."
    },
    {
        "text": "Which method in a Django view handles GET requests by default?",
        "options": [
            ("The view function itself handles all HTTP methods; you check request.method", True),
            ("get()", False),
            ("handle_get()", False),
            ("on_get()", False),
        ],
        "explanation": "In function-based views, you check request.method == 'GET' inside the function."
    },
    {
        "text": "What is the purpose of settings.py in Django?",
        "options": [
            ("Contains project configuration like databases, installed apps, middleware, etc.", True),
            ("Defines URL routing patterns", False),
            ("Stores HTML templates", False),
            ("Contains JavaScript code", False),
        ],
        "explanation": "settings.py is the central configuration file for a Django project."
    },
    {
        "text": "What command creates a new Django app within a project?",
        "options": [
            ("python manage.py startapp myapp", True),
            ("python manage.py createapp myapp", False),
            ("django-admin newapp myapp", False),
            ("python manage.py addapp myapp", False),
        ],
        "explanation": "'startapp' creates a new Django app directory with boilerplate files."
    },
    {
        "text": "What is the default database backend for Django?",
        "options": [
            ("SQLite", True),
            ("PostgreSQL", False),
            ("MySQL", False),
            ("MongoDB", False),
        ],
        "explanation": "Django uses SQLite as the default database backend in a new project."
    },
    {
        "text": "What is a ForeignKey in Django models?",
        "options": [
            ("A field that creates a many-to-one relationship between models", True),
            ("A field that stores encrypted data", False),
            ("A unique identifier generated automatically", False),
            ("A field that stores JSON data", False),
        ],
        "explanation": "ForeignKey defines a many-to-one relationship: many records in one table link to one record in another."
    },
    {
        "text": "What does {{ variable }} do in a Django template?",
        "options": [
            ("Outputs the value of the variable", True),
            ("Defines a new variable", False),
            ("Creates a comment", False),
            ("Executes a Python statement", False),
        ],
        "explanation": "Double curly braces {{ }} output the value of a context variable in the template."
    },
    {
        "text": "Which Django command runs the development server?",
        "options": [
            ("python manage.py runserver", True),
            ("python manage.py serve", False),
            ("python manage.py start", False),
            ("python manage.py run", False),
        ],
        "explanation": "'runserver' starts Django's lightweight development web server."
    },
    {
        "text": "What is middleware in Django?",
        "options": [
            ("A framework of hooks into Django's request/response processing", True),
            ("A database connector", False),
            ("A template engine", False),
            ("A type of Django model", False),
        ],
        "explanation": "Middleware processes requests and responses globally before they reach views or after they leave."
    },
    {
        "text": "What is the purpose of the Django admin site?",
        "options": [
            ("A built-in interface for managing application data through CRUD operations", True),
            ("A tool for deploying Django applications", False),
            ("A code editor for Django projects", False),
            ("A monitoring tool for server performance", False),
        ],
        "explanation": "The Django admin provides an auto-generated web interface for managing model data."
    },
    {
        "text": "How do you define a URL pattern in Django?",
        "options": [
            ("path('route/', view_function, name='name')", True),
            ("url.add('route/', view_function)", False),
            ("route('route/', view_function)", False),
            ("define('route/', view_function)", False),
        ],
        "explanation": "Django uses the path() function in urls.py to define URL patterns."
    },
    {
        "text": "What is a QuerySet in Django?",
        "options": [
            ("A collection of database queries that can be filtered, sliced, and iterated", True),
            ("A type of form validation", False),
            ("A list of template tags", False),
            ("A set of URL patterns", False),
        ],
        "explanation": "QuerySets represent a collection of objects from the database and support lazy evaluation."
    },
    {
        "text": "Which template tag is used for loops in Django templates?",
        "options": [
            ("{% for item in list %}", True),
            ("{{ for item in list }}", False),
            ("{# for item in list #}", False),
            ("<% for item in list %>", False),
        ],
        "explanation": "{% for %} is the Django template tag for looping through iterables."
    },
    {
        "text": "What is the purpose of 'makemigrations' command?",
        "options": [
            ("Creates migration files based on model changes", True),
            ("Applies migrations to the database", False),
            ("Deletes all migration files", False),
            ("Rolls back the last migration", False),
        ],
        "explanation": "'makemigrations' detects model changes and generates migration files for them."
    },
    {
        "text": "What is a Django Form used for?",
        "options": [
            ("Handling HTML form input, validation, and cleaning data", True),
            ("Styling HTML pages", False),
            ("Defining database tables", False),
            ("Managing URL routing", False),
        ],
        "explanation": "Django Forms handle user input validation, rendering, and data cleaning."
    },
    {
        "text": "What does on_delete=models.CASCADE mean in a ForeignKey?",
        "options": [
            ("When the referenced object is deleted, also delete the objects that have references to it", True),
            ("Prevent deletion of the referenced object", False),
            ("Set the foreign key to NULL", False),
            ("Set the foreign key to a default value", False),
        ],
        "explanation": "CASCADE means when the parent row is deleted, all related child rows are also deleted."
    },
    {
        "text": "Which decorator makes a Django view require authentication?",
        "options": [
            ("@login_required", True),
            ("@auth_required", False),
            ("@require_login", False),
            ("@authenticated", False),
        ],
        "explanation": "@login_required redirects unauthenticated users to the login page."
    },
    {
        "text": "What is a Django signal?",
        "options": [
            ("A notification mechanism that allows decoupled apps to get notified when certain actions occur", True),
            ("A way to send emails from Django", False),
            ("A JavaScript event handler", False),
            ("A type of HTTP request", False),
        ],
        "explanation": "Signals allow certain senders to notify receivers when actions occur (e.g., post_save)."
    },
    {
        "text": "Where are static files (CSS, JS, images) typically stored in a Django project?",
        "options": [
            ("In a 'static/' directory inside each app or a project-level static folder", True),
            ("In the 'templates/' directory", False),
            ("In the 'media/' directory", False),
            ("In settings.py", False),
        ],
        "explanation": "Static files are stored in 'static/' directories and served via STATIC_URL."
    },
    {
        "text": "What does Django REST Framework (DRF) provide?",
        "options": [
            ("Tools for building Web APIs with serializers, viewsets, and authentication", True),
            ("A frontend JavaScript framework", False),
            ("A database management system", False),
            ("A deployment platform for Django apps", False),
        ],
        "explanation": "DRF extends Django to make it easy to build RESTful APIs."
    },
    {
        "text": "What is the purpose of 'related_name' in a Django model field?",
        "options": [
            ("Specifies the name for the reverse relation from the related model back to this one", True),
            ("Sets the display name in the admin panel", False),
            ("Defines the database column name", False),
            ("Creates an index on the field", False),
        ],
        "explanation": "related_name defines the name used for the reverse relationship from the related model."
    },
    {
        "text": "What is the correct way to extend a base template in Django?",
        "options": [
            ("{% extends 'base.html' %}", True),
            ("{% include 'base.html' %}", False),
            ("{% import 'base.html' %}", False),
            ("{% inherit 'base.html' %}", False),
        ],
        "explanation": "{% extends %} makes the current template inherit from a parent template."
    },
    {
        "text": "What is the purpose of Django's ALLOWED_HOSTS setting?",
        "options": [
            ("A list of host/domain names that this Django site can serve — security against HTTP Host header attacks", True),
            ("A list of IP addresses allowed to access the admin panel", False),
            ("A list of databases the project can connect to", False),
            ("A list of users who can login", False),
        ],
        "explanation": "ALLOWED_HOSTS prevents HTTP Host header attacks by whitelisting valid hostnames."
    },
]

# ─── Data Science Questions ──────────────────────────────────
DATA_SCIENCE_QUESTIONS = [
    {
        "text": "What does the pandas library in Python primarily provide?",
        "options": [
            ("Data structures like DataFrame and Series for data manipulation and analysis", True),
            ("Tools for building neural networks", False),
            ("A web framework for building APIs", False),
            ("Image processing capabilities", False),
        ],
        "explanation": "Pandas provides DataFrame and Series for efficient data manipulation and analysis."
    },
    {
        "text": "What is a NumPy array?",
        "options": [
            ("A homogeneous multi-dimensional array for numerical computations", True),
            ("A Python list with extra methods", False),
            ("A dictionary with numerical keys", False),
            ("A database table stored in memory", False),
        ],
        "explanation": "NumPy arrays (ndarrays) store homogeneous data types and support fast vectorized operations."
    },
    {
        "text": "What does the train_test_split function do in scikit-learn?",
        "options": [
            ("Splits data into training and testing sets for model evaluation", True),
            ("Trains a model and tests it simultaneously", False),
            ("Splits features from labels", False),
            ("Divides data into equal halves", False),
        ],
        "explanation": "train_test_split randomly divides data into training and test subsets for model evaluation."
    },
    {
        "text": "What is a DataFrame in pandas?",
        "options": [
            ("A 2-dimensional labeled data structure with columns of potentially different types", True),
            ("A single column of data", False),
            ("A Python dictionary", False),
            ("A NumPy array", False),
        ],
        "explanation": "A DataFrame is a 2D table with labeled rows and columns, similar to a spreadsheet."
    },
    {
        "text": "What is the purpose of data normalization?",
        "options": [
            ("To scale features to a common range so that no single feature dominates the model", True),
            ("To remove all missing values", False),
            ("To convert categorical data to numerical", False),
            ("To increase the size of the dataset", False),
        ],
        "explanation": "Normalization scales features to a common range (e.g., 0-1) to ensure equal contribution."
    },
    {
        "text": "Which method in pandas is used to check for missing values?",
        "options": [
            ("isnull() or isna()", True),
            ("missing()", False),
            ("check_null()", False),
            ("find_na()", False),
        ],
        "explanation": "isnull() and isna() return a boolean mask showing which values are missing (NaN)."
    },
    {
        "text": "What is overfitting in machine learning?",
        "options": [
            ("When a model learns the training data too well, including noise, and performs poorly on new data", True),
            ("When a model is too simple to capture patterns", False),
            ("When the training data is too small", False),
            ("When the model takes too long to train", False),
        ],
        "explanation": "Overfitting occurs when the model memorizes training data instead of learning general patterns."
    },
    {
        "text": "What does the groupby() method do in pandas?",
        "options": [
            ("Groups data by one or more columns and allows aggregate operations on each group", True),
            ("Sorts the DataFrame by columns", False),
            ("Merges two DataFrames", False),
            ("Filters rows based on conditions", False),
        ],
        "explanation": "groupby() splits data into groups and enables aggregate functions like sum, mean, count per group."
    },
    {
        "text": "What is the difference between supervised and unsupervised learning?",
        "options": [
            ("Supervised uses labeled data; unsupervised finds patterns in unlabeled data", True),
            ("Supervised is faster; unsupervised is slower", False),
            ("Supervised uses neural networks; unsupervised uses decision trees", False),
            ("There is no difference", False),
        ],
        "explanation": "Supervised learning trains on labeled examples; unsupervised learning discovers hidden patterns without labels."
    },
    {
        "text": "Which library is commonly used for data visualization in Python?",
        "options": [
            ("Matplotlib", True),
            ("NumPy", False),
            ("Scikit-learn", False),
            ("Flask", False),
        ],
        "explanation": "Matplotlib is the most widely used Python library for creating static visualizations."
    },
    {
        "text": "What is the purpose of the describe() method in pandas?",
        "options": [
            ("Generates descriptive statistics (count, mean, std, min, quartiles, max) for numerical columns", True),
            ("Describes the schema of the DataFrame", False),
            ("Prints the first 5 rows", False),
            ("Shows the column data types", False),
        ],
        "explanation": "describe() provides summary statistics for numerical columns in a DataFrame."
    },
    {
        "text": "What is a confusion matrix?",
        "options": [
            ("A table that shows true positives, true negatives, false positives, and false negatives of a classifier", True),
            ("A matrix used for matrix multiplication", False),
            ("A tool for feature selection", False),
            ("A graph showing training loss over time", False),
        ],
        "explanation": "A confusion matrix summarizes classifier performance by comparing predicted vs. actual labels."
    },
    {
        "text": "What does the loc[] accessor do in pandas?",
        "options": [
            ("Selects data by label-based indexing (row and column labels)", True),
            ("Selects data by integer position", False),
            ("Locates missing values", False),
            ("Returns the memory location of data", False),
        ],
        "explanation": "loc[] accesses rows and columns by their labels (names), not integer positions."
    },
    {
        "text": "What is the purpose of cross-validation?",
        "options": [
            ("To evaluate model performance by training and testing on different subsets of data", True),
            ("To increase training data size", False),
            ("To preprocess the data", False),
            ("To visualize model predictions", False),
        ],
        "explanation": "Cross-validation rotates training/testing splits to give a more reliable estimate of model performance."
    },
    {
        "text": "What is the difference between iloc[] and loc[] in pandas?",
        "options": [
            ("iloc uses integer-based indexing, loc uses label-based indexing", True),
            ("They are the same", False),
            ("iloc is faster than loc", False),
            ("loc only works with numerical columns", False),
        ],
        "explanation": "iloc[] selects by integer position; loc[] selects by label name."
    },
    {
        "text": "What is feature engineering?",
        "options": [
            ("The process of creating new features or transforming existing ones to improve model performance", True),
            ("Selecting the best machine learning algorithm", False),
            ("Removing outliers from the dataset", False),
            ("Splitting data into training and testing sets", False),
        ],
        "explanation": "Feature engineering creates or transforms features to help the model learn better patterns."
    },
    {
        "text": "What does the value_counts() method do in pandas?",
        "options": [
            ("Returns the count of unique values in a Series, sorted by frequency", True),
            ("Counts the total number of rows", False),
            ("Counts missing values", False),
            ("Returns the sum of all values", False),
        ],
        "explanation": "value_counts() tallies how many times each unique value appears in a Series."
    },
    {
        "text": "What is a decision tree?",
        "options": [
            ("A supervised learning algorithm that makes decisions by splitting data based on feature values", True),
            ("A data structure for storing hierarchical data", False),
            ("An unsupervised clustering algorithm", False),
            ("A neural network architecture", False),
        ],
        "explanation": "Decision trees split data at each node based on feature thresholds to make predictions."
    },
    {
        "text": "What is the purpose of the fillna() method in pandas?",
        "options": [
            ("Fills missing (NaN) values with a specified value or method", True),
            ("Finds all NaN values in the DataFrame", False),
            ("Removes rows with NaN values", False),
            ("Replaces zero values with NaN", False),
        ],
        "explanation": "fillna() replaces NaN values with a specified constant, mean, median, or interpolation."
    },
    {
        "text": "What does R-squared (R²) measure?",
        "options": [
            ("The proportion of variance in the dependent variable that is predictable from the independent variables", True),
            ("The correlation between two variables", False),
            ("The number of features in the model", False),
            ("The speed of model training", False),
        ],
        "explanation": "R² indicates how well the model's predictions match the actual values (1.0 = perfect fit)."
    },
    {
        "text": "What is the merge() function used for in pandas?",
        "options": [
            ("Combining two DataFrames based on common columns (like SQL JOIN)", True),
            ("Sorting a DataFrame", False),
            ("Splitting a DataFrame into two parts", False),
            ("Appending rows to a DataFrame", False),
        ],
        "explanation": "merge() joins DataFrames on specified key columns, similar to SQL JOIN operations."
    },
    {
        "text": "What is the purpose of Seaborn library?",
        "options": [
            ("A statistical data visualization library built on top of Matplotlib", True),
            ("A machine learning framework", False),
            ("A web scraping library", False),
            ("A database connector", False),
        ],
        "explanation": "Seaborn provides a high-level interface for attractive statistical graphics on top of Matplotlib."
    },
    {
        "text": "What is the difference between precision and recall?",
        "options": [
            ("Precision measures correctness of positive predictions; recall measures coverage of actual positives", True),
            ("Precision is always higher than recall", False),
            ("They measure the same thing differently", False),
            ("Precision is for regression; recall is for classification", False),
        ],
        "explanation": "Precision = TP/(TP+FP); Recall = TP/(TP+FN). Precision focuses on prediction quality, recall on completeness."
    },
    {
        "text": "What does np.reshape() do in NumPy?",
        "options": [
            ("Changes the shape of an array without changing its data", True),
            ("Sorts the array", False),
            ("Removes duplicate elements", False),
            ("Converts the array to a list", False),
        ],
        "explanation": "reshape() changes the dimensions of a NumPy array while keeping the same data."
    },
    {
        "text": "What is linear regression?",
        "options": [
            ("A supervised learning algorithm that models the relationship between variables using a straight line", True),
            ("A classification algorithm", False),
            ("An unsupervised clustering method", False),
            ("A data preprocessing technique", False),
        ],
        "explanation": "Linear regression fits a straight line (y = mx + b) to predict a continuous target variable."
    },
    {
        "text": "What is the apply() method used for in pandas?",
        "options": [
            ("Applies a function along an axis of the DataFrame (rows or columns)", True),
            ("Applies formatting to the DataFrame display", False),
            ("Applies a filter to remove rows", False),
            ("Applies machine learning models to data", False),
        ],
        "explanation": "apply() runs a function on each row or column of a DataFrame."
    },
    {
        "text": "What is the F1 score?",
        "options": [
            ("The harmonic mean of precision and recall", True),
            ("The arithmetic mean of accuracy and precision", False),
            ("The sum of true positives and true negatives", False),
            ("A measure of model training speed", False),
        ],
        "explanation": "F1 = 2 × (Precision × Recall) / (Precision + Recall), balancing both metrics."
    },
    {
        "text": "What is broadcasting in NumPy?",
        "options": [
            ("A mechanism that allows NumPy to work with arrays of different shapes during arithmetic operations", True),
            ("A way to send arrays to multiple processes", False),
            ("A method to duplicate array elements", False),
            ("A feature for network communication", False),
        ],
        "explanation": "Broadcasting lets NumPy perform element-wise operations on arrays of different shapes by expanding dimensions."
    },
    {
        "text": "What is the purpose of the dropna() method in pandas?",
        "options": [
            ("Removes rows or columns containing missing (NaN) values", True),
            ("Drops duplicate rows", False),
            ("Drops specific columns by name", False),
            ("Removes outliers", False),
        ],
        "explanation": "dropna() removes rows (default) or columns that contain any NaN values."
    },
    {
        "text": "What is k-means clustering?",
        "options": [
            ("An unsupervised algorithm that partitions data into k groups based on distance to centroids", True),
            ("A supervised classification algorithm", False),
            ("A regression technique", False),
            ("A feature selection method", False),
        ],
        "explanation": "K-means assigns data points to k clusters by minimizing distance to each cluster's centroid."
    },
]


def seed_questions():
    quiz_data = {
        "Python Basics Quiz": PYTHON_QUESTIONS,
        "Django Fundamentals Quiz": DJANGO_QUESTIONS,
        "Data Science Basics Quiz": DATA_SCIENCE_QUESTIONS,
    }

    for quiz_title, questions in quiz_data.items():
        try:
            quiz = Quiz.objects.get(title=quiz_title)
        except Quiz.DoesNotExist:
            print(f"  ✗ Quiz '{quiz_title}' not found! Skipping.")
            continue

        # Delete existing questions first
        old_count = quiz.questions.count()
        quiz.questions.all().delete()
        print(f"\n🗑  Deleted {old_count} old questions from '{quiz_title}'")

        for i, q_data in enumerate(questions, start=1):
            question = Question.objects.create(
                quiz=quiz,
                text=q_data["text"],
                question_type="mcq",
                marks=1,
                explanation=q_data.get("explanation", ""),
                order=i,
            )
            for opt_text, is_correct in q_data["options"]:
                Option.objects.create(
                    question=question,
                    text=opt_text,
                    is_correct=is_correct,
                )

        print(f"✅ Seeded {len(questions)} questions for '{quiz_title}' (Course: {quiz.course.title})")

    # Summary
    print("\n─── Summary ───")
    for q in Quiz.objects.all():
        print(f"  {q.course.title} → {q.title}: {q.questions.count()} questions (pass: {q.pass_percentage}%)")


if __name__ == "__main__":
    seed_questions()

