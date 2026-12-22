
# ==========================================
# PREPWISE AI - DETAILED LEARNING ROADMAP
# Part 1: Helper functions and first 6 roles
# ==========================================

def make_plan(
    topic,
    tasks,
    resource,
    project,
    level="Beginner",
    subtopics=None,
    practice=None,
    assessment=None,
    duration="Self-paced"
):
    """Create one detailed learning module."""

    return {
        "topic": topic,
        "level": level,
        "subtopics": subtopics or [],
        "tasks": tasks,
        "practice": practice or [],
        "resource": resource,
        "assessment": assessment or [],
        "project": project,
        "duration": duration
    }


ROLE_ROADMAPS = {

    # ======================================
    # 1. SOFTWARE DEVELOPER
    # ======================================

    "Software Developer": {

        "Software Development": [
            make_plan(
                "Programming Fundamentals",
                [
                    "Learn variables, data types and operators.",
                    "Understand conditional statements and loops.",
                    "Learn functions and modular programming.",
                    "Practise input and output operations."
                ],
                "W3Schools - Programming Tutorials",
                "Build a student marks management program.",
                "Beginner",
                [
                    "Variables and data types",
                    "Operators",
                    "If-else statements",
                    "For and while loops",
                    "Functions"
                ],
                [
                    "Solve 10 beginner programming problems.",
                    "Write programs using loops and functions."
                ],
                [
                    "Explain the difference between a variable and a data type.",
                    "Write a program using conditional statements."
                ]
            ),
            make_plan(
                "Object-Oriented Programming",
                [
                    "Understand classes and objects.",
                    "Practise inheritance and polymorphism.",
                    "Learn encapsulation and abstraction.",
                    "Understand constructors and methods."
                ],
                "W3Schools - Python OOP / Java OOP",
                "Build a library management system.",
                "Intermediate",
                [
                    "Classes and objects",
                    "Constructors",
                    "Inheritance",
                    "Polymorphism",
                    "Encapsulation and abstraction"
                ],
                [
                    "Create classes for students and books.",
                    "Implement inheritance in a small program."
                ],
                [
                    "Explain the four pillars of OOP.",
                    "Demonstrate inheritance with an example."
                ]
            ),
            make_plan(
                "Software Development Practices",
                [
                    "Understand the software development life cycle.",
                    "Learn debugging and error handling.",
                    "Understand Git and GitHub.",
                    "Learn basic software testing."
                ],
                "GitHub Skills and Software Engineering Tutorials",
                "Develop and maintain a version-controlled application.",
                "Advanced",
                [
                    "SDLC",
                    "Debugging",
                    "Exception handling",
                    "Git and GitHub",
                    "Unit testing"
                ],
                [
                    "Upload a project to GitHub.",
                    "Write test cases for a program."
                ],
                [
                    "Explain the stages of SDLC.",
                    "Demonstrate Git commit and push."
                ]
            )
        ],

        "Problem Solving": [
            make_plan(
                "Data Structures and Algorithms",
                [
                    "Learn arrays, strings and linked lists.",
                    "Understand stacks and queues.",
                    "Study trees and graphs.",
                    "Learn sorting and searching algorithms."
                ],
                "GeeksforGeeks - Data Structures and Algorithms",
                "Build a program that manages and searches student records.",
                "Intermediate",
                [
                    "Arrays and strings",
                    "Linked lists",
                    "Stacks and queues",
                    "Trees and graphs",
                    "Sorting and searching"
                ],
                [
                    "Solve 15 DSA problems.",
                    "Implement binary search and merge sort."
                ],
                [
                    "Explain the difference between a stack and queue.",
                    "Compare linear search and binary search."
                ]
            ),
            make_plan(
                "Algorithm Analysis",
                [
                    "Understand time complexity.",
                    "Learn space complexity.",
                    "Study Big O notation.",
                    "Compare algorithm efficiency."
                ],
                "Programiz - Algorithms",
                "Compare the performance of different sorting algorithms.",
                "Advanced",
                [
                    "Time complexity",
                    "Space complexity",
                    "Big O notation",
                    "Algorithm optimisation"
                ],
                [
                    "Calculate the complexity of 5 programs.",
                    "Compare two searching algorithms."
                ],
                [
                    "What is Big O notation?",
                    "Explain O(n) and O(log n)."
                ]
            )
        ],

        "Database Management": [
            make_plan(
                "SQL and Database Fundamentals",
                [
                    "Understand tables, rows and columns.",
                    "Learn CREATE, INSERT, SELECT and UPDATE.",
                    "Practise DELETE and DROP commands.",
                    "Learn primary and foreign keys."
                ],
                "W3Schools - SQL Tutorial",
                "Create a student database using SQL.",
                "Beginner",
                [
                    "Relational databases",
                    "SQL commands",
                    "Primary keys",
                    "Foreign keys",
                    "Constraints"
                ],
                [
                    "Write 15 SQL queries.",
                    "Create and populate three related tables."
                ],
                [
                    "Explain primary and foreign keys.",
                    "Write a query using SELECT and WHERE."
                ]
            ),
            make_plan(
                "Advanced Database Concepts",
                [
                    "Learn joins and subqueries.",
                    "Understand database normalisation.",
                    "Study transactions and ACID properties.",
                    "Practise database indexing."
                ],
                "SQLBolt and PostgreSQL Documentation",
                "Build a database for an online shopping application.",
                "Advanced",
                [
                    "Joins",
                    "Subqueries",
                    "Normalisation",
                    "Transactions",
                    "Indexes"
                ],
                [
                    "Write queries using different joins.",
                    "Design a normalised database."
                ],
                [
                    "Explain database normalisation.",
                    "Describe the ACID properties."
                ]
            )
        ]
    },


    # ======================================
    # 2. PYTHON DEVELOPER
    # ======================================

    "Python Developer": {

        "Python": [
            make_plan(
                "Python Fundamentals",
                [
                    "Learn Python syntax and indentation.",
                    "Understand variables and data types.",
                    "Practise conditions and loops.",
                    "Learn functions and modules."
                ],
                "Official Python Tutorial",
                "Build a simple calculator using Python.",
                "Beginner",
                [
                    "Python syntax",
                    "Variables and data types",
                    "Operators",
                    "Conditions and loops",
                    "Functions and modules"
                ],
                [
                    "Solve 15 Python beginner problems.",
                    "Write programs using functions."
                ],
                [
                    "Explain lists and tuples.",
                    "Write a program using a loop."
                ]
            ),
            make_plan(
                "Advanced Python Programming",
                [
                    "Learn lists, tuples, sets and dictionaries.",
                    "Understand file handling.",
                    "Practise exception handling.",
                    "Learn decorators and generators."
                ],
                "Real Python Tutorials",
                "Build a file-based expense management application.",
                "Intermediate",
                [
                    "Collections",
                    "File handling",
                    "Exception handling",
                    "List comprehensions",
                    "Decorators and generators"
                ],
                [
                    "Read and write files using Python.",
                    "Handle different types of exceptions."
                ],
                [
                    "Compare lists, tuples and sets.",
                    "Explain exception handling."
                ]
            ),
            make_plan(
                "Python Backend Development",
                [
                    "Understand HTTP and REST APIs.",
                    "Learn Flask or FastAPI.",
                    "Connect Python applications to databases.",
                    "Learn API testing and authentication."
                ],
                "FastAPI Official Documentation",
                "Develop a student management REST API.",
                "Advanced",
                [
                    "HTTP methods",
                    "REST API concepts",
                    "FastAPI or Flask",
                    "Database connectivity",
                    "API authentication"
                ],
                [
                    "Create GET, POST, PUT and DELETE endpoints.",
                    "Test APIs using Postman."
                ],
                [
                    "Explain REST APIs.",
                    "Demonstrate an API request and response."
                ]
            ),
            make_plan(
                "Testing and Deployment",
                [
                    "Learn unit testing using pytest.",
                    "Understand virtual environments.",
                    "Learn application configuration.",
                    "Deploy a Python application."
                ],
                "Python Packaging Guide and pytest Documentation",
                "Deploy your Python API as a working application.",
                "Advanced",
                [
                    "pytest",
                    "Virtual environments",
                    "Requirements files",
                    "Environment variables",
                    "Deployment basics"
                ],
                [
                    "Write unit tests.",
                    "Create a requirements.txt file."
                ],
                [
                    "Explain the purpose of unit testing.",
                    "Describe how to deploy a Python project."
                ]
            )
        ],

        "Problem Solving": [
            make_plan(
                "Python Problem Solving and DSA",
                [
                    "Practise string and list problems.",
                    "Learn searching and sorting.",
                    "Understand stacks and queues.",
                    "Solve coding interview problems."
                ],
                "HackerRank - Python Practice",
                "Build a Python-based coding problem collection.",
                "Intermediate",
                [
                    "Strings and lists",
                    "Dictionaries",
                    "Searching",
                    "Sorting",
                    "Stacks and queues"
                ],
                [
                    "Solve 20 Python coding problems.",
                    "Implement sorting and searching."
                ],
                [
                    "Solve a string manipulation problem.",
                    "Explain binary search."
                ]
            )
        ],

        "Database Management": [
            make_plan(
                "Python Database Integration",
                [
                    "Understand SQL database connections.",
                    "Learn SQLite or PostgreSQL integration.",
                    "Perform CRUD operations.",
                    "Use parameterised queries."
                ],
                "Python sqlite3 Documentation",
                "Create a Python application connected to a student database.",
                "Intermediate",
                [
                    "SQLite",
                    "Database connections",
                    "CRUD operations",
                    "SQL queries",
                    "Database security basics"
                ],
                [
                    "Connect Python with SQLite.",
                    "Perform insert, update and delete operations."
                ],
                [
                    "Explain CRUD operations.",
                    "Why should parameterised queries be used?"
                ]
            )
        ]
    },


    # ======================================
    # 3. JAVA DEVELOPER
    # ======================================

    "Java Developer": {

        "Java": [
            make_plan(
                "Core Java Fundamentals",
                [
                    "Learn Java syntax and program structure.",
                    "Understand variables and data types.",
                    "Practise conditions and loops.",
                    "Learn methods and arrays."
                ],
                "Oracle Java Tutorials",
                "Build a Java-based student marks calculator.",
                "Beginner",
                [
                    "Java syntax",
                    "Data types",
                    "Operators",
                    "Conditions and loops",
                    "Methods and arrays"
                ],
                [
                    "Write 10 basic Java programs.",
                    "Practise array operations."
                ],
                [
                    "Explain the JVM, JRE and JDK.",
                    "Write a Java program using a loop."
                ]
            ),
            make_plan(
                "Object-Oriented Java",
                [
                    "Understand classes and objects.",
                    "Learn inheritance and interfaces.",
                    "Practise polymorphism and encapsulation.",
                    "Understand exception handling."
                ],
                "Oracle Java Object-Oriented Programming Tutorials",
                "Build a bank account management application.",
                "Intermediate",
                [
                    "Classes and objects",
                    "Constructors",
                    "Inheritance",
                    "Interfaces",
                    "Polymorphism",
                    "Exception handling"
                ],
                [
                    "Create multiple related Java classes.",
                    "Implement an interface."
                ],
                [
                    "Explain inheritance and interfaces.",
                    "Demonstrate method overriding."
                ]
            ),
            make_plan(
                "Java Collections and Advanced Concepts",
                [
                    "Learn ArrayList and LinkedList.",
                    "Understand HashMap and HashSet.",
                    "Learn generics and streams.",
                    "Practise file handling."
                ],
                "Baeldung - Java Tutorials",
                "Build a Java employee record management system.",
                "Advanced",
                [
                    "Collections framework",
                    "Generics",
                    "Lambda expressions",
                    "Streams",
                    "File handling"
                ],
                [
                    "Practise collection-based programs.",
                    "Process data using Java streams."
                ],
                [
                    "Compare ArrayList and LinkedList.",
                    "Explain HashMap."
                ]
            ),
            make_plan(
                "Java Backend Development",
                [
                    "Understand JDBC.",
                    "Learn Spring Boot fundamentals.",
                    "Create REST APIs.",
                    "Connect applications to databases."
                ],
                "Spring Boot Official Guides",
                "Develop a Java-based student management REST API.",
                "Advanced",
                [
                    "JDBC",
                    "Spring Boot",
                    "REST APIs",
                    "Dependency injection",
                    "Database integration"
                ],
                [
                    "Create a basic Spring Boot application.",
                    "Develop CRUD API endpoints."
                ],
                [
                    "What is Spring Boot?",
                    "Explain dependency injection."
                ]
            )
        ],

        "Problem Solving": [
            make_plan(
                "Java Data Structures and Algorithms",
                [
                    "Learn arrays and strings.",
                    "Practise linked lists, stacks and queues.",
                    "Study trees and graphs.",
                    "Implement sorting and searching."
                ],
                "GeeksforGeeks - Java DSA",
                "Create a Java-based library search system.",
                "Intermediate",
                [
                    "Arrays and strings",
                    "Linked lists",
                    "Stacks and queues",
                    "Trees and graphs",
                    "Sorting and searching"
                ],
                [
                    "Solve 15 Java DSA problems.",
                    "Implement binary search."
                ],
                [
                    "Explain stack and queue operations.",
                    "Compare sorting algorithms."
                ]
            )
        ],

        "Database Management": [
            make_plan(
                "Java and SQL Database Integration",
                [
                    "Learn SQL fundamentals.",
                    "Understand JDBC connections.",
                    "Perform database CRUD operations.",
                    "Practise prepared statements."
                ],
                "Oracle JDBC Documentation and W3Schools SQL",
                "Connect a Java application to a student database.",
                "Intermediate",
                [
                    "SQL queries",
                    "JDBC",
                    "Prepared statements",
                    "CRUD operations",
                    "Database transactions"
                ],
                [
                    "Connect Java with MySQL or SQLite.",
                    "Perform database operations using JDBC."
                ],
                [
                    "What is JDBC?",
                    "Explain prepared statements."
                ]
            )
        ]
    },


    # ======================================
    # 4. FULL STACK DEVELOPER
    # ======================================

    "Full Stack Developer": {

        "Full Stack Development": [
            make_plan(
                "HTML and CSS Fundamentals",
                [
                    "Learn HTML page structure.",
                    "Understand headings, forms and tables.",
                    "Learn CSS selectors and properties.",
                    "Practise responsive layouts."
                ],
                "MDN Web Docs - HTML and CSS",
                "Design a personal portfolio website.",
                "Beginner",
                [
                    "HTML elements",
                    "Forms and tables",
                    "CSS selectors",
                    "Box model",
                    "Flexbox and Grid"
                ],
                [
                    "Create three web pages.",
                    "Make a page responsive."
                ],
                [
                    "Explain HTML and CSS.",
                    "Describe the CSS box model."
                ]
            ),
            make_plan(
                "JavaScript and Frontend Development",
                [
                    "Learn JavaScript variables and functions.",
                    "Understand DOM manipulation.",
                    "Practise events and form validation.",
                    "Learn asynchronous JavaScript."
                ],
                "MDN JavaScript Guide",
                "Build an interactive task management website.",
                "Intermediate",
                [
                    "JavaScript fundamentals",
                    "DOM",
                    "Events",
                    "Promises",
                    "Async and await"
                ],
                [
                    "Create interactive forms.",
                    "Fetch and display API data."
                ],
                [
                    "Explain DOM manipulation.",
                    "What is asynchronous JavaScript?"
                ]
            ),
            make_plan(
                "Frontend Framework Development",
                [
                    "Learn React components.",
                    "Understand props and state.",
                    "Practise hooks and routing.",
                    "Connect the frontend to APIs."
                ],
                "React Official Documentation",
                "Build a React-based placement preparation dashboard.",
                "Advanced",
                [
                    "Components",
                    "Props and state",
                    "React hooks",
                    "Routing",
                    "API integration"
                ],
                [
                    "Build reusable components.",
                    "Connect a React page to an API."
                ],
                [
                    "Explain props and state.",
                    "Describe the use of useEffect."
                ]
            )
        ],

        "Web Development": [
            make_plan(
                "Backend and REST API Development",
                [
                    "Understand client-server architecture.",
                    "Learn backend programming using Node.js or Python.",
                    "Create REST API endpoints.",
                    "Implement authentication."
                ],
                "Node.js and Express Official Documentation",
                "Create a backend for an online shopping application.",
                "Intermediate",
                [
                    "Client-server architecture",
                    "Backend fundamentals",
                    "REST APIs",
                    "Authentication",
                    "Server-side validation"
                ],
                [
                    "Create CRUD API endpoints.",
                    "Test APIs using Postman."
                ],
                [
                    "Explain client-server architecture.",
                    "Describe HTTP methods."
                ]
            ),
            make_plan(
                "Web Application Security and Deployment",
                [
                    "Understand common web security risks.",
                    "Learn authentication and authorisation.",
                    "Understand environment variables.",
                    "Deploy a full stack application."
                ],
                "OWASP Web Security and Deployment Guides",
                "Deploy a secure full stack web application.",
                "Advanced",
                [
                    "Authentication",
                    "Authorisation",
                    "Input validation",
                    "HTTPS",
                    "Deployment"
                ],
                [
                    "Add login and registration.",
                    "Deploy frontend and backend."
                ],
                [
                    "Explain authentication and authorisation.",
                    "Identify common web security risks."
                ]
            )
        ],

        "Database Management": [
            make_plan(
                "Database Design and Integration",
                [
                    "Understand relational databases.",
                    "Learn SQL queries and joins.",
                    "Design database tables.",
                    "Connect backend APIs to a database."
                ],
                "W3Schools SQL and PostgreSQL Documentation",
                "Create a database for an e-commerce application.",
                "Intermediate",
                [
                    "SQL fundamentals",
                    "Database relationships",
                    "Joins",
                    "Normalisation",
                    "Backend database integration"
                ],
                [
                    "Create related database tables.",
                    "Connect the backend to the database."
                ],
                [
                    "Explain database normalisation.",
                    "Write a query using JOIN."
                ]
            )
        ]
    },


    # ======================================
    # 5. AI ENGINEER
    # ======================================

    "AI Engineer": {

        "Artificial Intelligence": [
            make_plan(
                "Artificial Intelligence Fundamentals",
                [
                    "Understand what artificial intelligence is.",
                    "Learn types of AI and intelligent agents.",
                    "Study search and problem-solving methods.",
                    "Understand real-world AI applications."
                ],
                "IBM - Introduction to Artificial Intelligence",
                "Build a simple rule-based intelligent chatbot.",
                "Beginner",
                [
                    "AI fundamentals",
                    "Types of AI",
                    "Intelligent agents",
                    "Search algorithms",
                    "AI applications"
                ],
                [
                    "Identify AI applications in daily life.",
                    "Implement a simple search algorithm."
                ],
                [
                    "Define artificial intelligence.",
                    "Differentiate AI and machine learning."
                ]
            ),
            make_plan(
                "Natural Language Processing",
                [
                    "Understand text preprocessing.",
                    "Learn tokenisation and stemming.",
                    "Explore text classification.",
                    "Understand sentiment analysis."
                ],
                "Hugging Face NLP Course",
                "Build a sentiment analysis application.",
                "Intermediate",
                [
                    "Text cleaning",
                    "Tokenisation",
                    "Stemming and lemmatisation",
                    "Text classification",
                    "Sentiment analysis"
                ],
                [
                    "Preprocess a text dataset.",
                    "Train a basic text classification model."
                ],
                [
                    "Explain tokenisation.",
                    "What is sentiment analysis?"
                ]
            ),
            make_plan(
                "Generative AI and Large Language Models",
                [
                    "Understand generative AI concepts.",
                    "Learn how large language models work.",
                    "Explore prompt engineering.",
                    "Understand embeddings and retrieval-augmented generation."
                ],
                "Hugging Face Course and Google AI Learning Resources",
                "Build a document question-answering assistant.",
                "Advanced",
                [
                    "Generative AI",
                    "LLM fundamentals",
                    "Prompt engineering",
                    "Embeddings",
                    "RAG fundamentals"
                ],
                [
                    "Experiment with different prompts.",
                    "Build a small document-based chatbot."
                ],
                [
                    "Explain how an LLM generates text.",
                    "What is RAG?"
                ]
            )
        ],

        "Python": [
            make_plan(
                "Python for AI Development",
                [
                    "Learn Python programming fundamentals.",
                    "Practise NumPy and Pandas.",
                    "Learn data visualisation.",
                    "Understand Python project structure."
                ],
                "Official Python, NumPy and Pandas Tutorials",
                "Build a data analysis application using Python.",
                "Beginner",
                [
                    "Python fundamentals",
                    "NumPy",
                    "Pandas",
                    "Matplotlib",
                    "Data handling"
                ],
                [
                    "Load and clean a dataset.",
                    "Create charts using Matplotlib."
                ],
                [
                    "Explain NumPy arrays.",
                    "Describe the use of Pandas."
                ]
            )
        ],

        "Machine Learning": [
            make_plan(
                "Machine Learning Fundamentals",
                [
                    "Understand supervised and unsupervised learning.",
                    "Learn regression and classification.",
                    "Study clustering algorithms.",
                    "Understand model evaluation."
                ],
                "Google Machine Learning Crash Course",
                "Build a student performance prediction model.",
                "Intermediate",
                [
                    "Supervised learning",
                    "Unsupervised learning",
                    "Regression",
                    "Classification",
                    "Clustering"
                ],
                [
                    "Train a regression model.",
                    "Evaluate a classification model."
                ],
                [
                    "Differentiate supervised and unsupervised learning.",
                    "Explain model accuracy."
                ]
            ),
            make_plan(
                "Deep Learning Fundamentals",
                [
                    "Understand neural networks.",
                    "Learn activation functions.",
                    "Explore CNNs and RNNs.",
                    "Practise using TensorFlow or PyTorch."
                ],
                "TensorFlow and PyTorch Official Tutorials",
                "Build an image classification model.",
                "Advanced",
                [
                    "Neural networks",
                    "Activation functions",
                    "Backpropagation",
                    "CNNs",
                    "RNNs"
                ],
                [
                    "Train a simple neural network.",
                    "Experiment with an image dataset."
                ],
                [
                    "Explain a neural network.",
                    "What is backpropagation?"
                ]
            )
        ]
    },


    # ======================================
    # 6. MACHINE LEARNING ENGINEER
    # ======================================

    "Machine Learning Engineer": {

        "Machine Learning": [
            make_plan(
                "Machine Learning Foundations",
                [
                    "Understand the machine learning workflow.",
                    "Learn supervised and unsupervised learning.",
                    "Study regression and classification.",
                    "Understand training and testing datasets."
                ],
                "Google Machine Learning Crash Course",
                "Build a house price prediction model.",
                "Beginner",
                [
                    "ML workflow",
                    "Supervised learning",
                    "Unsupervised learning",
                    "Regression",
                    "Classification"
                ],
                [
                    "Train a linear regression model.",
                    "Split a dataset into training and testing sets."
                ],
                [
                    "Explain supervised learning.",
                    "Differentiate training and testing data."
                ]
            ),
            make_plan(
                "Feature Engineering and Model Evaluation",
                [
                    "Learn data preprocessing.",
                    "Handle missing values.",
                    "Understand feature selection.",
                    "Evaluate models using suitable metrics."
                ],
                "Scikit-learn User Guide",
                "Create a complete preprocessing and prediction pipeline.",
                "Intermediate",
                [
                    "Missing value handling",
                    "Encoding",
                    "Feature scaling",
                    "Feature selection",
                    "Evaluation metrics"
                ],
                [
                    "Clean a real-world dataset.",
                    "Compare two ML models."
                ],
                [
                    "Explain overfitting and underfitting.",
                    "Compare precision and recall."
                ]
            ),
            make_plan(
                "Advanced Machine Learning and Deep Learning",
                [
                    "Study ensemble learning.",
                    "Understand hyperparameter tuning.",
                    "Learn neural networks.",
                    "Explore CNNs and transfer learning."
                ],
                "TensorFlow, PyTorch and Scikit-learn Tutorials",
                "Build an image classification model using deep learning.",
                "Advanced",
                [
                    "Random forests",
                    "Boosting",
                    "Hyperparameter tuning",
                    "Neural networks",
                    "Transfer learning"
                ],
                [
                    "Tune an ML model.",
                    "Train a neural network."
                ],
                [
                    "Explain ensemble learning.",
                    "What is transfer learning?"
                ]
            )
        ],

        "Python": [
            make_plan(
                "Python for Machine Learning",
                [
                    "Learn Python functions and data structures.",
                    "Practise NumPy and Pandas.",
                    "Use Matplotlib for visualisation.",
                    "Learn Scikit-learn workflows."
                ],
                "Python, NumPy, Pandas and Scikit-learn Official Tutorials",
                "Create an end-to-end ML project using Python.",
                "Beginner",
                [
                    "Python fundamentals",
                    "NumPy",
                    "Pandas",
                    "Matplotlib",
                    "Scikit-learn"
                ],
                [
                    "Explore a dataset using Pandas.",
                    "Train a model using Scikit-learn."
                ],
                [
                    "Explain the purpose of NumPy.",
                    "Describe the ML workflow in Scikit-learn."
                ]
            )
        ],

        "Artificial Intelligence": [
            make_plan(
                "AI Concepts for ML Engineers",
                [
                    "Understand AI and intelligent systems.",
                    "Learn basic search algorithms.",
                    "Explore NLP and computer vision.",
                    "Understand practical AI applications."
                ],
                "IBM AI Learning Resources",
                "Build an AI-powered image or text classification application.",
                "Intermediate",
                [
                    "AI fundamentals",
                    "Search algorithms",
                    "NLP fundamentals",
                    "Computer vision basics",
                    "AI applications"
                ],
                [
                    "Explore an NLP dataset.",
                    "Experiment with an image classification model."
                ],
                [
                    "Explain the relationship between AI and ML.",
                    "Give an example of computer vision."
                ]
            )
        ]
    }

}

