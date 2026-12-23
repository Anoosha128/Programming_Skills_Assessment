
from app import create_app
from app.models import db, Language, Question


# Each item:
# question, option A, option B, option C, option D,
# correct answer, difficulty

QUESTION_BANK = {

    "python": [

        ("Which keyword is used to define a function?",
         "function", "def", "fun", "define", "B", "Easy"),

        ("Which data type stores True or False?",
         "int", "str", "bool", "float", "C", "Easy"),

        ("Which symbol is used for comments in Python?",
         "//", "/* */", "#", "--", "C", "Easy"),

        ("Which method adds an item to a list?",
         "add()", "append()", "insertEnd()", "push()", "B", "Easy"),

        ("What is the output of len('Python')?",
         "5", "6", "7", "8", "B", "Easy"),

        ("Which collection does not allow duplicate values?",
         "List", "Tuple", "Set", "String", "C", "Easy"),

        ("Which keyword is used for a loop over a sequence?",
         "repeat", "for", "loop", "iterate", "B", "Easy"),

        ("What does the input() function return by default?",
         "Integer", "Float", "String", "Boolean", "C", "Easy"),

        ("Which operator is used for exponentiation?",
         "^", "**", "//", "%%", "B", "Easy"),

        ("Which keyword handles exceptions?",
         "catch", "error", "try", "check", "C", "Easy"),

        ("Which method converts a string to lowercase?",
         "lower()", "small()", "tolower()", "case()", "A", "Easy"),

        ("What is the index of the first item in a Python list?",
         "1", "-1", "0", "2", "C", "Easy"),

        ("Which keyword creates a class?",
         "object", "class", "struct", "create", "B", "Easy"),

        ("What does range(5) generate?",
         "1 to 5", "0 to 5", "0 to 4", "1 to 4", "C", "Medium"),

        ("Which statement skips the current loop iteration?",
         "break", "pass", "continue", "skip", "C", "Medium"),

        ("Which method returns all dictionary keys?",
         "values()", "items()", "keys()", "get()", "C", "Medium"),

        ("What is the result of 10 // 3?",
         "3.33", "3", "4", "1", "B", "Medium"),

        ("Which keyword is used to inherit from a parent class?",
         "extends", "inherits", "class", "No special keyword is required", "D", "Medium"),

        ("What does the __init__ method do?",
         "Deletes an object", "Initializes an object", "Prints an object", "Imports a module", "B", "Medium"),

        ("Which module provides mathematical functions?",
         "random", "os", "math", "sys", "C", "Medium"),
    ],

    "cpp": [

        ("Which header is commonly used for cout and cin?",
         "<stdio.h>", "<iostream>", "<string.h>", "<math.h>", "B", "Easy"),

        ("Which symbol ends most C++ statements?",
         ":", ";", ".", ",", "B", "Easy"),

        ("Which keyword declares an integer variable?",
         "integer", "number", "int", "var", "C", "Easy"),

        ("Which function is the usual starting point of a C++ program?",
         "start()", "main()", "run()", "begin()", "B", "Easy"),

        ("Which operator is used to access a member through an object?",
         ".", "->", "::", "#", "A", "Easy"),

        ("Which keyword creates a constant variable?",
         "fixed", "const", "static", "final", "B", "Easy"),

        ("Which loop executes its body at least once?",
         "for", "while", "do-while", "foreach", "C", "Easy"),

        ("Which operator checks equality?",
         "=", "==", "!=", "<=", "B", "Easy"),

        ("Which stream is used for output?",
         "cin", "cout", "cerrin", "input", "B", "Easy"),

        ("Which data type stores a single character?",
         "string", "char", "text", "letter", "B", "Easy"),

        ("Which keyword is used to define a class?",
         "object", "class", "structonly", "define", "B", "Easy"),

        ("Which operator gives the remainder?",
         "/", "%", "*", "//", "B", "Easy"),

        ("Which keyword returns a value from a function?",
         "send", "break", "return", "output", "C", "Easy"),

        ("Which access specifier allows access from anywhere?",
         "private", "protected", "public", "internal", "C", "Medium"),

        ("What is the index of the first element in an array?",
         "1", "0", "-1", "2", "B", "Easy"),

        ("Which symbol is used to declare a pointer?",
         "&", "*", "%", "@", "B", "Medium"),

        ("Which concept allows the same function name with different parameters?",
         "Inheritance", "Encapsulation", "Function overloading", "Abstraction", "C", "Medium"),

        ("Which keyword is used to create an object dynamically?",
         "malloc", "new", "create", "object", "B", "Medium"),

        ("Which operator is used for scope resolution?",
         ".", "->", "::", ":", "C", "Medium"),

        ("Which feature allows a derived class to reuse a base class?",
         "Polymorphism", "Inheritance", "Compilation", "Looping", "B", "Medium"),
    ],

    "java": [

        ("Which keyword is used to create a class in Java?",
         "class", "define", "struct", "object", "A", "Easy"),

        ("Which method is the usual entry point of a Java application?",
         "start()", "main()", "run()", "execute()", "B", "Easy"),

        ("Which keyword creates an object?",
         "class", "new", "this", "create", "B", "Easy"),

        ("Which data type stores whole numbers?",
         "float", "boolean", "int", "char", "C", "Easy"),

        ("Which symbol ends a Java statement?",
         ":", ";", ".", ",", "B", "Easy"),

        ("Which keyword is used for inheritance between classes?",
         "implements", "inherits", "extends", "superclass", "C", "Easy"),

        ("Which keyword prevents a variable from being reassigned?",
         "static", "const", "final", "fixed", "C", "Easy"),

        ("Which method compares the contents of strings?",
         "==", "equals()", "compare", "same()", "B", "Easy"),

        ("Which package contains the Scanner class?",
         "java.io", "java.util", "java.net", "java.lang", "B", "Easy"),

        ("Which loop is useful when the number of iterations is known?",
         "for", "if", "switch", "try", "A", "Easy"),

        ("Which keyword refers to the current object?",
         "super", "this", "self", "current", "B", "Easy"),

        ("Which data type stores true or false?",
         "int", "char", "boolean", "String", "C", "Easy"),

        ("Which access modifier allows access only within the class?",
         "public", "protected", "private", "default", "C", "Medium"),

        ("Which keyword is used to implement an interface?",
         "extends", "implements", "interface", "inherits", "B", "Medium"),

        ("Which block is used to handle exceptions?",
         "catch", "check", "error", "handle", "A", "Medium"),

        ("Which keyword is used to inherit a constructor's parent class behavior?",
         "this", "parent", "super", "base", "C", "Medium"),

        ("Which collection stores unique elements?",
         "ArrayList", "HashSet", "LinkedList", "Vector", "B", "Medium"),

        ("Which keyword declares a method that belongs to the class?",
         "static", "final", "private", "void", "A", "Medium"),

        ("Which concept allows one interface to have multiple implementations?",
         "Polymorphism", "Compilation", "Iteration", "Casting", "A", "Medium"),

        ("Which keyword is used to create an abstract class?",
         "virtual", "abstract", "interface", "static", "B", "Medium"),
    ],

    "javascript": [

        ("Which keyword declares a block-scoped variable that can be reassigned?",
         "var", "let", "const", "static", "B", "Easy"),

        ("Which keyword declares a variable that cannot be reassigned?",
         "let", "var", "const", "fixed", "C", "Easy"),

        ("Which method selects an element by its ID?",
         "getElementById()", "queryAll()", "selectId()", "getByClass()", "A", "Easy"),

        ("Which symbol is used for strict equality?",
         "=", "==", "===", "!=", "C", "Easy"),

        ("Which method adds an item to the end of an array?",
         "pop()", "push()", "shift()", "unshift()", "B", "Easy"),

        ("Which method removes the last array element?",
         "push()", "shift()", "pop()", "slice()", "C", "Easy"),

        ("Which keyword defines a function?",
         "function", "method", "def", "func", "A", "Easy"),

        ("Which event occurs when a user clicks an element?",
         "change", "hover", "click", "submit", "C", "Easy"),

        ("Which method converts JSON text into a JavaScript object?",
         "JSON.stringify()", "JSON.parse()", "JSON.convert()", "JSON.object()", "B", "Easy"),

        ("Which method converts a JavaScript object into JSON text?",
         "JSON.parse()", "JSON.stringify()", "JSON.object()", "JSON.toText()", "B", "Easy"),

        ("Which array method creates a new array by transforming elements?",
         "map()", "push()", "pop()", "join()", "A", "Medium"),

        ("Which keyword waits for a Promise to settle inside an async function?",
         "wait", "pause", "await", "defer", "C", "Medium"),

        ("What does typeof return for a string value?",
         "text", "string", "String", "object", "B", "Easy"),

        ("Which method attaches an event listener to an element?",
         "addEventListener()", "attach()", "onEvent()", "listen()", "A", "Medium"),

        ("Which array method filters elements using a condition?",
         "map()", "reduce()", "filter()", "findIndex()", "C", "Medium"),

        ("Which keyword handles errors in a try block?",
         "error", "catch", "except", "handle", "B", "Easy"),

        ("Which value represents the absence of an assigned value?",
         "false", "0", "undefined", "empty", "C", "Medium"),

        ("Which operator provides a default when the left value is null or undefined?",
         "||", "??", "&&", "!", "B", "Medium"),

        ("Which function schedules code to run after a delay?",
         "setInterval()", "setTimeout()", "delay()", "waitFor()", "B", "Medium"),

        ("Which method removes whitespace from both ends of a string?",
         "clean()", "strip()", "trim()", "removeSpace()", "C", "Easy"),
    ],

    "csharp": [

        ("Which keyword declares a class in C#?",
         "class", "structonly", "define", "object", "A", "Easy"),

        ("Which method is commonly used as the entry point of a C# console application?",
         "Start()", "Main()", "Run()", "Begin()", "B", "Easy"),

        ("Which keyword declares an integer variable?",
         "integer", "number", "int", "varint", "C", "Easy"),

        ("Which symbol ends most C# statements?",
         ":", ";", ".", ",", "B", "Easy"),

        ("Which keyword creates an object?",
         "new", "make", "create", "object", "A", "Easy"),

        ("Which keyword is used to inherit a class?",
         "inherits", "extends", ":", "implements", "C", "Easy"),

        ("Which keyword prevents a field from being modified after initialization?",
         "static", "readonly", "fixed", "constonly", "B", "Medium"),

        ("Which data type stores true or false?",
         "int", "string", "bool", "char", "C", "Easy"),

        ("Which keyword handles exceptions?",
         "catch", "error", "handle", "check", "A", "Easy"),

        ("Which access modifier makes a member accessible from anywhere?",
         "private", "protected", "public", "internalonly", "C", "Easy"),

        ("Which keyword declares a constant value?",
         "readonly", "const", "static", "fixed", "B", "Medium"),

        ("Which operator checks equality?",
         "=", "==", "!=", "=>", "B", "Easy"),

        ("Which keyword is used to create an interface?",
         "interface", "implements", "contract", "abstract", "A", "Medium"),

        ("Which keyword is used to override a virtual method?",
         "overload", "override", "virtualize", "replace", "B", "Medium"),

        ("Which collection stores key-value pairs?",
         "List", "Queue", "Dictionary", "Stack", "C", "Medium"),

        ("Which keyword is used to define a property accessor?",
         "get", "read", "fetch", "access", "A", "Easy"),

        ("Which loop checks its condition before each iteration?",
         "do-while", "while", "switch", "try", "B", "Easy"),

        ("Which keyword allows a method to be overridden in a derived class?",
         "virtual", "static", "sealed", "private", "A", "Medium"),

        ("Which namespace contains common collection classes?",
         "System.IO", "System.Collections", "System.Net", "System.Text", "B", "Medium"),

        ("Which keyword prevents a class from being inherited?",
         "abstract", "static", "sealed", "final", "C", "Medium"),
    ],
}


