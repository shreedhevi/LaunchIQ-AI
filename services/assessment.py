
# ============================================
# PREPWISE AI - ROLE BASED ASSESSMENT
# ============================================

ROLE_OPTIONS = [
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


def make_question(category, topic, level, question,
                  options, answer, explanation):
    return {
        "category": category,
        "topic": topic,
        "level": level,
        "question": question,
        "options": options,
        "answer": answer,
        "explanation": explanation
    }


# ============================================
# COMMON PLACEMENT QUESTIONS
# 5 Aptitude + 3 Reasoning + 2 Verbal
# ============================================

COMMON_QUESTIONS = [

    make_question(
        "Quantitative Aptitude", "Percentages", "Basic",
        "What is 25% of 200?",
        ["25", "40", "50", "75"],
        "50", "25/100 × 200 = 50."
    ),

    make_question(
        "Quantitative Aptitude", "Averages", "Basic",
        "Find the average of 10, 20 and 30.",
        ["15", "20", "25", "30"],
        "20", "(10 + 20 + 30) / 3 = 20."
    ),

    make_question(
        "Quantitative Aptitude", "Profit and Loss", "Intermediate",
        "An item costs ₹400 and is sold for ₹500. What is the profit percentage?",
        ["10%", "20%", "25%", "30%"],
        "25%", "Profit = 100. Profit percentage = 100/400 × 100."
    ),

    make_question(
        "Quantitative Aptitude", "Speed and Distance", "Intermediate",
        "A vehicle travels 120 km in 2 hours. Find its speed.",
        ["40 km/h", "50 km/h", "60 km/h", "80 km/h"],
        "60 km/h", "Speed = Distance / Time = 120 / 2."
    ),

    make_question(
        "Quantitative Aptitude", "Probability", "Advanced",
        "What is the probability of getting a head when tossing a fair coin?",
        ["0", "1/4", "1/2", "1"],
        "1/2", "There are two equally likely outcomes."
    ),

    make_question(
        "Logical Reasoning", "Number Series", "Basic",
        "Find the next number: 2, 4, 6, 8, __.",
        ["9", "10", "12", "14"],
        "10", "Each number increases by 2."
    ),

    make_question(
        "Logical Reasoning", "Number Series", "Intermediate",
        "Find the next number: 3, 9, 27, 81, __.",
        ["162", "189", "243", "324"],
        "243", "Each number is multiplied by 3."
    ),

    make_question(
        "Logical Reasoning", "Direction", "Advanced",
        "A person walks 5 km north and then 5 km south. Where is the person now?",
        ["5 km north", "5 km south", "Starting point", "10 km east"],
        "Starting point", "The two movements cancel each other."
    ),

    make_question(
        "Verbal Ability", "Grammar", "Basic",
        "Choose the grammatically correct sentence.",
        [
            "She go to college.",
            "She goes to college.",
            "She going college.",
            "She gone to college."
        ],
        "She goes to college.",
        "With she, the simple present verb takes -s."
    ),

    make_question(
        "Verbal Ability", "Vocabulary", "Intermediate",
        "Choose the synonym of 'Accurate'.",
        ["Wrong", "Correct", "Unclear", "Doubtful"],
        "Correct", "Accurate means correct or precise."
    )
]
# ============================================
# ROLE-SPECIFIC TECHNICAL QUESTION BANK
# 20 questions for each career role
# ============================================

def build_questions(category, entries):
    questions = []

    for topic, level, question, options, answer, explanation in entries:
        questions.append(
            make_question(
                category,
                topic,
                level,
                question,
                options,
                answer,
                explanation
            )
        )

    return questions


ROLE_QUESTION_BANK = {

    # 1. SOFTWARE DEVELOPER
    "Software Developer": build_questions("Software Development", [
        ("Programming", "Basic", "Which of these is a programming language?",
         ["HTML", "Python", "CSS", "XML"], "Python", "Python is a general-purpose programming language."),
        ("OOP", "Basic", "What does OOP stand for?",
         ["Object Oriented Programming", "Open Operating Process", "Object Order Program", "Output Oriented Programming"],
         "Object Oriented Programming", "OOP organizes programs using objects and classes."),
        ("Data Structures", "Basic", "Which data structure follows FIFO?",
         ["Stack", "Queue", "Tree", "Graph"], "Queue", "FIFO means First In, First Out."),
        ("Algorithms", "Basic", "Which algorithm is used to find an item in sorted data?",
         ["Binary Search", "Linear Search", "Bubble Sort", "DFS"], "Binary Search", "Binary search repeatedly divides the search range."),
        ("Database", "Basic", "Which language is used to query relational databases?",
         ["HTML", "SQL", "CSS", "XML"], "SQL", "SQL is used to manage relational databases."),
        ("OOP", "Intermediate", "Which concept allows one class to use another class's properties?",
         ["Inheritance", "Compilation", "Iteration", "Sorting"], "Inheritance", "Inheritance allows a class to reuse another class's features."),
        ("OOP", "Intermediate", "What is encapsulation?",
         ["Wrapping data and methods together", "Deleting data", "Sorting objects", "Running loops"],
         "Wrapping data and methods together", "Encapsulation bundles data and related methods."),
        ("Algorithms", "Intermediate", "What is the average time complexity of binary search?",
         ["O(n)", "O(log n)", "O(n²)", "O(1)"], "O(log n)", "The search space is halved at each step."),
        ("Testing", "Intermediate", "What is unit testing?",
         ["Testing individual components", "Testing the entire company", "Checking network speed", "Designing a database"],
         "Testing individual components", "Unit tests check small parts of a program."),
        ("Software Engineering", "Intermediate", "What is debugging?",
         ["Finding and fixing errors", "Writing documentation", "Creating designs", "Installing software"],
         "Finding and fixing errors", "Debugging identifies and corrects program errors."),
        ("Algorithms", "Advanced", "Which data structure is commonly used in BFS?",
         ["Queue", "Stack", "Array only", "Hash table"], "Queue", "BFS uses a queue to explore level by level."),
        ("Data Structures", "Advanced", "Which data structure is suitable for priority-based processing?",
         ["Priority Queue", "Simple Stack", "Linked List only", "String"], "Priority Queue", "A priority queue processes elements according to priority."),
        ("Algorithms", "Advanced", "What is the worst-case time complexity of merge sort?",
         ["O(n)", "O(log n)", "O(n log n)", "O(n²)"], "O(n log n)", "Merge sort divides and merges the data."),
        ("Database", "Advanced", "What is database normalization mainly used for?",
         ["Reducing data redundancy", "Increasing duplicate data", "Removing all tables", "Encrypting passwords"],
         "Reducing data redundancy", "Normalization organizes data to reduce duplication."),
        ("Software Engineering", "Advanced", "What is version control used for?",
         ["Tracking code changes", "Increasing screen brightness", "Managing hardware", "Creating passwords"],
         "Tracking code changes", "Version control records and manages code changes."),
        ("OOP", "Advanced", "What is polymorphism?",
         ["One interface with different implementations", "Deleting objects", "Storing files", "Repeating loops"],
         "One interface with different implementations", "Polymorphism allows different behaviors through a common interface."),
        ("Operating Systems", "Intermediate", "What is a process?",
         ["A program in execution", "A database table", "A programming language", "A network cable"],
         "A program in execution", "A process is an executing program."),
        ("Networking", "Basic", "What does HTTP stand for?",
         ["HyperText Transfer Protocol", "High Transfer Text Program", "Host Transfer Tool Process", "Hyperlink Test Protocol"],
         "HyperText Transfer Protocol", "HTTP is used for communication on the web."),
        ("Software Engineering", "Intermediate", "Why is documentation important?",
         ["It explains how software works", "It deletes bugs automatically", "It replaces testing", "It increases memory"],
         "It explains how software works", "Documentation helps developers understand and maintain software."),
        ("Algorithms", "Advanced", "Which technique solves a problem by breaking it into smaller subproblems?",
         ["Divide and Conquer", "Random Guessing", "Linear Scanning", "Manual Testing"],
         "Divide and Conquer", "Divide and conquer breaks a problem into smaller parts.")
    ]),

    # 2. PYTHON DEVELOPER
    "Python Developer": build_questions("Python", [
        ("Python Basics", "Basic", "Which symbol is used for comments in Python?",
         ["//", "#", "/*", "--"], "#", "Python single-line comments begin with #."),
        ("Data Types", "Basic", "Which data type stores True or False?",
         ["int", "str", "bool", "list"], "bool", "Boolean values are True and False."),
        ("Collections", "Basic", "Which collection is ordered and changeable?",
         ["Tuple", "List", "Set", "Frozen set"], "List", "Lists are ordered and mutable."),
        ("Functions", "Basic", "Which keyword defines a function?",
         ["func", "define", "def", "function"], "def", "Python functions are defined using def."),
        ("Strings", "Basic", "Which method converts text to uppercase?",
         ["upper()", "lower()", "split()", "strip()"], "upper()", "upper() converts letters to uppercase."),
        ("Collections", "Intermediate", "Which collection does not allow duplicate values?",
         ["List", "Tuple", "Set", "String"], "Set", "A set stores unique elements."),
        ("Functions", "Intermediate", "What does return do in a function?",
         ["Sends a value back", "Prints a file", "Creates a loop", "Imports a module"],
         "Sends a value back", "return gives a result to the function caller."),
        ("OOP", "Intermediate", "Which method is called when an object is created?",
         ["start()", "__init__()", "main()", "create()"], "__init__()", "__init__ is the initializer method."),
        ("Exceptions", "Intermediate", "Which block handles exceptions?",
         ["try-except", "if-else", "for-while", "class-object"], "try-except", "try-except handles runtime errors."),
        ("Modules", "Intermediate", "Which keyword is used to include a module?",
         ["include", "using", "import", "load"], "import", "import makes a module available."),
        ("Decorators", "Advanced", "What does a decorator do?",
         ["Modifies or extends function behavior", "Deletes a function", "Creates a database", "Stops a program"],
         "Modifies or extends function behavior", "Decorators wrap functions to add behavior."),
        ("Generators", "Advanced", "Which keyword produces values from a generator?",
         ["return", "yield", "break", "pass"], "yield", "yield produces values lazily."),
        ("Comprehensions", "Intermediate", "What is a list comprehension?",
         ["A concise way to create lists", "A database query", "A class constructor", "A file format"],
         "A concise way to create lists", "List comprehensions build lists in a compact form."),
        ("File Handling", "Intermediate", "Which mode opens a file for reading?",
         ["w", "a", "r", "x"], "r", "The r mode opens a file for reading."),
        ("Libraries", "Basic", "Which library is commonly used for numerical arrays?",
         ["NumPy", "Flask", "Django", "Tkinter"], "NumPy", "NumPy provides numerical array operations."),
        ("Libraries", "Intermediate", "Which library is commonly used for data analysis?",
         ["Pandas", "Turtle", "Pygame", "Requests"], "Pandas", "Pandas provides data structures and analysis tools."),
        ("OOP", "Advanced", "What is method overriding?",
         ["Redefining a parent method in a child class", "Deleting a method", "Calling a loop", "Importing a package"],
         "Redefining a parent method in a child class", "A child class provides its own version of an inherited method."),
        ("Python Basics", "Advanced", "What is the Global Interpreter Lock in CPython?",
         ["A mechanism controlling execution of Python bytecode threads", "A database lock", "A file permission", "A sorting method"],
         "A mechanism controlling execution of Python bytecode threads", "The GIL affects thread execution in standard CPython."),
        ("File Handling", "Intermediate", "What does the with statement help manage?",
         ["Resources such as files", "Only loops", "Only variables", "Network addresses"],
         "Resources such as files", "with helps manage resources and cleanup."),
        ("Testing", "Advanced", "Which library is included with Python for unit testing?",
         ["unittest", "NumPy", "Pandas", "Matplotlib"], "unittest", "unittest is Python's built-in testing framework.")
    ]),

    # 3. JAVA DEVELOPER
    "Java Developer": build_questions("Java", [
        ("Java Basics", "Basic", "Which keyword is used to create a class?",
         ["class", "struct", "define", "object"], "class", "Java classes are declared using class."),
        ("Java Basics", "Basic", "Which method is the common entry point of a Java application?",
         ["start()", "main()", "run()", "init()"], "main()", "The main method is the standard application entry point."),
        ("Data Types", "Basic", "Which is a primitive data type in Java?",
         ["String", "Integer", "int", "ArrayList"], "int", "int is a Java primitive type."),
        ("OOP", "Basic", "Which keyword creates an object?",
         ["new", "make", "create", "object"], "new", "new creates an object."),
        ("Strings", "Basic", "Which method compares String contents?",
         ["equals()", "compare()", "same()", "matchValue()"], "equals()", "equals() compares String contents."),
        ("OOP", "Intermediate", "Which keyword inherits a class?",
         ["implements", "extends", "inherits", "superclass"], "extends", "extends is used for class inheritance."),
        ("OOP", "Intermediate", "Which keyword refers to the current object?",
         ["this", "self", "current", "that"], "this", "this refers to the current object."),
        ("Exceptions", "Intermediate", "Which block is used to handle exceptions?",
         ["catch", "throw", "final", "static"], "catch", "catch handles an exception."),
        ("Collections", "Intermediate", "Which collection stores key-value pairs?",
         ["ArrayList", "HashMap", "HashSet", "LinkedList"], "HashMap", "HashMap stores key-value mappings."),
        ("OOP", "Intermediate", "What is method overloading?",
         ["Same method name with different parameters", "Deleting methods", "Changing class names", "Using only static methods"],
         "Same method name with different parameters", "Overloaded methods have different parameter lists."),
        ("Collections", "Advanced", "Which collection does not allow duplicate elements?",
         ["ArrayList", "HashSet", "Vector", "LinkedList"], "HashSet", "HashSet stores unique elements."),
        ("Java Basics", "Advanced", "What is bytecode?",
         ["Intermediate code executed by the JVM", "HTML source", "Database records", "Machine hardware"],
         "Intermediate code executed by the JVM", "Java source is compiled into bytecode."),
        ("JVM", "Intermediate", "What does JVM stand for?",
         ["Java Virtual Machine", "Java Variable Method", "Joint Virtual Memory", "Java Verified Module"],
         "Java Virtual Machine", "The JVM runs Java bytecode."),
        ("OOP", "Advanced", "Which feature allows a class to implement multiple interfaces?",
         ["Multiple interface implementation", "Multiple class inheritance", "Method deletion", "Constructor chaining"],
         "Multiple interface implementation", "Java classes can implement multiple interfaces."),
        ("Threads", "Intermediate", "What is multithreading?",
         ["Executing multiple threads concurrently", "Running only one method", "Creating many classes", "Sorting arrays"],
         "Executing multiple threads concurrently", "Multithreading supports concurrent tasks."),
        ("JDBC", "Advanced", "What is JDBC used for?",
         ["Connecting Java applications to databases", "Designing web pages", "Drawing graphics", "Managing threads"],
         "Connecting Java applications to databases", "JDBC provides database connectivity."),
        ("Memory", "Advanced", "Which memory area stores objects in Java?",
         ["Heap", "Stack only", "Register", "Program counter"], "Heap", "Java objects are allocated on the heap."),
        ("OOP", "Advanced", "What is abstraction?",
         ["Hiding implementation details", "Showing every internal detail", "Deleting classes", "Copying variables"],
         "Hiding implementation details", "Abstraction exposes essential behavior while hiding implementation."),
        ("Exceptions", "Advanced", "Which keyword ensures code runs after try-catch?",
         ["finally", "final", "static", "super"], "finally", "finally normally executes after try-catch."),
        ("Collections", "Advanced", "Which interface is the root of the Java collection hierarchy?",
         ["Collection", "Map", "Iterator", "Stream"], "Collection", "Collection is the root interface for many collection types.")
    ]),

    # 4. FULL STACK DEVELOPER
    "Full Stack Developer": build_questions("Full Stack Development", [
        ("HTML", "Basic", "What does HTML stand for?",
         ["HyperText Markup Language", "HighText Machine Language", "Hyperlink Transfer Method", "Home Tool Markup Language"],
         "HyperText Markup Language", "HTML structures web pages."),
        ("CSS", "Basic", "What is CSS used for?",
         ["Styling web pages", "Storing databases", "Writing server logic", "Managing networks"],
         "Styling web pages", "CSS controls the presentation of web pages."),
        ("JavaScript", "Basic", "Which keyword declares a block-scoped variable?",
         ["var", "let", "define", "dim"], "let", "let declares a block-scoped variable."),
        ("HTML", "Basic", "Which tag creates a hyperlink?",
         ["<a>", "<p>", "<h1>", "<img>"], "<a>", "The anchor tag creates links."),
        ("Web", "Basic", "What does URL stand for?",
         ["Uniform Resource Locator", "Universal Record Link", "User Reference Location", "Uniform Routing Language"],
         "Uniform Resource Locator", "A URL identifies a web resource."),
        ("JavaScript", "Intermediate", "Which method selects an element by its ID?",
         ["getElementById()", "getElementsByClass()", "queryID()", "selectTag()"],
         "getElementById()", "This method selects an element using its ID."),
        ("CSS", "Intermediate", "What is the CSS box model made of?",
         ["Content, padding, border, margin", "Header, body, footer, script", "Rows, columns, cells, tables", "Text, image, link, form"],
         "Content, padding, border, margin", "These are the main box model areas."),
        ("Backend", "Intermediate", "What is an API?",
         ["A way for software systems to communicate", "A CSS property", "A database table", "A type of image"],
         "A way for software systems to communicate", "APIs define communication between software components."),
        ("Database", "Intermediate", "Which SQL command retrieves records?",
         ["SELECT", "UPDATE", "DROP", "INSERT"], "SELECT", "SELECT reads data from a database."),
        ("Web", "Intermediate", "What does HTTP status code 404 mean?",
         ["Not Found", "Success", "Server Ready", "Unauthorized"],
         "Not Found", "404 indicates that the requested resource was not found."),
        ("JavaScript", "Advanced", "What is a JavaScript Promise?",
         ["An object representing an eventual result", "A CSS selector", "A database key", "A loop statement"],
         "An object representing an eventual result", "Promises represent asynchronous operations."),
        ("Backend", "Advanced", "What is middleware?",
         ["Software that processes requests between components", "A database column", "A browser font", "An HTML element"],
         "Software that processes requests between components", "Middleware runs during request-response processing."),
        ("Security", "Advanced", "What is SQL injection?",
         ["An attack using malicious SQL input", "A sorting algorithm", "A CSS animation", "A database backup"],
         "An attack using malicious SQL input", "SQL injection exploits unsafe query construction."),
        ("React", "Intermediate", "What is a React component?",
         ["A reusable UI building block", "A database server", "A network protocol", "A CSS file"],
         "A reusable UI building block", "Components build reusable parts of an interface."),
        ("React", "Advanced", "What is the purpose of React state?",
         ["To store data that affects rendering", "To store passwords only", "To replace HTML", "To create database tables"],
         "To store data that affects rendering", "State holds data used by a component."),
        ("Backend", "Intermediate", "What is JSON commonly used for?",
         ["Data exchange", "Image editing", "Operating systems", "CPU scheduling"],
         "Data exchange", "JSON is a common data interchange format."),
        ("Database", "Advanced", "What is a primary key?",
         ["A unique identifier for a row", "A duplicate column", "A CSS class", "A password field"],
         "A unique identifier for a row", "A primary key uniquely identifies a record."),
        ("Web", "Advanced", "What is responsive web design?",
         ["Design that adapts to different screen sizes", "A website that only works on desktop", "A database design", "A server backup"],
         "Design that adapts to different screen sizes", "Responsive layouts adapt to different devices."),
        ("Security", "Intermediate", "Why is HTTPS used?",
         ["To encrypt communication", "To speed up typing", "To replace JavaScript", "To store images"],
         "To encrypt communication", "HTTPS protects data in transit using TLS."),
        ("Backend", "Advanced", "What is authentication?",
         ["Verifying a user's identity", "Assigning page colors", "Sorting database rows", "Compressing images"],
         "Verifying a user's identity", "Authentication checks who a user is.")
    ]),

    # 5. AI ENGINEER
    "AI Engineer": build_questions("Artificial Intelligence", [
        ("AI Basics", "Basic", "What does AI stand for?",
         ["Artificial Intelligence", "Automated Internet", "Advanced Interface", "Applied Information"],
         "Artificial Intelligence", "AI refers to machines performing tasks associated with intelligence."),
        ("Machine Learning", "Basic", "What is machine learning?",
         ["Learning patterns from data", "Writing only HTML", "Building computer hardware", "Creating databases"],
         "Learning patterns from data", "ML systems learn patterns from examples."),
        ("AI Types", "Basic", "Which is an example of narrow AI?",
         ["Voice assistant", "Human brain", "General human intelligence", "Human consciousness"],
         "Voice assistant", "A voice assistant is designed for specific tasks."),
        ("Data", "Basic", "Why is data important in AI?",
         ["It helps models learn patterns", "It replaces algorithms", "It removes all errors", "It is only used for display"],
         "It helps models learn patterns", "Training data helps AI models learn."),
        ("Python", "Basic", "Which language is widely used in AI development?",
         ["Python", "HTML", "CSS", "XML"], "Python", "Python has many AI and ML libraries."),
        ("Machine Learning", "Intermediate", "What is supervised learning?",
         ["Learning from labeled data", "Learning without data", "Learning only from images", "Learning without a model"],
         "Learning from labeled data", "Supervised learning uses input-output examples."),
        ("Machine Learning", "Intermediate", "What is overfitting?",
         ["Model performs well on training data but poorly on new data", "Model has no parameters", "Data is missing", "Model is always accurate"],
         "Model performs well on training data but poorly on new data", "Overfitting means poor generalization."),
        ("Evaluation", "Intermediate", "What does accuracy measure?",
         ["Correct predictions divided by total predictions", "Training time", "Number of features", "Memory usage"],
         "Correct predictions divided by total predictions", "Accuracy is the proportion of correct predictions."),
        ("Neural Networks", "Intermediate", "What is an activation function used for?",
         ["Introducing non-linearity", "Storing files", "Sorting labels", "Removing input data"],
         "Introducing non-linearity", "Activation functions allow networks to learn complex patterns."),
        ("NLP", "Intermediate", "What does NLP stand for?",
         ["Natural Language Processing", "Network Learning Program", "Neural Logic Protocol", "Natural Link Prediction"],
         "Natural Language Processing", "NLP works with human language."),
        ("Deep Learning", "Advanced", "What is backpropagation used for?",
         ["Updating neural network weights", "Collecting images", "Creating tables", "Sorting text"],
         "Updating neural network weights", "Backpropagation computes gradients for learning."),
        ("Generative AI", "Advanced", "What does a generative AI model do?",
         ["Creates new content", "Only stores files", "Only sorts databases", "Only measures network speed"],
         "Creates new content", "Generative models produce text, images, audio, or other content."),
        ("NLP", "Advanced", "What is tokenization?",
         ["Splitting text into smaller units", "Encrypting a database", "Drawing a graph", "Deleting sentences"],
         "Splitting text into smaller units", "Tokenization converts text into tokens."),
        ("Computer Vision", "Intermediate", "What is image classification?",
         ["Assigning a label to an image", "Compressing a database", "Creating a website", "Recording audio"],
         "Assigning a label to an image", "Image classification predicts an image category."),
        ("AI Ethics", "Advanced", "What is bias in AI?",
         ["Systematic unfairness in model outcomes", "A faster processor", "A type of file", "A programming language"],
         "Systematic unfairness in model outcomes", "Bias can cause unfair or inaccurate results."),
        ("Generative AI", "Advanced", "What is a prompt?",
         ["Input instruction given to an AI model", "A database password", "A computer cable", "A sorting method"],
         "Input instruction given to an AI model", "Prompts guide the model's response."),
        ("Evaluation", "Advanced", "What is precision in classification?",
         ["True positives divided by predicted positives", "Correct predictions divided by all cases", "True negatives divided by all cases", "Training samples divided by features"],
         "True positives divided by predicted positives", "Precision measures how many positive predictions are correct."),
        ("Machine Learning", "Advanced", "What is feature engineering?",
         ["Creating or transforming input variables", "Deleting the model", "Changing the operating system", "Drawing UI components"],
         "Creating or transforming input variables", "Feature engineering improves model inputs."),
        ("Deep Learning", "Intermediate", "What is an epoch?",
         ["One complete pass through the training dataset", "One database row", "A programming language", "A type of network cable"],
         "One complete pass through the training dataset", "An epoch is one full training-data pass."),
        ("AI Safety", "Advanced", "Why is human oversight important in AI?",
         ["To review important decisions and reduce risks", "To remove all data", "To stop model training forever", "To replace testing"],
         "To review important decisions and reduce risks", "Human oversight helps manage AI risks.")
    ]),

    # 6. MACHINE LEARNING ENGINEER
    "Machine Learning Engineer": build_questions("Machine Learning", [
        ("ML Basics", "Basic", "What is a machine learning model?",
         ["A system that learns patterns from data", "A computer monitor", "A database table", "A web browser"],
         "A system that learns patterns from data", "Models learn patterns from training examples."),
        ("ML Types", "Basic", "Which learning type uses labeled examples?",
         ["Supervised learning", "Unsupervised learning", "Random learning", "Manual learning"],
         "Supervised learning", "Supervised learning uses labeled data."),
        ("Algorithms", "Basic", "Which algorithm is used for classification?",
         ["Decision Tree", "K-Means only", "PCA only", "Apriori only"],
         "Decision Tree", "Decision trees can be used for classification."),
        ("Data", "Basic", "What is a dataset?",
         ["A collection of data", "A programming loop", "A network device", "A user interface"],
         "A collection of data", "Datasets contain examples used for analysis or training."),
        ("Python", "Basic", "Which library is widely used for ML in Python?",
         ["Scikit-learn", "Tkinter", "Turtle", "Pygame"], "Scikit-learn", "Scikit-learn provides machine learning tools."),
        ("ML Types", "Intermediate", "What is clustering?",
         ["Grouping similar data points", "Predicting only numbers", "Removing all features", "Sorting files"],
         "Grouping similar data points", "Clustering groups similar observations."),
        ("Evaluation", "Intermediate", "What is a confusion matrix?",
         ["A table comparing actual and predicted classes", "A neural network layer", "A data cleaning tool", "A database key"],
         "A table comparing actual and predicted classes", "It summarizes classification results."),
        ("Preprocessing", "Intermediate", "What is feature scaling?",
         ["Putting features on comparable scales", "Deleting all features", "Changing labels to images", "Increasing dataset size"],
         "Putting features on comparable scales", "Scaling helps algorithms use features consistently."),
        ("Evaluation", "Intermediate", "What is a validation dataset used for?",
         ["Tuning and evaluating model choices", "Replacing the training code", "Storing passwords", "Drawing charts only"],
         "Tuning and evaluating model choices", "Validation data helps tune models."),
        ("Algorithms", "Intermediate", "Which algorithm is commonly used for regression?",
         ["Linear Regression", "K-Means", "Apriori", "DBSCAN"], "Linear Regression", "Linear regression predicts continuous values."),
        ("Optimization", "Advanced", "What does gradient descent do?",
         ["Updates parameters to reduce loss", "Adds duplicate rows", "Sorts text", "Creates labels"],
         "Updates parameters to reduce loss", "Gradient descent minimizes a loss function."),
        ("Evaluation", "Advanced", "What is cross-validation?",
         ["Evaluating a model across multiple data splits", "Training on one row only", "Deleting test data", "Changing programming languages"],
         "Evaluating a model across multiple data splits", "Cross-validation estimates model generalization."),
        ("ML Concepts", "Advanced", "What is regularization?",
         ["A technique to reduce overfitting", "A method to duplicate data", "A type of database", "A plotting library"],
         "A technique to reduce overfitting", "Regularization penalizes overly complex models."),
        ("Deployment", "Intermediate", "What is model deployment?",
         ["Making a trained model available for use", "Deleting a trained model", "Only drawing model diagrams", "Collecting keyboard input"],
         "Making a trained model available for use", "Deployment makes a model usable in an application."),
        ("ML Pipelines", "Advanced", "Why use an ML pipeline?",
         ["To organize preprocessing and model steps", "To replace the dataset", "To remove evaluation", "To create hardware"],
         "To organize preprocessing and model steps", "Pipelines combine repeatable ML workflow steps."),
        ("Deep Learning", "Intermediate", "What is a neural network inspired by?",
         ["The structure of biological nervous systems", "Database tables", "Network cables", "Sorting algorithms"],
         "The structure of biological nervous systems", "Neural networks are loosely inspired by biological neurons."),
        ("Data", "Advanced", "What is data leakage?",
         ["Using information unavailable at prediction time", "Removing missing values", "Splitting data correctly", "Reducing file size"],
         "Using information unavailable at prediction time", "Leakage can make evaluation misleading."),
        ("Algorithms", "Advanced", "What does K in K-Nearest Neighbors represent?",
         ["Number of neighbors", "Number of datasets", "Number of classes always", "Number of features"],
         "Number of neighbors", "K specifies how many nearby samples are considered."),
        ("Evaluation", "Advanced", "What does recall measure?",
         ["True positives divided by actual positives", "True positives divided by predicted positives", "Correct predictions divided by all predictions", "False positives divided by all negatives"],
         "True positives divided by actual positives", "Recall measures how many actual positives were found."),
        ("Deployment", "Advanced", "What is model monitoring?",
         ["Checking model performance after deployment", "Deleting all predictions", "Writing HTML only", "Changing the screen layout"],
         "Checking model performance after deployment", "Monitoring can detect performance changes over time.")
    ]),

    # 7. DATA SCIENTIST
    "Data Scientist": build_questions("Data Science", [
        ("Data Basics", "Basic", "What is data science?",
         ["Extracting insights from data", "Only designing websites", "Repairing computers", "Creating operating systems"],
         "Extracting insights from data", "Data science combines data, statistics, and computing."),
        ("Python", "Basic", "Which Python library is used for data manipulation?",
         ["Pandas", "Pygame", "Turtle", "Tkinter"], "Pandas", "Pandas supports data manipulation."),
        ("Statistics", "Basic", "What is the mean?",
         ["The arithmetic average", "The most frequent value", "The middle value", "The largest value"],
         "The arithmetic average", "Mean is the sum divided by the count."),
        ("Visualization", "Basic", "Which chart is useful for comparing categories?",
         ["Bar chart", "Scatter plot only", "Map only", "Network diagram"],
         "Bar chart", "Bar charts compare category values."),
        ("SQL", "Basic", "Which SQL clause filters rows?",
         ["WHERE", "ORDER BY", "GROUP BY", "SELECT"], "WHERE", "WHERE filters rows based on a condition."),
        ("Statistics", "Intermediate", "What is the median?",
         ["The middle value in ordered data", "The average", "The most frequent value", "The sum"],
         "The middle value in ordered data", "Median is the central value after sorting."),
        ("Statistics", "Intermediate", "What does standard deviation measure?",
         ["Spread of data", "Number of columns", "Total records", "Most common category"],
         "Spread of data", "Standard deviation measures variation around the mean."),
        ("Data Cleaning", "Intermediate", "What is a missing value?",
         ["A data entry that is not present", "A duplicate column", "A chart title", "A model parameter"],
         "A data entry that is not present", "Missing values represent unavailable data."),
        ("Visualization", "Intermediate", "Which chart shows the relationship between two numerical variables?",
         ["Scatter plot", "Pie chart", "Bar chart only", "Table header"],
         "Scatter plot", "Scatter plots show relationships between numeric variables."),
        ("Statistics", "Intermediate", "What is correlation?",
         ["A measure of association between variables", "A measure of file size", "A database command", "A programming loop"],
         "A measure of association between variables", "Correlation measures how variables move together."),
        ("Statistics", "Advanced", "What does a p-value help assess?",
         ["Evidence against a null hypothesis", "Dataset size", "Number of columns", "Model storage"],
         "Evidence against a null hypothesis", "A p-value is used in hypothesis testing."),
        ("Machine Learning", "Advanced", "What is a training dataset?",
         ["Data used to fit a model", "Data used only for display", "A database backup", "A list of passwords"],
         "Data used to fit a model", "Training data is used to learn model parameters."),
        ("Data Cleaning", "Advanced", "What is an outlier?",
         ["An unusually distant observation", "A missing column", "A normal average", "A chart label"],
         "An unusually distant observation", "Outliers differ substantially from other observations."),
        ("SQL", "Intermediate", "Which SQL function counts rows?",
         ["COUNT()", "SUM()", "AVG()", "ROUND()"], "COUNT()", "COUNT returns the number of rows or non-null values."),
        ("Statistics", "Advanced", "What is hypothesis testing?",
         ["A method for evaluating a claim using data", "A method for sorting files", "A way to build websites", "A data backup process"],
         "A method for evaluating a claim using data", "Hypothesis tests evaluate evidence about a population claim."),
        ("Data Engineering", "Intermediate", "What does ETL stand for?",
         ["Extract, Transform, Load", "Enter, Test, Launch", "Evaluate, Train, Learn", "Export, Transfer, Link"],
         "Extract, Transform, Load", "ETL moves and transforms data."),
        ("Machine Learning", "Advanced", "What is feature selection?",
         ["Choosing useful input variables", "Deleting all records", "Changing chart colors", "Sorting labels alphabetically"],
         "Choosing useful input variables", "Feature selection keeps relevant predictors."),
        ("Visualization", "Advanced", "What is a dashboard?",
         ["A visual summary of important information", "A programming language", "A database engine", "A model optimizer"],
         "A visual summary of important information", "Dashboards display key metrics and trends."),
        ("Statistics", "Advanced", "What is sampling bias?",
         ["A sample that does not represent the population", "A sample with many columns", "A random chart style", "A database error"],
         "A sample that does not represent the population", "Sampling bias can distort conclusions."),
        ("Data Science", "Advanced", "Why is reproducibility important?",
         ["It allows results to be checked and repeated", "It hides the analysis", "It removes all data", "It prevents model evaluation"],
         "It allows results to be checked and repeated", "Reproducible workflows support verification.")
    ]),

    # 8. DATA ANALYST
    "Data Analyst": build_questions("Data Analytics", [
        ("Data Basics", "Basic", "What is data analysis?",
         ["Inspecting data to find useful information", "Building computer hardware", "Designing logos", "Installing operating systems"],
         "Inspecting data to find useful information", "Data analysis helps answer questions using data."),
        ("Excel", "Basic", "Which Excel function adds numbers?",
         ["SUM()", "COUNTIF()", "MAX()", "LEFT()"], "SUM()", "SUM adds values."),
        ("SQL", "Basic", "Which command retrieves data?",
         ["SELECT", "DROP", "DELETE", "ALTER"], "SELECT", "SELECT retrieves records."),
        ("Visualization", "Basic", "Which chart is useful for showing parts of a whole?",
         ["Pie chart", "Line chart", "Scatter plot", "Histogram"], "Pie chart", "Pie charts show proportions."),
        ("Statistics", "Basic", "What is the mode?",
         ["Most frequent value", "Middle value", "Average value", "Smallest value"],
         "Most frequent value", "Mode is the most common value."),
        ("Excel", "Intermediate", "What does VLOOKUP do?",
         ["Searches for a value in a table", "Adds all values", "Creates a chart", "Removes duplicates"],
         "Searches for a value in a table", "VLOOKUP searches vertically in a table."),
        ("SQL", "Intermediate", "Which clause groups rows with the same values?",
         ["GROUP BY", "ORDER BY", "WHERE", "LIMIT"], "GROUP BY", "GROUP BY groups rows for aggregation."),
        ("Data Cleaning", "Intermediate", "Why remove duplicate records?",
         ["To avoid counting the same record multiple times", "To increase errors", "To hide columns", "To change file type"],
         "To avoid counting the same record multiple times", "Duplicates can distort analysis."),
        ("Statistics", "Intermediate", "What does range measure?",
         ["Difference between maximum and minimum", "Average value", "Most frequent value", "Number of columns"],
         "Difference between maximum and minimum", "Range is max minus min."),
        ("Visualization", "Intermediate", "Which chart is suitable for showing trends over time?",
         ["Line chart", "Pie chart", "Donut chart", "Tree diagram"],
         "Line chart", "Line charts show changes over time."),
        ("SQL", "Advanced", "What is an SQL JOIN used for?",
         ["Combining rows from tables", "Deleting a database", "Creating images", "Sorting a file"],
         "Combining rows from tables", "JOIN combines related table data."),
        ("Statistics", "Advanced", "What does a correlation coefficient indicate?",
         ["Strength and direction of linear association", "Number of records", "Average of all columns", "File size"],
         "Strength and direction of linear association", "Correlation coefficients describe linear association."),
        ("Power BI", "Intermediate", "What is a Power BI dashboard used for?",
         ["Displaying key data insights", "Writing operating systems", "Creating databases only", "Managing source code"],
         "Displaying key data insights", "Dashboards present important metrics."),
        ("Data Cleaning", "Advanced", "What is data validation?",
         ["Checking data against rules", "Deleting every row", "Changing chart titles", "Sorting images"],
         "Checking data against rules", "Validation checks whether data meets expected conditions."),
        ("Excel", "Advanced", "What is a pivot table used for?",
         ["Summarizing and analyzing data", "Writing code", "Encrypting files", "Creating web pages"],
         "Summarizing and analyzing data", "Pivot tables summarize data interactively."),
        ("SQL", "Advanced", "Which function calculates the average?",
         ["AVG()", "COUNT()", "MIN()", "LEN()"], "AVG()", "AVG calculates the arithmetic mean."),
        ("Business Analysis", "Intermediate", "What is a KPI?",
         ["Key Performance Indicator", "Known Process Input", "Key Program Interface", "Knowledge Project Index"],
         "Key Performance Indicator", "A KPI measures progress toward an objective."),
        ("Visualization", "Advanced", "What can a misleading chart do?",
         ["Create an incorrect impression of data", "Guarantee accurate conclusions", "Remove bias automatically", "Replace data collection"],
         "Create an incorrect impression of data", "Poor visual design can distort interpretation."),
        ("Statistics", "Advanced", "What is a confidence interval?",
         ["A range of plausible values for a population parameter", "A list of all records", "A chart type", "A database key"],
         "A range of plausible values for a population parameter", "Confidence intervals quantify uncertainty."),
        ("Data Analytics", "Advanced", "Why should an analyst understand the business question?",
         ["To focus analysis on useful decisions", "To avoid checking data", "To remove all charts", "To replace SQL"],
         "To focus analysis on useful decisions", "The business question guides meaningful analysis.")
    ]),

    # 9. CLOUD ENGINEER
    "Cloud Engineer": build_questions("Cloud Computing", [
        ("Cloud Basics", "Basic", "What is cloud computing?",
         ["Delivering computing services over the internet", "Only using local storage", "Building keyboards", "Writing offline documents"],
         "Delivering computing services over the internet", "Cloud computing provides services over a network."),
        ("Cloud Models", "Basic", "What does IaaS stand for?",
         ["Infrastructure as a Service", "Internet as a System", "Information as a Service", "Interface as a Software"],
         "Infrastructure as a Service", "IaaS provides virtualized computing resources."),
        ("Cloud Models", "Basic", "Which is an example of SaaS?",
         ["Web-based email service", "Physical hard disk", "CPU chip", "Network cable"],
         "Web-based email service", "SaaS delivers software over the internet."),
        ("Cloud Models", "Basic", "What is a public cloud?",
         ["Cloud services shared across customers", "A personal laptop", "A private USB drive", "An offline server only"],
         "Cloud services shared across customers", "Public cloud infrastructure serves multiple customers."),
        ("Networking", "Basic", "What does IP stand for?",
         ["Internet Protocol", "Internal Program", "Information Process", "Internet Port"],
         "Internet Protocol", "IP is used for network addressing and routing."),
        ("Cloud Models", "Intermediate", "What is PaaS?",
         ["Platform as a Service", "Program as a Server", "Private access system", "Public application storage"],
         "Platform as a Service", "PaaS provides a platform for application development and deployment."),
        ("Virtualization", "Intermediate", "What is a virtual machine?",
         ["A software-based computer", "A physical keyboard", "A database query", "A web page"],
         "A software-based computer", "VMs run operating systems in virtualized environments."),
        ("Storage", "Intermediate", "What is object storage suited for?",
         ["Storing unstructured data as objects", "CPU scheduling", "Writing source code", "Managing keyboard input"],
         "Storing unstructured data as objects", "Object storage stores data with metadata and identifiers."),
        ("Networking", "Intermediate", "What does DNS do?",
         ["Translates domain names to IP addresses", "Encrypts every file", "Creates databases", "Runs Python code"],
         "Translates domain names to IP addresses", "DNS resolves domain names."),
        ("Cloud Security", "Intermediate", "What is multi-factor authentication?",
         ["Using multiple verification factors", "Using one short password", "Sharing a password", "Removing login checks"],
         "Using multiple verification factors", "MFA adds more than one authentication factor."),
        ("Cloud Architecture", "Advanced", "What is auto-scaling?",
         ["Adjusting resources based on demand", "Deleting all servers", "Changing source code", "Turning off monitoring"],
         "Adjusting resources based on demand", "Auto-scaling adjusts capacity as workloads change."),
        ("Cloud Architecture", "Advanced", "What is high availability?",
         ["Designing systems to remain accessible", "Using one fragile server", "Disabling backups", "Removing network access"],
         "Designing systems to remain accessible", "High availability reduces service interruptions."),
        ("Cloud Security", "Advanced", "What is the principle of least privilege?",
         ["Give users only the access they need", "Give everyone administrator access", "Share all passwords", "Disable authentication"],
         "Give users only the access they need", "Least privilege limits unnecessary permissions."),
        ("Cloud Storage", "Intermediate", "What is a backup?",
         ["A copy of data for recovery", "A type of CPU", "A programming language", "A network address"],
         "A copy of data for recovery", "Backups help restore lost or damaged data."),
        ("Containers", "Advanced", "What is a container?",
         ["A packaged application with its dependencies", "A physical storage box only", "A database row", "A web browser tab"],
         "A packaged application with its dependencies", "Containers package applications and required components."),
        ("Networking", "Advanced", "What is a load balancer used for?",
         ["Distributing traffic across servers", "Deleting server files", "Creating passwords", "Compressing images"],
         "Distributing traffic across servers", "Load balancers distribute incoming requests."),
        ("Cloud Security", "Advanced", "What is encryption at rest?",
         ["Protecting stored data using encryption", "Encrypting only network traffic", "Deleting stored data", "Backing up data"],
         "Protecting stored data using encryption", "Encryption at rest protects stored information."),
        ("Cloud Architecture", "Intermediate", "What is a region in cloud computing?",
         ["A geographical area containing cloud infrastructure", "A programming variable", "A database column", "A user password"],
         "A geographical area containing cloud infrastructure", "Cloud providers operate infrastructure in regions."),
        ("Monitoring", "Intermediate", "Why use cloud monitoring?",
         ["To observe system health and performance", "To remove all logs", "To disable alerts", "To replace security"],
         "To observe system health and performance", "Monitoring helps detect issues and track performance."),
        ("Cloud Architecture", "Advanced", "What is disaster recovery?",
         ["Restoring systems after a major disruption", "Changing website colors", "Installing a text editor", "Deleting backups"],
         "Restoring systems after a major disruption", "Disaster recovery plans restore services and data.")
    ]),

    # 10. DEVOPS ENGINEER
    "DevOps Engineer": build_questions("DevOps", [
        ("DevOps Basics", "Basic", "What does DevOps combine?",
         ["Development and Operations", "Design and Output", "Data and Options", "Devices and Programs"],
         "Development and Operations", "DevOps encourages collaboration between development and operations."),
        ("Version Control", "Basic", "Which tool is commonly used for version control?",
         ["Git", "Excel", "Paint", "Notepad"], "Git", "Git tracks source code changes."),
        ("Linux", "Basic", "Which command lists files in Linux?",
         ["ls", "cd", "pwd", "mkdir"], "ls", "ls lists directory contents."),
        ("CI/CD", "Basic", "What does CI stand for?",
         ["Continuous Integration", "Code Installation", "Central Internet", "Computer Interface"],
         "Continuous Integration", "CI regularly integrates code changes."),
        ("Containers", "Basic", "Which tool is widely used for containers?",
         ["Docker", "Photoshop", "PowerPoint", "MySQL"], "Docker", "Docker builds and runs containers."),
        ("Git", "Intermediate", "Which command creates a new Git branch?",
         ["git branch", "git push", "git clone", "git status"],
         "git branch", "git branch can create or list branches."),
        ("Linux", "Intermediate", "What does chmod change?",
         ["File permissions", "File contents", "Network speed", "CPU temperature"],
         "File permissions", "chmod changes file permission modes."),
        ("CI/CD", "Intermediate", "What is continuous delivery?",
         ["Keeping software ready for release", "Deleting every build", "Writing code without tests", "Stopping deployments"],
         "Keeping software ready for release", "Continuous delivery keeps changes deployable."),
        ("Containers", "Intermediate", "What is a Docker image?",
         ["A template used to create containers", "A running process only", "A database table", "A network protocol"],
         "A template used to create containers", "Images package application files and dependencies."),
        ("Automation", "Intermediate", "Why use infrastructure as code?",
         ["To manage infrastructure using configuration files", "To manually configure every server", "To remove monitoring", "To replace source control"],
         "To manage infrastructure using configuration files", "Infrastructure as code makes infrastructure repeatable."),
        ("Kubernetes", "Advanced", "What is Kubernetes mainly used for?",
         ["Managing containerized applications", "Editing photos", "Writing SQL queries", "Creating spreadsheets"],
         "Managing containerized applications", "Kubernetes orchestrates containers."),
        ("CI/CD", "Advanced", "What is a pipeline in CI/CD?",
         ["A sequence of automated build and delivery steps", "A physical cable", "A database table", "A programming variable"],
         "A sequence of automated build and delivery steps", "Pipelines automate software workflows."),
        ("Monitoring", "Advanced", "What is log monitoring?",
         ["Reviewing system records to identify issues", "Deleting all records", "Changing UI colors", "Creating user accounts"],
         "Reviewing system records to identify issues", "Logs help diagnose application and system problems."),
        ("Networking", "Intermediate", "What is a firewall?",
         ["A system that filters network traffic", "A code editor", "A database backup", "A storage format"],
         "A system that filters network traffic", "Firewalls control network traffic using rules."),
        ("Git", "Advanced", "What does git merge do?",
         ["Combines changes from branches", "Deletes the repository", "Creates a password", "Installs Python"],
         "Combines changes from branches", "Merge integrates branch histories."),
        ("Kubernetes", "Advanced", "What is a Kubernetes pod?",
         ["The smallest deployable unit", "A cloud region", "A source code branch", "A database index"],
         "The smallest deployable unit", "A pod contains one or more containers."),
        ("Automation", "Advanced", "What is configuration management?",
         ["Maintaining consistent system settings", "Creating random passwords", "Deleting source code", "Drawing diagrams"],
         "Maintaining consistent system settings", "Configuration management maintains desired system state."),
        ("Monitoring", "Intermediate", "What is uptime?",
         ["Time a service is available", "Time spent coding", "Number of users", "Size of a file"],
         "Time a service is available", "Uptime measures service availability."),
        ("Security", "Advanced", "What is a secret in DevOps?",
         ["Sensitive information such as an API key", "A public logo", "A CSS file", "A chart title"],
         "Sensitive information such as an API key", "Secrets must be stored and handled securely."),
        ("CI/CD", "Advanced", "Why run automated tests in a pipeline?",
         ["To detect problems before release", "To remove all source files", "To avoid version control", "To increase manual work"],
         "To detect problems before release", "Automated tests provide early feedback.")
    ]),

    # 11. CYBERSECURITY ANALYST
    "Cybersecurity Analyst": build_questions("Cybersecurity", [
        ("Security Basics", "Basic", "What is cybersecurity?",
         ["Protecting systems and data from digital threats", "Designing websites", "Creating spreadsheets", "Repairing printers"],
         "Protecting systems and data from digital threats", "Cybersecurity protects digital systems and information."),
        ("Security Basics", "Basic", "What does CIA stand for in security?",
         ["Confidentiality, Integrity, Availability", "Control, Internet, Access", "Code, Identity, Authentication", "Computer, Information, Application"],
         "Confidentiality, Integrity, Availability", "The CIA triad describes key security goals."),
        ("Threats", "Basic", "What is phishing?",
         ["A deceptive attempt to obtain sensitive information", "A backup process", "A coding language", "A network cable"],
         "A deceptive attempt to obtain sensitive information", "Phishing uses deceptive messages or websites."),
        ("Authentication", "Basic", "What is a strong password?",
         ["A long, unique password", "Your name only", "123456", "The word password"],
         "A long, unique password", "Long and unique passwords are harder to guess."),
        ("Network Security", "Basic", "What does a firewall do?",
         ["Filters network traffic", "Creates presentations", "Stores photos", "Writes code"],
         "Filters network traffic", "Firewalls enforce network traffic rules."),
        ("Threats", "Intermediate", "What is malware?",
         ["Malicious software", "A safe backup", "A programming framework", "A database query"],
         "Malicious software", "Malware is software designed to cause harm."),
        ("Encryption", "Intermediate", "What is encryption?",
         ["Converting readable data into protected form", "Deleting data", "Sorting files", "Compressing images"],
         "Converting readable data into protected form", "Encryption protects information from unauthorized reading."),
        ("Network Security", "Intermediate", "What is a VPN?",
         ["A virtual private network", "A virus protection number", "A public web page", "A programming variable"],
         "A virtual private network", "A VPN creates an encrypted network connection."),
        ("Security Basics", "Intermediate", "What is vulnerability?",
         ["A weakness that can be exploited", "A security update", "A strong password", "A backup copy"],
         "A weakness that can be exploited", "Vulnerabilities are weaknesses in systems or processes."),
        ("Authentication", "Intermediate", "What is multi-factor authentication?",
         ["Using more than one verification factor", "Using multiple usernames only", "Sharing one password", "Disabling login"],
         "Using more than one verification factor", "MFA adds layers to account protection."),
        ("Threats", "Advanced", "What is ransomware?",
         ["Malware that blocks or encrypts data for extortion", "A backup tool", "A firewall rule", "A secure browser"],
         "Malware that blocks or encrypts data for extortion", "Ransomware attempts to extort victims."),
        ("Security Testing", "Advanced", "What is penetration testing?",
         ["Authorized testing for security weaknesses", "Deleting user accounts", "Creating websites", "Changing file names"],
         "Authorized testing for security weaknesses", "Penetration testing assesses security with permission."),
        ("Incident Response", "Advanced", "What is incident response?",
         ["Handling and recovering from security incidents", "Installing a text editor", "Designing a logo", "Sorting files"],
         "Handling and recovering from security incidents", "Incident response manages security events."),
        ("Network Security", "Intermediate", "What does HTTPS help protect?",
         ["Data exchanged between browser and website", "The computer screen", "Local keyboard input only", "Printer settings"],
         "Data exchanged between browser and website", "HTTPS encrypts communication in transit."),
        ("Security Basics", "Advanced", "What is the principle of least privilege?",
         ["Giving only necessary permissions", "Giving everyone full access", "Sharing administrator passwords", "Disabling access control"],
         "Giving only necessary permissions", "Least privilege limits access to what is required."),
        ("Threats", "Advanced", "What is a zero-day vulnerability?",
         ["A vulnerability unknown to the vendor or without an available fix", "A fixed software bug", "A strong password", "A backup schedule"],
         "A vulnerability unknown to the vendor or without an available fix", "Zero-day flaws may be exploited before a fix is available."),
        ("Security Testing", "Intermediate", "What is a security patch?",
         ["An update that fixes security issues", "A new monitor", "A backup password", "A network cable"],
         "An update that fixes security issues", "Security patches address known weaknesses."),
        ("Network Security", "Advanced", "What is an IDS?",
         ["Intrusion Detection System", "Internet Data Storage", "Internal Design Software", "Identity Display Service"],
         "Intrusion Detection System", "An IDS monitors for suspicious activity."),
        ("Cryptography", "Advanced", "What is hashing commonly used for?",
         ["Creating a fixed-length digest of data", "Reversibly hiding a file", "Increasing screen size", "Routing network packets"],
         "Creating a fixed-length digest of data", "Hash functions produce digests and are used in integrity checks."),
        ("Incident Response", "Advanced", "Why preserve security logs?",
         ["To support investigation and analysis", "To make attacks easier", "To remove evidence", "To disable monitoring"],
         "To support investigation and analysis", "Logs can help reconstruct and investigate events.")
    ]),

    # 12. AUTOMATION TEST ENGINEER
    "Automation Test Engineer": build_questions("Software Testing", [
        ("Testing Basics", "Basic", "What is software testing?",
         ["Checking software for defects", "Designing computer hardware", "Creating advertisements", "Managing salaries"],
         "Checking software for defects", "Testing evaluates software quality."),
        ("Testing Types", "Basic", "What is unit testing?",
         ["Testing individual components", "Testing the whole company", "Testing only the network", "Testing user salaries"],
         "Testing individual components", "Unit testing checks small code units."),
        ("Testing Types", "Basic", "What is manual testing?",
         ["Testing performed by a person", "Testing only by robots", "Testing without requirements", "Testing database hardware"],
         "Testing performed by a person", "Manual testing is performed by testers."),
        ("Automation", "Basic", "What is test automation?",
         ["Using tools and scripts to run tests", "Removing all test cases", "Writing only documentation", "Changing screen brightness"],
         "Using tools and scripts to run tests", "Automation executes tests with software tools."),
        ("Testing Types", "Basic", "What is regression testing?",
         ["Checking that changes have not broken existing features", "Testing only new hardware", "Deleting old tests", "Checking internet speed"],
         "Checking that changes have not broken existing features", "Regression testing checks existing functionality after changes."),
        ("Test Design", "Intermediate", "What is a test case?",
         ["A set of steps and expected results", "A database server", "A programming language", "A computer component"],
         "A set of steps and expected results", "Test cases describe how to verify a feature."),
        ("Testing Types", "Intermediate", "What is integration testing?",
         ["Testing interactions between components", "Testing one variable only", "Testing only colors", "Testing user passwords"],
         "Testing interactions between components", "Integration tests check connected components."),
        ("Selenium", "Intermediate", "What is Selenium used for?",
         ["Automating web browsers", "Managing databases", "Editing videos", "Creating operating systems"],
         "Automating web browsers", "Selenium automates browser interactions."),
        ("Testing Types", "Intermediate", "What is smoke testing?",
         ["A basic check that key features work", "Testing every possible input", "Testing only performance", "Deleting test data"],
         "A basic check that key features work", "Smoke tests check basic build stability."),
        ("Bug Tracking", "Intermediate", "What is a bug report?",
         ["A record describing a software defect", "A user profile", "A source code compiler", "A database backup"],
         "A record describing a software defect", "Bug reports document defects and reproduction details."),
        ("Automation", "Advanced", "What is a test automation framework?",
         ["A structure for organizing and running automated tests", "A database password", "A computer screen", "A network address"],
         "A structure for organizing and running automated tests", "Frameworks organize reusable test code and execution."),
        ("Selenium", "Advanced", "What is an explicit wait in Selenium?",
         ["Waits for a specific condition", "Waits for a fixed time only", "Closes the browser", "Deletes cookies"],
         "Waits for a specific condition", "Explicit waits wait for a defined condition."),
        ("Testing Types", "Advanced", "What is boundary value analysis?",
         ["Testing values at the edges of input ranges", "Testing only random colors", "Testing database backups", "Testing only valid usernames"],
         "Testing values at the edges of input ranges", "Boundary testing focuses on input limits."),
        ("Testing Types", "Intermediate", "What is acceptance testing?",
         ["Checking whether software meets user requirements", "Checking only code formatting", "Testing CPU temperature", "Testing network cables"],
         "Checking whether software meets user requirements", "Acceptance testing checks readiness against requirements."),
        ("API Testing", "Advanced", "What is API testing?",
         ["Checking API behavior and responses", "Testing only screen colors", "Testing keyboard hardware", "Testing file names"],
         "Checking API behavior and responses", "API tests verify endpoints and responses."),
        ("Test Design", "Advanced", "What is equivalence partitioning?",
         ["Dividing inputs into groups expected to behave similarly", "Testing every possible input", "Removing test cases", "Sorting test results"],
         "Dividing inputs into groups expected to behave similarly", "Equivalence partitioning reduces test cases using input groups."),
        ("Automation", "Intermediate", "What is a locator in Selenium?",
         ["A way to identify a web element", "A test report", "A database table", "A browser history file"],
         "A way to identify a web element", "Locators find elements on a web page."),
        ("CI/CD", "Advanced", "Why integrate automated tests into CI?",
         ["To detect defects early during code changes", "To stop developers from committing", "To remove test reports", "To avoid builds"],
         "To detect defects early during code changes", "CI runs tests regularly as code changes."),
        ("Bug Tracking", "Intermediate", "What is defect severity?",
         ["The impact of a defect on the system", "The name of the tester", "The date of testing", "The programming language"],
         "The impact of a defect on the system", "Severity describes how serious a defect is."),
        ("Testing Types", "Advanced", "What is end-to-end testing?",
         ["Testing a complete user workflow", "Testing one function only", "Testing only database columns", "Testing code indentation"],
         "Testing a complete user workflow", "End-to-end tests verify complete workflows.")
    ])
}


# Check that every role has exactly 20 technical questions.
for role, questions in ROLE_QUESTION_BANK.items():
    if len(questions) != 20:
        raise ValueError(
            f"{role} has {len(questions)} questions instead of 20."
        )

# ============================================
# PREPWISE AI - ASSESSMENT FUNCTIONS
# ============================================

def get_assessment_questions(target_role):
    """
    Returns 20 role-specific technical questions
    and 10 common placement questions.
    Total: 30 questions.
    """

    if target_role not in ROLE_QUESTION_BANK:
        raise ValueError(f"Invalid target role: {target_role}")

    technical_questions = ROLE_QUESTION_BANK[target_role]

    if len(technical_questions) != 20:
        raise ValueError("Each role must have exactly 20 technical questions.")

    questions = technical_questions.copy() + COMMON_QUESTIONS.copy()

    if len(questions) != 30:
        raise ValueError("Assessment must contain exactly 30 questions.")

    return questions


def calculate_results(questions, user_answers):
    """
    Calculates overall, category, level and topic scores.
    """

    score = 0
    total = len(questions)

    category_scores = {}
    level_scores = {}
    topic_scores = {}
    details = []

    for index, question in enumerate(questions):

        selected_answer = user_answers.get(index)
        correct_answer = question["answer"]

        is_correct = selected_answer == correct_answer

        if is_correct:
            score += 1

        category = question["category"]
        level = question["level"]
        topic = question["topic"]

        # Category-wise results
        if category not in category_scores:
            category_scores[category] = {
                "correct": 0,
                "total": 0,
                "percentage": 0
            }

        category_scores[category]["total"] += 1

        if is_correct:
            category_scores[category]["correct"] += 1

        # Difficulty-wise results
        if level not in level_scores:
            level_scores[level] = {
                "correct": 0,
                "total": 0,
                "percentage": 0
            }

        level_scores[level]["total"] += 1

        if is_correct:
            level_scores[level]["correct"] += 1

        # Topic-wise results
        if topic not in topic_scores:
            topic_scores[topic] = {
                "correct": 0,
                "total": 0,
                "percentage": 0
            }

        topic_scores[topic]["total"] += 1

        if is_correct:
            topic_scores[topic]["correct"] += 1

        details.append({
            "question": question["question"],
            "options": question["options"],
            "category": category,
            "topic": topic,
            "level": level,
            "selected_answer": selected_answer,
            "correct_answer": correct_answer,
            "is_correct": is_correct,
            "explanation": question["explanation"]
        })

    # Calculate percentages
    for result in category_scores.values():
        result["percentage"] = round(
            result["correct"] / result["total"] * 100, 2
        )

    for result in level_scores.values():
        result["percentage"] = round(
            result["correct"] / result["total"] * 100, 2
        )

    for result in topic_scores.values():
        result["percentage"] = round(
            result["correct"] / result["total"] * 100, 2
        )

    percentage = round(score / total * 100, 2) if total else 0

    if percentage < 40:
        knowledge_level = "Beginner"
    elif percentage < 70:
        knowledge_level = "Intermediate"
    else:
        knowledge_level = "Strong"

    return {
        "score": score,
        "total": total,
        "percentage": percentage,
        "knowledge_level": knowledge_level,
        "category_scores": category_scores,
        "level_scores": level_scores,
        "topic_scores": topic_scores,
        "details": details
    }



def get_targeted_questions(weak_categories, previous_results=None):

    if not previous_results:
        return []

    targeted_questions = []

    for detail in previous_results.get("details", []):

        if (
            detail.get("category") in weak_categories
            and not detail.get("is_correct", False)
        ):

            question = {
                "category": detail.get("category", "General"),
                "topic": detail.get("topic", "General"),
                "level": detail.get("level", "Basic"),
                "question": detail.get("question", ""),
                "options": detail.get("options", []),
                "answer": detail.get("correct_answer", ""),
                "explanation": detail.get("explanation", "")
            }

            if question["question"] and question["options"]:
                targeted_questions.append(question)

    return targeted_questions



# ============================================
# FINAL VALIDATION
# ============================================

def validate_assessment_bank():
    for role, questions in ROLE_QUESTION_BANK.items():

        assert len(questions) == 20, (
            f"{role} must have 20 technical questions."
        )

        for question in questions:
            assert len(question["options"]) == 4
            assert question["answer"] in question["options"]

    assert len(COMMON_QUESTIONS) == 10

    return True    