# End of Part 1
# Add Part 2 below this code.

# ==========================================
# PART 2: REMAINING 6 CAREER ROLES
# ==========================================

    # ======================================
    # 7. DATA SCIENTIST
    # ======================================

ROLE_ROADMAPS.update({

    "Data Scientist": {

        "Data Science": [
            make_plan(
                "Statistics and Mathematics for Data Science",
                [
                    "Learn descriptive statistics.",
                    "Understand probability distributions.",
                    "Study correlation and hypothesis testing.",
                    "Practise interpreting statistical results."
                ],
                "Khan Academy - Statistics and Probability",
                "Analyse a real-world dataset and write a statistical report.",
                "Beginner",
                [
                    "Mean, median and mode",
                    "Variance and standard deviation",
                    "Probability",
                    "Correlation",
                    "Hypothesis testing"
                ],
                [
                    "Calculate descriptive statistics.",
                    "Explore relationships between variables."
                ],
                [
                    "Explain standard deviation.",
                    "What is correlation?"
                ]
            ),
            make_plan(
                "Exploratory Data Analysis",
                [
                    "Learn data cleaning techniques.",
                    "Identify missing and duplicate values.",
                    "Explore patterns and outliers.",
                    "Create meaningful visualisations."
                ],
                "Pandas and Matplotlib Documentation",
                "Perform exploratory data analysis on a public dataset.",
                "Intermediate",
                [
                    "Data cleaning",
                    "Missing values",
                    "Outlier detection",
                    "Exploratory analysis",
                    "Data visualisation"
                ],
                [
                    "Analyse a Kaggle dataset.",
                    "Create at least five meaningful charts."
                ],
                [
                    "What is EDA?",
                    "Why is data cleaning important?"
                ]
            ),
            make_plan(
                "Predictive Modelling",
                [
                    "Learn regression and classification.",
                    "Understand feature engineering.",
                    "Train and compare ML models.",
                    "Evaluate model performance."
                ],
                "Scikit-learn Official Documentation",
                "Build a customer churn prediction model.",
                "Advanced",
                [
                    "Regression",
                    "Classification",
                    "Feature engineering",
                    "Model evaluation",
                    "Cross-validation"
                ],
                [
                    "Train two different ML models.",
                    "Compare their evaluation metrics."
                ],
                [
                    "Explain cross-validation.",
                    "Compare precision and recall."
                ]
            )
        ],

        "Python": [
            make_plan(
                "Python for Data Science",
                [
                    "Learn Python fundamentals.",
                    "Practise NumPy arrays.",
                    "Use Pandas for data manipulation.",
                    "Create charts using Matplotlib."
                ],
                "Python, NumPy and Pandas Documentation",
                "Build a Python data analysis portfolio project.",
                "Beginner",
                [
                    "Python basics",
                    "NumPy",
                    "Pandas",
                    "DataFrames",
                    "Matplotlib"
                ],
                [
                    "Clean a CSV dataset.",
                    "Generate charts from the dataset."
                ],
                [
                    "What is a DataFrame?",
                    "Explain NumPy arrays."
                ]
            )
        ],

        "Machine Learning": [
            make_plan(
                "Machine Learning for Data Science",
                [
                    "Understand supervised learning.",
                    "Learn unsupervised learning.",
                    "Practise clustering algorithms.",
                    "Evaluate predictive models."
                ],
                "Google Machine Learning Crash Course",
                "Build a customer segmentation or prediction project.",
                "Intermediate",
                [
                    "Linear regression",
                    "Logistic regression",
                    "Decision trees",
                    "K-means clustering",
                    "Model evaluation"
                ],
                [
                    "Train a classification model.",
                    "Perform customer segmentation."
                ],
                [
                    "Explain clustering.",
                    "Differentiate classification and regression."
                ]
            )
        ]
    },


    # ======================================
    # 8. DATA ANALYST
    # ======================================

    "Data Analyst": {

        "Data Analytics": [
            make_plan(
                "Data Analysis Fundamentals",
                [
                    "Understand the data analysis process.",
                    "Learn data collection and cleaning.",
                    "Understand descriptive statistics.",
                    "Interpret business data."
                ],
                "Microsoft Learn - Data Analytics",
                "Analyse a college student performance dataset.",
                "Beginner",
                [
                    "Data analysis lifecycle",
                    "Data collection",
                    "Data cleaning",
                    "Descriptive statistics",
                    "Business insights"
                ],
                [
                    "Clean a sample dataset.",
                    "Prepare a short analysis report."
                ],
                [
                    "What is data analysis?",
                    "Why is data cleaning necessary?"
                ]
            ),
            make_plan(
                "Data Visualisation and Dashboards",
                [
                    "Learn chart selection.",
                    "Understand dashboard design.",
                    "Practise Power BI or Tableau.",
                    "Communicate insights using visualisations."
                ],
                "Microsoft Learn - Power BI",
                "Create an interactive sales performance dashboard.",
                "Intermediate",
                [
                    "Charts and graphs",
                    "Dashboard design",
                    "Power BI",
                    "Data storytelling",
                    "KPI analysis"
                ],
                [
                    "Create a dashboard using a public dataset.",
                    "Present three findings from the data."
                ],
                [
                    "Explain the purpose of a dashboard.",
                    "When should a bar chart be used?"
                ]
            ),
            make_plan(
                "Business Intelligence and Reporting",
                [
                    "Understand business KPIs.",
                    "Learn trend and comparative analysis.",
                    "Build interactive reports.",
                    "Present data-driven recommendations."
                ],
                "Microsoft Power BI Learning Resources",
                "Build an executive business intelligence dashboard.",
                "Advanced",
                [
                    "Business KPIs",
                    "Trend analysis",
                    "DAX fundamentals",
                    "Interactive reports",
                    "Data storytelling"
                ],
                [
                    "Create KPI cards.",
                    "Prepare a business insights presentation."
                ],
                [
                    "What is a KPI?",
                    "Explain the purpose of DAX."
                ]
            )
        ],

        "SQL": [
            make_plan(
                "SQL Fundamentals",
                [
                    "Learn SELECT and WHERE.",
                    "Practise INSERT, UPDATE and DELETE.",
                    "Understand sorting and grouping.",
                    "Learn aggregate functions."
                ],
                "SQLBolt Interactive Lessons",
                "Create a student records database and analyse it.",
                "Beginner",
                [
                    "SQL commands",
                    "Filtering",
                    "ORDER BY",
                    "GROUP BY",
                    "Aggregate functions"
                ],
                [
                    "Write 20 SQL queries.",
                    "Practise COUNT, SUM and AVG."
                ],
                [
                    "Explain GROUP BY.",
                    "Write a query using WHERE."
                ]
            ),
            make_plan(
                "Advanced SQL for Analytics",
                [
                    "Learn inner and outer joins.",
                    "Practise subqueries.",
                    "Understand common table expressions.",
                    "Learn window functions."
                ],
                "Mode SQL Tutorial and PostgreSQL Documentation",
                "Create an SQL-based business sales analysis report.",
                "Advanced",
                [
                    "SQL joins",
                    "Subqueries",
                    "CTEs",
                    "Window functions",
                    "Data aggregation"
                ],
                [
                    "Solve 15 advanced SQL problems.",
                    "Analyse sales data using window functions."
                ],
                [
                    "Compare INNER JOIN and LEFT JOIN.",
                    "What is a window function?"
                ]
            )
        ],

        "Python": [
            make_plan(
                "Python for Data Analytics",
                [
                    "Learn Python basics.",
                    "Use Pandas for data cleaning.",
                    "Practise NumPy operations.",
                    "Visualise data using Matplotlib."
                ],
                "Pandas Official Documentation",
                "Automate a monthly expenses analysis report.",
                "Intermediate",
                [
                    "Python",
                    "Pandas",
                    "NumPy",
                    "Matplotlib",
                    "Data automation"
                ],
                [
                    "Analyse a CSV file.",
                    "Generate a summary report using Python."
                ],
                [
                    "Explain data filtering in Pandas.",
                    "How do you handle missing values?"
                ]
            )
        ]
    },


    # ======================================
    # 9. CLOUD ENGINEER
    # ======================================

    "Cloud Engineer": {

        "Cloud Computing": [
            make_plan(
                "Cloud Computing Fundamentals",
                [
                    "Understand cloud computing.",
                    "Learn IaaS, PaaS and SaaS.",
                    "Understand public, private and hybrid clouds.",
                    "Explore AWS, Azure and Google Cloud."
                ],
                "AWS Skill Builder - Cloud Practitioner Essentials",
                "Create a basic cloud architecture diagram.",
                "Beginner",
                [
                    "Cloud computing concepts",
                    "Service models",
                    "Deployment models",
                    "Cloud providers",
                    "Virtualisation"
                ],
                [
                    "Compare AWS, Azure and GCP.",
                    "Identify suitable cloud services for an application."
                ],
                [
                    "Explain IaaS, PaaS and SaaS.",
                    "Differentiate public and private cloud."
                ]
            ),
            make_plan(
                "Cloud Infrastructure and Services",
                [
                    "Learn virtual machine management.",
                    "Understand cloud storage.",
                    "Explore managed databases.",
                    "Practise cloud networking."
                ],
                "AWS Skill Builder or Microsoft Learn Azure Fundamentals",
                "Deploy a simple website using a cloud virtual machine.",
                "Intermediate",
                [
                    "Virtual machines",
                    "Object storage",
                    "Cloud databases",
                    "Virtual networks",
                    "Load balancing"
                ],
                [
                    "Create a cloud storage resource.",
                    "Deploy a test application."
                ],
                [
                    "Explain virtual machines.",
                    "What is object storage?"
                ]
            ),
            make_plan(
                "Cloud Architecture and Reliability",
                [
                    "Understand high availability.",
                    "Learn scalability and elasticity.",
                    "Study backup and disaster recovery.",
                    "Understand monitoring and cost optimisation."
                ],
                "AWS Well-Architected Framework",
                "Design a highly available cloud application architecture.",
                "Advanced",
                [
                    "High availability",
                    "Scalability",
                    "Load balancing",
                    "Backup and recovery",
                    "Monitoring and cost management"
                ],
                [
                    "Design a multi-tier cloud architecture.",
                    "Create a backup and recovery plan."
                ],
                [
                    "Explain high availability.",
                    "Differentiate scalability and elasticity."
                ]
            )
        ],

        "Networking": [
            make_plan(
                "Computer Networking for Cloud",
                [
                    "Understand OSI and TCP/IP models.",
                    "Learn IP addressing and subnetting.",
                    "Study DNS, HTTP and HTTPS.",
                    "Understand routing and firewalls."
                ],
                "Cisco Networking Academy",
                "Design a network diagram for a cloud application.",
                "Beginner",
                [
                    "OSI model",
                    "TCP/IP",
                    "IP addressing",
                    "Subnetting",
                    "DNS and routing"
                ],
                [
                    "Practise subnetting questions.",
                    "Trace a network connection."
                ],
                [
                    "Explain DNS.",
                    "What is an IP address?"
                ]
            )
        ],

        "Linux": [
            make_plan(
                "Linux Administration",
                [
                    "Learn Linux commands.",
                    "Understand files and directories.",
                    "Practise user and permission management.",
                    "Learn process and service management."
                ],
                "Linux Foundation - Introduction to Linux",
                "Set up and administer a Linux virtual machine.",
                "Intermediate",
                [
                    "Linux filesystem",
                    "Shell commands",
                    "File permissions",
                    "User management",
                    "Processes and services"
                ],
                [
                    "Practise 20 Linux commands.",
                    "Create users and manage permissions."
                ],
                [
                    "Explain Linux file permissions.",
                    "What is a Linux process?"
                ]
            )
        ],

        "Cloud Security": [
            make_plan(
                "Cloud Security and Identity Management",
                [
                    "Understand shared responsibility.",
                    "Learn identity and access management.",
                    "Study encryption and key management.",
                    "Understand security monitoring."
                ],
                "AWS Security Learning Resources and Microsoft Learn",
                "Design secure access controls for a cloud application.",
                "Advanced",
                [
                    "Shared responsibility",
                    "IAM",
                    "Least privilege",
                    "Encryption",
                    "Security monitoring"
                ],
                [
                    "Create role-based access policies.",
                    "Review cloud security best practices."
                ],
                [
                    "Explain least privilege.",
                    "What is the shared responsibility model?"
                ]
            )
        ]
    },


    # ======================================
    # 10. DEVOPS ENGINEER
    # ======================================

    "DevOps Engineer": {

        "DevOps": [
            make_plan(
                "DevOps Fundamentals and Git",
                [
                    "Understand DevOps culture.",
                    "Learn Git commands.",
                    "Practise Git branching and merging.",
                    "Understand collaboration workflows."
                ],
                "Git Official Documentation and GitHub Skills",
                "Create a collaborative version-controlled project.",
                "Beginner",
                [
                    "DevOps principles",
                    "Git basics",
                    "Branches",
                    "Merge conflicts",
                    "GitHub workflows"
                ],
                [
                    "Create a GitHub repository.",
                    "Practise branching and merging."
                ],
                [
                    "Explain version control.",
                    "What is a Git branch?"
                ]
            ),
            make_plan(
                "CI/CD Pipeline Development",
                [
                    "Understand continuous integration.",
                    "Learn continuous delivery and deployment.",
                    "Explore GitHub Actions.",
                    "Automate testing and builds."
                ],
                "GitHub Actions Documentation",
                "Build a CI/CD pipeline for a Python application.",
                "Intermediate",
                [
                    "CI and CD concepts",
                    "Build automation",
                    "Automated testing",
                    "GitHub Actions",
                    "Deployment pipelines"
                ],
                [
                    "Create an automated workflow.",
                    "Run tests whenever code is pushed."
                ],
                [
                    "Differentiate CI and CD.",
                    "Explain the purpose of a pipeline."
                ]
            ),
            make_plan(
                "Infrastructure Automation and Monitoring",
                [
                    "Learn infrastructure as code.",
                    "Understand configuration management.",
                    "Explore monitoring and logging.",
                    "Learn deployment automation."
                ],
                "Terraform and Ansible Official Documentation",
                "Automate the deployment of a sample application.",
                "Advanced",
                [
                    "Infrastructure as code",
                    "Terraform",
                    "Ansible",
                    "Monitoring",
                    "Logging"
                ],
                [
                    "Create a basic Terraform configuration.",
                    "Monitor an application."
                ],
                [
                    "What is infrastructure as code?",
                    "Explain application monitoring."
                ]
            )
        ],

        "Linux": [
            make_plan(
                "Linux and Shell Scripting",
                [
                    "Learn Linux commands.",
                    "Understand file permissions.",
                    "Practise shell scripting.",
                    "Manage processes and services."
                ],
                "Linux Foundation - Introduction to Linux",
                "Create a shell script for automated system backups.",
                "Beginner",
                [
                    "Linux commands",
                    "File permissions",
                    "Bash scripting",
                    "Processes",
                    "System services"
                ],
                [
                    "Write five Bash scripts.",
                    "Automate a file backup."
                ],
                [
                    "Explain chmod.",
                    "What is shell scripting?"
                ]
            )
        ],

        "Cloud Computing": [
            make_plan(
                "Cloud Platforms for DevOps",
                [
                    "Understand cloud infrastructure.",
                    "Learn virtual machines and storage.",
                    "Explore cloud networking.",
                    "Deploy an application on a cloud platform."
                ],
                "AWS Skill Builder or Microsoft Learn",
                "Deploy a web application on a cloud platform.",
                "Intermediate",
                [
                    "Cloud fundamentals",
                    "Compute services",
                    "Storage services",
                    "Cloud networking",
                    "Cloud deployment"
                ],
                [
                    "Launch a virtual machine.",
                    "Deploy a simple web application."
                ],
                [
                    "Explain cloud deployment.",
                    "What is a virtual machine?"
                ]
            )
        ],

        "Containerization": [
            make_plan(
                "Docker and Kubernetes",
                [
                    "Understand containers.",
                    "Learn Docker images and containers.",
                    "Create Dockerfiles.",
                    "Understand Kubernetes fundamentals."
                ],
                "Docker and Kubernetes Official Documentation",
                "Containerise and deploy a sample web application.",
                "Advanced",
                [
                    "Containers",
                    "Docker images",
                    "Dockerfiles",
                    "Docker Compose",
                    "Kubernetes basics"
                ],
                [
                    "Build and run a Docker image.",
                    "Deploy a containerised application."
                ],
                [
                    "Differentiate an image and container.",
                    "What is Kubernetes?"
                ]
            )
        ]
    }

})

