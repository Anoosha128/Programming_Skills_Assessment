
from app import create_app
from app.models import db, Language, Question


QUESTION_BANK = {

    "python": [
        ("Which keyword is used to define a function?", "func", "def", "function", "define", "B", "Easy"),
        ("Which method adds an item to a list?", "add()", "insertItem()", "append()", "push()", "C", "Easy"),
        ("What does len() return?", "Number of elements", "Last element", "Data type", "Memory size", "A", "Easy"),
        ("Which operator checks equality?", "=", "==", "!=", ":=", "B", "Easy"),
        ("What is the output of bool(0)?", "True", "None", "False", "Error", "C", "Easy"),
        ("Which collection does not allow duplicate values?", "List", "Tuple", "Dictionary", "Set", "D", "Easy"),
        ("Which keyword handles exceptions?", "catch", "except", "error", "handle", "B", "Medium"),
        ("What does range(3) generate?", "1, 2, 3", "0, 1, 2", "0, 1, 2, 3", "3, 2, 1", "B", "Easy"),
        ("Which symbol starts a single-line comment?", "//", "/*", "#", "--", "C", "Easy"),
        ("What is the result of 10 // 3?", "3.33", "3", "1", "4", "B", "Medium"),
        ("Which method converts text to lowercase?", "lower()", "small()", "case()", "tolower()", "A", "Easy"),
        ("What does dict.get() do?", "Deletes a key", "Returns a value safely", "Sorts keys", "Adds a list", "B", "Medium"),
        ("Which keyword creates a class?", "object", "struct", "class", "define", "C", "Easy"),
        ("What does break do in a loop?", "Skips one iteration", "Ends the loop", "Restarts the loop", "Pauses the loop", "B", "Easy"),
        ("Which module is commonly used for mathematical functions?", "math", "random", "os", "sys", "A", "Easy"),
        ("What does open(file, 'r') mean?", "Write file", "Read file", "Delete file", "Rename file", "B", "Easy"),
        ("Which function returns the type of an object?", "type()", "kind()", "typeof()", "class()", "A", "Easy"),
        ("What is a lambda function?", "A named class", "An anonymous function", "A loop", "A module", "B", "Medium"),
        ("Which keyword is used to inherit a class?", "extends", "inherits", "Parent", "Inheritance is specified in class parentheses", "D", "Medium"),
        ("What does enumerate() provide?", "Only values", "Only indexes", "Index-value pairs", "Sorted values", "C", "Medium")
    ],

    "cpp": [
        ("Which header provides cout?", "<iostream>", "<stdio.h>", "<string>", "<fstream>", "A", "Easy"),
        ("Which operator accesses a class member through an object?", ".", "->", "::", "&", "A", "Easy"),
        ("Which keyword is used to create an object dynamically?", "create", "new", "malloc", "object", "B", "Medium"),
        ("What is the default access level of a class?", "Public", "Protected", "Private", "Static", "C", "Medium"),
        ("Which loop checks its condition before execution?", "do-while", "while", "Both always execute once", "None", "B", "Easy"),
        ("Which operator is used for logical AND?", "&", "&&", "||", "!", "B", "Easy"),
        ("What does sizeof() return?", "Variable value", "Memory size in bytes", "Data type name", "Address", "B", "Medium"),
        ("Which keyword prevents a variable from being modified?", "static", "final", "const", "fixed", "C", "Easy"),
        ("Which function is the entry point of a C++ program?", "start()", "main()", "run()", "init()", "B", "Easy"),
        ("Which symbol ends most C++ statements?", ":", ".", ";", ",", "C", "Easy"),
        ("What is function overloading?", "Same function name with different parameters", "Deleting a function", "Calling a function twice", "Changing a variable", "A", "Medium"),
        ("Which feature allows one class to derive from another?", "Encapsulation", "Inheritance", "Compilation", "Iteration", "B", "Easy"),
        ("Which container stores key-value pairs?", "vector", "stack", "map", "queue", "C", "Medium"),
        ("Which keyword handles an exception?", "try", "throw", "catch", "All of these are used in exception handling", "D", "Medium"),
        ("Which operator gives the remainder?", "/", "%", "*", "//", "B", "Easy"),
        ("What does nullptr represent?", "Zero integer only", "A null pointer", "An empty string", "A character", "B", "Medium"),
        ("Which library supports std::vector?", "<vector>", "<array>", "<list>", "<map>", "A", "Easy"),
        ("What is a constructor?", "A function that initializes objects", "A destructor", "A loop", "A header file", "A", "Easy"),
        ("Which keyword is used for runtime polymorphism with a base-class function?", "virtual", "static", "friend", "inline", "A", "Medium"),
        ("What does the scope resolution operator look like?", ".", "->", "::", ":", "C", "Medium")
    ],

    "java": [
        ("Which keyword is used to create a subclass?", "implements", "extends", "inherits", "superclass", "B", "Easy"),
        ("Which method is the entry point of a Java application?", "start()", "run()", "main()", "init()", "C", "Easy"),
        ("Which package contains the Scanner class?", "java.io", "java.util", "java.lang", "java.net", "B", "Easy"),
        ("Which keyword prevents inheritance?", "static", "private", "final", "abstract", "C", "Medium"),
        ("Which type stores true or false?", "int", "boolean", "char", "String", "B", "Easy"),
        ("What does JVM stand for?", "Java Variable Method", "Java Virtual Machine", "Java Verified Module", "Joint Virtual Memory", "B", "Easy"),
        ("Which keyword refers to the current object?", "self", "this", "current", "object", "B", "Easy"),
        ("Which collection does not allow duplicate elements?", "ArrayList", "LinkedList", "HashSet", "Vector", "C", "Medium"),
        ("Which block is used for exception handling?", "try-catch", "if-else", "for-while", "switch-case", "A", "Easy"),
        ("Which keyword is used to implement an interface?", "extends", "implements", "interface", "inherits", "B", "Easy"),
        ("Which access modifier allows access within the same package?", "private", "public", "protected", "Default access", "D", "Medium"),
        ("Which method compares String content?", "==", "equals()", "compare", "match()", "B", "Easy"),
        ("What is method overriding?", "Defining a subclass method with the same signature", "Creating two constructors", "Deleting a method", "Changing a variable", "A", "Medium"),
        ("Which keyword is used to call a parent-class constructor?", "this", "parent", "super", "base", "C", "Medium"),
        ("Which loop executes at least once?", "for", "while", "do-while", "enhanced for", "C", "Easy"),
        ("Which keyword declares an abstract class?", "virtual", "abstract", "interface", "static", "B", "Easy"),
        ("Which type is used for a single 16-bit Unicode character?", "byte", "char", "short", "boolean", "B", "Medium"),
        ("What does ArrayList provide?", "A resizable array", "A fixed-size primitive", "A database", "A thread", "A", "Easy"),
        ("Which keyword is used to explicitly generate an exception?", "throws", "catch", "throw", "finally", "C", "Medium"),
        ("Which method converts a string to an integer?", "Integer.parseInt()", "String.toInt()", "parse.Integer()", "int.value()", "A", "Medium")
    ],

    "javascript": [
        ("Which keyword declares a block-scoped variable that can be reassigned?", "const", "let", "static", "varonly", "B", "Easy"),
        ("Which method selects an element by its ID?", "querySelectorAll()", "getElementById()", "getElementsByClassName()", "selectId()", "B", "Easy"),
        ("What does JSON.stringify() do?", "Converts JSON text to an object", "Converts a JavaScript value to JSON text", "Deletes an object", "Sorts an array", "B", "Medium"),
        ("Which method adds an item to the end of an array?", "pop()", "shift()", "push()", "unshift()", "C", "Easy"),
        ("What does typeof null return in JavaScript?", "null", "object", "undefined", "boolean", "B", "Medium"),
        ("Which operator checks both value and type equality?", "==", "=", "===", "!=", "C", "Easy"),
        ("Which method converts a JSON string into an object?", "JSON.parse()", "JSON.stringify()", "JSON.convert()", "parseJSONText()", "A", "Medium"),
        ("Which event occurs when a user clicks an element?", "change", "submit", "click", "load", "C", "Easy"),
        ("What does Array.isArray() check?", "Whether a value is a string", "Whether a value is an array", "Whether a value is empty", "Whether a value is numeric", "B", "Easy"),
        ("Which statement skips the current loop iteration?", "break", "return", "continue", "stop", "C", "Easy"),
        ("What does Promise.all() do?", "Waits for all supplied promises to settle successfully", "Runs only one promise", "Cancels promises", "Converts promises to callbacks", "A", "Medium"),
        ("Which keyword is used to handle rejected promises in async functions?", "catch", "except", "error", "reject", "A", "Medium"),
        ("Which method removes the last array element?", "shift()", "pop()", "slice()", "spliceStart()", "B", "Easy"),
        ("What does document.createElement() do?", "Creates a new HTML element", "Deletes an element", "Changes a CSS file", "Sends a request", "A", "Easy"),
        ("Which method attaches an event handler?", "addEventListener()", "addEvent()", "listenEvent()", "onEvent()", "A", "Medium"),
        ("What is the result of Boolean('')?", "true", "false", "null", "undefined", "B", "Medium"),
        ("Which operator provides a fallback only for null or undefined?", "||", "&&", "??", "!", "C", "Medium"),
        ("What does map() return?", "A new array", "The original array only", "A string", "A number", "A", "Easy"),
        ("Which keyword pauses an async function until a promise settles?", "wait", "pause", "await", "yield", "C", "Medium"),
        ("What does preventDefault() do in an event handler?", "Stops event propagation", "Prevents the browser's default action", "Removes an event listener", "Reloads the page", "B", "Medium")
    ],

    "csharp": [
        ("Which keyword is used to define a class?", "class", "struct", "object", "define", "A", "Easy"),
        ("Which method is the common entry point of a C# console application?", "Start()", "Main()", "Run()", "Execute()", "B", "Easy"),
        ("Which keyword creates an object?", "make", "new", "create", "object", "B", "Easy"),
        ("Which symbol is used for namespace access?", ".", "::", "->", "#", "A", "Easy"),
        ("Which keyword prevents a class from being inherited?", "static", "sealed", "final", "private", "B", "Medium"),
        ("Which type stores true or false?", "int", "bool", "char", "string", "B", "Easy"),
        ("Which collection stores unique elements?", "List<T>", "Queue<T>", "HashSet<T>", "Stack<T>", "C", "Medium"),
        ("Which keyword handles exceptions?", "try", "catch", "finally", "All of these are used", "D", "Easy"),
        ("Which keyword is used for inheritance?", "extends", "inherits", ":", "implements", "C", "Easy"),
        ("Which access modifier allows access only inside the containing type?", "public", "private", "protected", "internal", "B", "Easy"),
        ("Which method converts a string to an integer?", "int.Parse()", "string.ToInt()", "Convert.String()", "Parse.Int()", "A", "Easy"),
        ("Which keyword declares a constant?", "static", "readonly", "const", "fixed", "C", "Medium"),
        ("Which operator checks equality?", "=", "==", "!=", "=>", "B", "Easy"),
        ("What is a property commonly used for?", "To control access to data", "To create a namespace", "To import a library", "To start a loop", "A", "Medium"),
        ("Which keyword allows a method to be overridden?", "virtual", "sealed", "const", "using", "A", "Medium"),
        ("Which keyword overrides a virtual base-class method?", "new", "override", "base", "extends", "B", "Medium"),
        ("Which loop checks its condition before each iteration?", "do-while", "while", "Both always execute once", "None", "B", "Easy"),
        ("Which keyword imports a namespace?", "include", "import", "using", "package", "C", "Easy"),
        ("What does LINQ provide?", "Language-integrated data querying", "Only file compression", "A user interface", "Memory allocation", "A", "Medium"),
        ("Which keyword is used to define an interface?", "interface", "implements", "contract", "abstract", "A", "Easy")
    ]
}