def seed_batch_one():

    app = create_app()

    with app.app_context():

        added_count = 0
        skipped_count = 0

        for slug, questions in QUESTION_BANK.items():

            language = Language.query.filter_by(slug=slug).first()

            if language is None:
                print(f"Language not found: {slug}")
                continue

            for item in questions:

                question_text = item[0]

                # Prevent duplicate questions
                existing = Question.query.filter_by(
                    language_id=language.id,
                    question_text=question_text
                ).first()

                if existing:
                    skipped_count += 1
                    continue

                new_question = Question(
                    language_id=language.id,
                    question_text=item[0],
                    option_a=item[1],
                    option_b=item[2],
                    option_c=item[3],
                    option_d=item[4],
                    correct_option=item[5],
                    difficulty=item[6]
                )

                db.session.add(new_question)
                added_count += 1

        db.session.commit()

        print("\n================================")
        print("BATCH 1 COMPLETED")
        print("================================")

        print(f"New questions added: {added_count}")
        print(f"Duplicate questions skipped: {skipped_count}")

        print("\nUpdated question count:")

        for slug in QUESTION_BANK:

            language = Language.query.filter_by(slug=slug).first()

            count = Question.query.filter_by(
                language_id=language.id
            ).count()

            print(f"{language.name}: {count} questions")

        print("\nBatch 1 finished successfully!")


if __name__ == "__main__":
    seed_batch_one()