# End of Part 2
# Part 3 will add roles 11 and 12 and roadmap generation.

# ==========================================
# PART 3: FINAL 2 ROLES + ROADMAP GENERATOR
# ==========================================

ROLE_ROADMAPS.update({

    # ======================================
    # 11. CYBERSECURITY ANALYST
    # ======================================

    "Cybersecurity Analyst": {

        "Cybersecurity": [
            make_plan(
                "Cybersecurity Fundamentals",
                [
                    "Understand cybersecurity concepts.",
                    "Learn confidentiality, integrity and availability.",
                    "Study common cyber threats.",
                    "Understand security controls."
                ],
                "Cisco Networking Academy - Introduction to Cybersecurity",
                "Prepare a cybersecurity awareness and risk assessment report.",
                "Beginner",
                [
                    "CIA triad",
                    "Malware and phishing",
                    "Social engineering",
                    "Security controls",
                    "Risk management"
                ],
                [
                    "Identify common phishing indicators.",
                    "Prepare a list of security best practices."
                ],
                [
                    "Explain the CIA triad.",
                    "Differentiate malware and phishing."
                ]
            ),
            make_plan(
                "Threat and Vulnerability Analysis",
                [
                    "Understand vulnerabilities and threats.",
                    "Learn vulnerability assessment concepts.",
                    "Explore security logs.",
                    "Understand basic incident identification."
                ],
                "OWASP and NIST Cybersecurity Resources",
                "Prepare a vulnerability assessment report for a sample system.",
                "Intermediate",
                [
                    "Threats and vulnerabilities",
                    "Risk assessment",
                    "Security logs",
                    "Vulnerability management",
                    "Security reporting"
                ],
                [
                    "Review sample security logs.",
                    "Create a risk assessment table."
                ],
                [
                    "Differentiate a threat and vulnerability.",
                    "What is risk assessment?"
                ]
            ),
            make_plan(
                "Security Monitoring and Incident Response",
                [
                    "Understand security monitoring.",
                    "Learn SIEM fundamentals.",
                    "Study incident response stages.",
                    "Understand digital evidence handling."
                ],
                "Microsoft Learn Security Resources",
                "Create a simulated security incident response report.",
                "Advanced",
                [
                    "SIEM",
                    "Log analysis",
                    "Incident response",
                    "Threat detection",
                    "Digital forensics fundamentals"
                ],
                [
                    "Analyse sample security event logs.",
                    "Prepare an incident response checklist."
                ],
                [
                    "What is SIEM?",
                    "Explain the incident response process."
                ]
            )
        ],

        "Networking": [
            make_plan(
                "Network Security Fundamentals",
                [
                    "Understand TCP/IP and network protocols.",
                    "Learn firewalls and network segmentation.",
                    "Study secure communication.",
                    "Understand network attack indicators."
                ],
                "Cisco Networking Academy",
                "Design a secure network for a small organisation.",
                "Beginner",
                [
                    "TCP/IP",
                    "Common ports",
                    "Firewalls",
                    "Network segmentation",
                    "Secure protocols"
                ],
                [
                    "Identify common network ports.",
                    "Draw a secure network diagram."
                ],
                [
                    "What is a firewall?",
                    "Why is network segmentation useful?"
                ]
            )
        ],

        "Linux": [
            make_plan(
                "Linux for Security Analysis",
                [
                    "Learn essential Linux commands.",
                    "Understand users and permissions.",
                    "Explore system logs.",
                    "Learn basic process monitoring."
                ],
                "Linux Foundation - Introduction to Linux",
                "Create a Linux system monitoring and security checklist.",
                "Intermediate",
                [
                    "Linux commands",
                    "File permissions",
                    "User management",
                    "System logs",
                    "Process monitoring"
                ],
                [
                    "Practise Linux log inspection.",
                    "Review file permissions."
                ],
                [
                    "Explain Linux permissions.",
                    "Where are Linux system logs stored?"
                ]
            )
        ],

        "Security Analysis": [
            make_plan(
                "Security Tools and Ethical Practice",
                [
                    "Understand ethical security testing.",
                    "Learn basic security assessment tools.",
                    "Explore controlled security labs.",
                    "Practise documenting findings."
                ],
                "OWASP Web Security Testing Guide and TryHackMe Learning Paths",
                "Complete a legal beginner security lab and document the findings.",
                "Advanced",
                [
                    "Ethical testing",
                    "Security assessment",
                    "Web security basics",
                    "Security tools",
                    "Documentation"
                ],
                [
                    "Complete an authorised practice lab.",
                    "Write a security findings report."
                ],
                [
                    "Why is permission required for security testing?",
                    "What should a security report contain?"
                ]
            )
        ]
    },


    # ======================================
    # 12. AUTOMATION TEST ENGINEER
    # ======================================

    "Automation Test Engineer": {

        "Testing Fundamentals": [
            make_plan(
                "Software Testing Fundamentals",
                [
                    "Understand software testing concepts.",
                    "Learn manual testing fundamentals.",
                    "Study functional and non-functional testing.",
                    "Prepare test cases and test scenarios."
                ],
                "ISTQB Foundation Level Learning Resources",
                "Prepare test cases for a student registration application.",
                "Beginner",
                [
                    "Testing fundamentals",
                    "Testing levels",
                    "Testing types",
                    "Test scenarios",
                    "Test cases"
                ],
                [
                    "Write 15 test cases.",
                    "Identify positive and negative test scenarios."
                ],
                [
                    "Differentiate verification and validation.",
                    "Explain functional testing."
                ]
            ),
            make_plan(
                "Test Planning and Defect Management",
                [
                    "Understand test planning.",
                    "Learn bug reporting.",
                    "Study severity and priority.",
                    "Understand regression and smoke testing."
                ],
                "ISTQB Foundation Level Resources",
                "Create a test plan and defect report for a sample application.",
                "Intermediate",
                [
                    "Test planning",
                    "Defect lifecycle",
                    "Severity and priority",
                    "Regression testing",
                    "Smoke testing"
                ],
                [
                    "Prepare a sample bug report.",
                    "Create a regression test checklist."
                ],
                [
                    "Differentiate severity and priority.",
                    "What is regression testing?"
                ]
            )
        ],

        "Software Testing": [
            make_plan(
                "Test Automation Fundamentals",
                [
                    "Understand automation testing.",
                    "Learn Selenium or Playwright.",
                    "Understand browser automation.",
                    "Practise locating and interacting with web elements."
                ],
                "Selenium and Playwright Official Documentation",
                "Automate login and registration tests for a sample website.",
                "Intermediate",
                [
                    "Automation testing",
                    "Selenium or Playwright",
                    "Locators",
                    "Browser automation",
                    "Assertions"
                ],
                [
                    "Automate five browser test cases.",
                    "Test form validation."
                ],
                [
                    "Differentiate manual and automation testing.",
                    "What is an element locator?"
                ]
            )
        ],

        "Python": [
            make_plan(
                "Python for Test Automation",
                [
                    "Learn Python fundamentals.",
                    "Understand functions and collections.",
                    "Practise exception handling.",
                    "Write reusable test scripts."
                ],
                "Python Official Tutorial and pytest Documentation",
                "Create an automated test suite using Python.",
                "Beginner",
                [
                    "Python basics",
                    "Functions",
                    "Collections",
                    "Exception handling",
                    "pytest"
                ],
                [
                    "Write Python test scripts.",
                    "Create reusable test functions."
                ],
                [
                    "Explain assertions.",
                    "What is pytest?"
                ]
            )
        ],

        "Automation Testing": [
            make_plan(
                "API Testing and Test Frameworks",
                [
                    "Understand REST APIs.",
                    "Learn API testing using Postman.",
                    "Understand HTTP status codes.",
                    "Explore automated API testing."
                ],
                "Postman Learning Center",
                "Create an API testing collection for a sample application.",
                "Advanced",
                [
                    "REST APIs",
                    "HTTP methods",
                    "Status codes",
                    "Postman",
                    "Automated API tests"
                ],
                [
                    "Test GET and POST requests.",
                    "Validate API responses."
                ],
                [
                    "Explain HTTP status codes.",
                    "What is API testing?"
                ]
            ),
            make_plan(
                "Continuous Testing and Reporting",
                [
                    "Understand test automation in CI/CD.",
                    "Learn test execution reports.",
                    "Understand test data management.",
                    "Explore automated regression testing."
                ],
                "GitHub Actions and pytest Documentation",
                "Build an automated testing pipeline for a web application.",
                "Advanced",
                [
                    "CI/CD",
                    "Automated regression",
                    "Test reporting",
                    "Test data",
                    "Pipeline integration"
                ],
                [
                    "Run automated tests through GitHub Actions.",
                    "Generate a test report."
                ],
                [
                    "Explain continuous testing.",
                    "Why are test reports important?"
                ]
            )
        ],

        "Problem Solving": [
            make_plan(
                "Logical Thinking for Test Engineers",
                [
                    "Learn basic programming logic.",
                    "Practise condition-based problems.",
                    "Understand boundary value analysis.",
                    "Identify edge cases."
                ],
                "HackerRank and ISTQB Learning Resources",
                "Create a test scenario collection for a registration form.",
                "Intermediate",
                [
                    "Programming logic",
                    "Boundary value analysis",
                    "Equivalence partitioning",
                    "Edge cases",
                    "Test design"
                ],
                [
                    "Write test cases for invalid inputs.",
                    "Identify boundary conditions."
                ],
                [
                    "What is boundary value analysis?",
                    "Explain equivalence partitioning."
                ]
            )
        ]
    }

})