def seed_batch():

    app = create_app()

    with app.app_context():

        added_count = 0
        skipped_count = 0

        for slug, questions in QUESTION_BANK.items():

            language = Language.query.filter_by(
                slug=slug
            ).first()

            if language is None:
                print(f"Language not found: {slug}")
                continue

            for item in questions:

                question_text = item[0]

                existing = Question.query.filter_by(
                    language_id=language.id,
                    question_text=question_text
                ).first()

                if existing:

                    skipped_count += 1
                    continue

                question = Question(
                    language_id=language.id,
                    question_text=item[0],
                    option_a=item[1],
                    option_b=item[2],
                    option_c=item[3],
                    option_d=item[4],
                    correct_option=item[5],
                    difficulty=item[6]
                )

                db.session.add(question)
                added_count += 1

        db.session.commit()

        print("\n========== BATCH 4 COMPLETED ==========")
        print(f"New questions added: {added_count}")
        print(f"Duplicate questions skipped: {skipped_count}")

        print("\nCurrent question counts:")

        for slug in QUESTION_BANK:

            language = Language.query.filter_by(
                slug=slug
            ).first()

            if language:
                count = Question.query.filter_by(
                    language_id=language.id
                ).count()

                print(f"{language.name}: {count} questions")

        print("=======================================\n")


if __name__ == "__main__":
    seed_batch()