# ==========================================
# ROADMAP GENERATION AND PERSONALIZATION
# ==========================================

def generate_roadmap(target_role, skill_analysis):

    """
    Generate a complete career roadmap.

    Assessment scores influence learning priority.
    All roadmap topics remain available regardless
    of the student's assessment percentage.
    """

    if target_role not in ROLE_ROADMAPS:
        raise ValueError(
            f"Roadmap not available for role: {target_role}"
        )

    role_plan = ROLE_ROADMAPS[target_role]

    skill_analysis = skill_analysis or {}

    strengths = skill_analysis.get("strengths", [])
    improvement_areas = skill_analysis.get(
        "improvement_areas", []
    )

    # Convert assessment results into a category-score dictionary.
    category_scores = {}

    for item in strengths + improvement_areas:

        if isinstance(item, dict):

            category = item.get("category")

            score = item.get(
                "score",
                item.get("percentage")
            )

            if category is not None and score is not None:
                try:
                    category_scores[category] = float(score)
                except (TypeError, ValueError):
                    pass

    roadmap = []

    for category, plans in role_plan.items():

        score = category_scores.get(category)

        # Prioritise topics based on measured scores.
        if score is None:
            priority = "Next"
            displayed_score = None

        elif score < 70:
            priority = "High"
            displayed_score = round(score, 1)

        else:
            priority = "Maintain"
            displayed_score = round(score, 1)

        roadmap.append({

            "category": category,

            "priority": priority,

            "score": displayed_score,

            "required": 70,

            "learning_plan": plans

        })

    return roadmap


# ==========================================
# ROADMAP VALIDATION
# ==========================================

def validate_roadmaps():

    """Check that all 12 career roles have valid learning plans."""

    expected_roles = [
        "Software Developer",
        "Python Developer",
        "Java Developer",
        "Full Stack Developer",
        "AI Engineer",
        "Machine Learning Engineer",
        "Data Scientist",
        "Data Analyst",
        "Cloud Engineer",
        "DevOps Engineer",
        "Cybersecurity Analyst",
        "Automation Test Engineer"
    ]

    for role in expected_roles:

        if role not in ROLE_ROADMAPS:
            raise ValueError(
                f"Missing roadmap for {role}"
            )

        if not ROLE_ROADMAPS[role]:
            raise ValueError(
                f"No learning categories found for {role}"
            )

        for category, plans in ROLE_ROADMAPS[role].items():

            if not plans:
                raise ValueError(
                    f"No learning plans for {role}: {category}"
                )

            for plan in plans:

                required_keys = [
                    "topic",
                    "tasks",
                    "resource",
                    "project",
                    "level",
                    "subtopics",
                    "practice",
                    "assessment"
                ]

                for key in required_keys:

                    if key not in plan:
                        raise ValueError(
                            f"Missing {key} in {role}: {category}"
                        )

    return True


# Validate all roadmaps when this module is imported.
validate_roadmaps()

# ==========================================
# END OF PREPWISE AI ROADMAP ENGINE
# ==========================================
