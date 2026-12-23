
from app import create_app
from app.models import db, Language, Question


TARGET_COUNT = 100

QUESTION_BANK = {

    "python": [
        ("Which built-in function reads input from the keyboard?", "print()", "input()", "read()", "scan()", "B", "Easy"),
        ("Which keyword exits a function and sends back a value?", "break", "continue", "return", "pass", "C", "Easy"),
        ("What does the expression 5 ** 2 return?", "10", "25", "7", "32", "B", "Easy"),
        ("Which list method removes and returns the last item by default?", "remove()", "delete()", "pop()", "clear()", "C", "Medium"),
        ("Which keyword is used to create an iterator value in a generator?", "yield", "return", "async", "await", "A", "Medium"),
        ("What does the expression 'hello'.upper() return?", "hello", "Hello", "HELLO", "hELLO", "C", "Easy"),
        ("Which statement is used to import a module?", "include", "using", "import", "require", "C", "Easy"),
        ("What is the output of 7 % 3?", "1", "2", "3", "0", "A", "Easy"),
        ("Which data type stores key-value pairs?", "list", "tuple", "set", "dict", "D", "Easy"),
        ("Which keyword is used to define an asynchronous function?", "async", "await", "yield", "thread", "A", "Medium"),
        ("What does the append() method do to a list?", "Adds an item at the end", "Removes the first item", "Sorts the list", "Reverses the list", "A", "Easy"),
        ("Which built-in function converts a value to an integer?", "str()", "int()", "float()", "bool()", "B", "Easy"),
        ("What does the 'in' operator check?", "Object identity", "Membership", "Data type", "Memory location", "B", "Medium"),
        ("Which block runs whether an exception occurs or not?", "except", "else", "finally", "raise", "C", "Medium"),
        ("Which method returns all dictionary keys?", "values()", "items()", "keys()", "get()", "C", "Easy"),
        ("What does list slicing [1:4] select?", "Indexes 1, 2, and 3", "Indexes 1 through 4", "Only index 4", "The entire list", "A", "Medium"),
        ("Which keyword creates an anonymous function?", "lambda", "def", "func", "anonymous", "A", "Medium"),
        ("What does the pass statement do?", "Stops the program", "Acts as a placeholder", "Returns a value", "Raises an exception", "B", "Easy"),
        ("Which function gives the largest item in an iterable?", "min()", "sum()", "max()", "abs()", "C", "Easy"),
        ("What is the purpose of __init__() in a class?", "Delete an object", "Initialize a new object", "Import a module", "Stop a class", "B", "Medium"),
        ("Which module is commonly used to work with dates and times?", "datetime", "random", "pathlib", "pickle", "A", "Medium"),
        ("What does sorted() return?", "A new sorted list", "The original tuple", "A dictionary", "A Boolean value", "A", "Medium"),
        ("Which keyword is used to raise an exception manually?", "throw", "raise", "error", "except", "B", "Medium"),
        ("What does zip() commonly do?", "Combines corresponding items from iterables", "Sorts dictionaries", "Deletes list items", "Converts strings to numbers", "A", "Medium"),
        ("Which file mode opens a file for writing and replaces existing content?", "r", "a", "w", "x", "C", "Medium"),
        ("Which expression checks whether x is not equal to 10?", "x =! 10", "x != 10", "x <> 10", "x not 10", "B", "Easy")
    ],

    "cpp": [
        ("Which header is required for std::string?", "<string>", "<cstring.h>", "<text>", "<iostream>", "A", "Easy"),
        ("Which keyword declares a pointer?", "pointer", "ptr", "No special keyword is required", "address", "C", "Medium"),
        ("What does the address-of operator & return?", "A variable's memory address", "A variable's value", "A data type", "A reference name", "A", "Medium"),
        ("Which operator is used to access a member through a pointer to an object?", ".", "->", "::", "*", "B", "Medium"),
        ("Which keyword can be used to define a constant expression?", "constexpr", "constant", "fixed", "immutable", "A", "Medium"),
        ("Which standard container follows Last In, First Out?", "queue", "vector", "stack", "map", "C", "Easy"),
        ("Which standard container follows First In, First Out?", "stack", "queue", "set", "map", "B", "Easy"),
        ("What does std::endl do?", "Ends a function", "Inserts a newline and flushes the stream", "Deletes a line", "Closes a file", "B", "Medium"),
        ("Which keyword is used to declare a reference variable?", "ref", "reference", "No separate reference keyword is used", "alias", "C", "Medium"),
        ("What is the purpose of a destructor?", "Initialize an object", "Perform cleanup when an object is destroyed", "Create a class", "Copy an object", "B", "Medium"),
        ("Which operator is used to allocate memory dynamically in C++?", "alloc", "new", "create", "memory", "B", "Easy"),
        ("Which operator releases memory allocated with new for a single object?", "free", "remove", "delete", "clear", "C", "Medium"),
        ("What does the const keyword indicate for a variable?", "It cannot be modified through that variable", "It is always global", "It is always private", "It is a pointer", "A", "Medium"),
        ("Which header provides std::sort?", "<sorting>", "<algorithm>", "<vector>", "<utility>", "B", "Medium"),
        ("Which loop is especially useful for iterating over a container?", "Range-based for", "goto loop", "switch loop", "try loop", "A", "Easy"),
        ("What is a namespace used for?", "Grouping names and avoiding naming conflicts", "Allocating memory", "Creating objects only", "Handling exceptions", "A", "Medium"),
        ("Which keyword declares a pure virtual function?", "pure", "abstract", "virtual with = 0", "override", "C", "Hard"),
        ("What does the override specifier indicate?", "A function overrides a virtual base-class function", "A variable is constant", "A class is private", "A function is static", "A", "Medium"),
        ("Which operator is used to access a static class member?", ".", "->", "::", "&", "C", "Medium"),
        ("Which header provides std::unique_ptr?", "<memory>", "<pointer>", "<new>", "<utility>", "A", "Medium"),
        ("What is encapsulation in object-oriented programming?", "Combining data and methods while controlling access", "Running code repeatedly", "Sorting objects", "Converting types", "A", "Medium"),
        ("Which keyword is used to define a template?", "generic", "template", "typename-only", "classdef", "B", "Medium"),
        ("What does std::getline() commonly read?", "A complete line of text", "Only one character", "An integer only", "A file name only", "A", "Easy"),
        ("Which function is called when an object is copied during copy initialization?", "Destructor", "Copy constructor", "Main function", "Friend function", "B", "Hard"),
        ("What does the continue statement do inside a loop?", "Terminates the whole program", "Skips to the next iteration", "Exits the function", "Restarts the application", "B", "Easy"),
        ("Which header provides std::array?", "<array>", "<vector>", "<list>", "<map>", "A", "Easy")
    ],

    "java": [
        ("Which keyword is used to create a constant variable?", "const", "final", "static", "fixed", "B", "Easy"),
        ("Which method returns the length of a String?", "length", "size()", "length()", "count()", "C", "Easy"),
        ("Which method returns the number of elements in an ArrayList?", "length()", "count()", "size()", "capacity()", "C", "Easy"),
        ("Which keyword is used to define a package?", "namespace", "package", "module", "import", "B", "Easy"),
        ("Which keyword is used to create a thread by subclassing the Thread class?", "thread", "extends", "implements", "parallel", "B", "Medium"),
        ("Which interface is commonly used to define a task for a thread?", "Runnable", "Serializable", "Comparable", "Cloneable", "A", "Medium"),
        ("Which keyword makes a method belong to the class rather than an instance?", "final", "static", "private", "abstract", "B", "Easy"),
        ("Which exception is commonly thrown when an array index is invalid?", "IOException", "NullPointerException", "ArrayIndexOutOfBoundsException", "ClassNotFoundException", "C", "Medium"),
        ("Which keyword is used to access a superclass member?", "parent", "base", "super", "this", "C", "Easy"),
        ("Which collection stores elements in insertion order and allows duplicates?", "HashSet", "ArrayList", "TreeSet", "HashMap", "B", "Medium"),
        ("Which interface represents a collection of key-value mappings?", "List", "Set", "Map", "Queue", "C", "Medium"),
        ("Which keyword is used to explicitly implement a constant in an interface?", "constant", "final", "static final", "fixed", "C", "Medium"),
        ("What does garbage collection do in Java?", "Compiles source code", "Reclaims memory from unreachable objects", "Sorts collections", "Creates threads", "B", "Medium"),
        ("Which statement selects among multiple alternatives based on a value?", "switch", "while", "try", "package", "A", "Easy"),
        ("Which access modifier allows access from any class?", "private", "protected", "public", "default", "C", "Easy"),
        ("Which class is commonly used to read text from a file?", "FileReader", "PrintWriter", "Thread", "StringBuilder", "A", "Medium"),
        ("What does StringBuilder provide?", "Mutable string operations", "Immutable strings only", "Database access", "Thread scheduling", "A", "Medium"),
        ("Which keyword marks a method that does not provide its implementation in the class?", "virtual", "abstract", "native-only", "interface", "B", "Medium"),
        ("Which method can be used to start a Thread?", "run()", "execute()", "start()", "begin()", "C", "Easy"),
        ("What is method overloading?", "Same method name with different parameter lists", "Replacing a parent method", "Hiding a class", "Creating a package", "A", "Medium"),
        ("Which operator checks whether two primitive values are equal?", "equals()", "==", "compare()", "is()", "B", "Easy"),
        ("Which class is the superclass of most Java classes?", "Main", "Object", "Class", "System", "B", "Medium"),
        ("Which keyword is used to prevent a method from being overridden?", "static", "final", "private-only", "sealed", "B", "Medium"),
        ("Which block is used to execute code after try/catch regardless of an exception?", "else", "finally", "throws", "default", "B", "Medium")
    ],

    "javascript": [
        ("Which keyword declares a variable that cannot be reassigned?", "let", "var", "const", "static", "C", "Easy"),
        ("Which array method creates a new array containing elements that pass a test?", "map()", "filter()", "reduce()", "findIndex()", "B", "Medium"),
        ("Which array method returns the first element that passes a test?", "find()", "filter()", "some()", "every()", "A", "Medium"),
        ("Which method joins array elements into a string?", "join()", "concatText()", "merge()", "combine()", "A", "Easy"),
        ("What does the spread syntax look like?", "...", "###", "**", "=>", "A", "Medium"),
        ("Which syntax creates an arrow function?", "function =>", "() =>", "->()", "lambda()", "B", "Easy"),
        ("Which object represents the browser's current page?", "window.location", "document.style", "navigator.page", "screen.html", "A", "Medium"),
        ("Which method removes an event listener?", "removeEventListener()", "deleteEvent()", "stopListener()", "clearEvent()", "A", "Medium"),
        ("What does localStorage store?", "Data only during one function call", "Key-value data in the browser across sessions", "Server-side database records", "Only image files", "B", "Medium"),
        ("Which method converts a string to lowercase?", "toLowerCase()", "lower()", "caseDown()", "lowerCaseText()", "A", "Easy"),
        ("What does the strict mode directive 'use strict' do?", "Enables stricter parsing and error handling", "Makes every variable constant", "Disables functions", "Turns JavaScript into TypeScript", "A", "Medium"),
        ("Which operator returns the type of a value?", "type()", "typeof", "instance", "kindof", "B", "Easy"),
        ("What does the every() array method return?", "A new array", "A Boolean indicating whether all elements pass a test", "The first matching element", "An index", "B", "Medium"),
        ("Which method can convert an array into a single value?", "reduce()", "push()", "slice()", "reverse()", "A", "Medium"),
        ("Which DOM property can set the plain text content of an element?", "innerTextContent", "textContent", "htmlText", "nodeValueOnly", "B", "Easy"),
        ("Which method finds an element using a CSS selector?", "getByCSS()", "querySelector()", "selectElement()", "findCSS()", "B", "Easy"),
        ("What does setTimeout() do?", "Repeats a function forever", "Schedules a function to run after a delay", "Stops all timers", "Runs a function immediately only", "B", "Easy"),
        ("Which function cancels a timeout created by setTimeout()?", "clearTimeout()", "stopTimeout()", "cancelTimer()", "removeTimeout()", "A", "Medium"),
        ("What does the async keyword make a function return?", "A string", "A Promise", "An array", "A callback", "B", "Medium"),
        ("Which Promise method runs a callback when it is fulfilled?", "catch()", "finally()", "then()", "reject()", "C", "Easy"),
        ("What does event.preventDefault() prevent?", "The event from reaching parent elements", "The browser's default action", "All future events", "The event listener from running", "B", "Medium"),
        ("Which method converts a number to a string?", "toString()", "toNumber()", "stringifyNumber()", "parseInt()", "A", "Easy"),
        ("What does NaN stand for?", "New assigned Number", "Not a Number", "Null and Nothing", "Negative as Number", "B", "Easy"),
        ("Which operator checks whether a property exists in an object or its prototype chain?", "of", "in", "has", "inside", "B", "Medium"),
        ("Which statement imports a named export from another JavaScript module?", "include", "require only", "import", "using", "C", "Medium"),
        ("What does Object.keys(obj) return?", "An array of an object's own enumerable property names", "An array of values only", "A JSON string", "A copy of the object", "A", "Medium")
    ],

    "csharp": [
        ("Which keyword declares a variable whose value can be changed?", "const", "readonly", "var", "fixed", "C", "Easy"),
        ("Which keyword declares a value that cannot be changed after initialization at compile time?", "const", "var", "dynamic", "object", "A", "Easy"),
        ("Which method writes text to the console without adding a new line?", "Console.WriteLine()", "Console.Write()", "Console.ReadLine()", "Console.Print()", "B", "Easy"),
        ("Which method reads a line from the console?", "Console.ReadLine()", "Console.WriteLine()", "Console.Get()", "Console.Input()", "A", "Easy"),
        ("Which keyword is used to define a structure?", "class", "struct", "record-only", "object", "B", "Easy"),
        ("Which keyword is used to create a property with automatic accessors?", "getset", "property", "get; set;", "access", "C", "Medium"),
        ("Which operator is used for null-coalescing?", "?.", "??", "!!", "::", "B", "Medium"),
        ("Which operator conditionally accesses a member when the value is not null?", "??", "?.", "=>", "::", "B", "Medium"),
        ("Which keyword declares an asynchronous method?", "await", "async", "task", "parallel", "B", "Easy"),
        ("Which type is commonly returned by an asynchronous method that has no result?", "voidTask", "Task", "Thread", "Async", "B", "Medium"),
        ("Which collection provides a resizable sequence of elements?", "Dictionary<T>", "List<T>", "HashSet<T>", "Queue<T>", "B", "Easy"),
        ("Which collection stores key-value pairs?", "List<T>", "Stack<T>", "Dictionary<TKey, TValue>", "Queue<T>", "C", "Easy"),
        ("Which keyword exits a loop immediately?", "continue", "break", "return-only", "skip", "B", "Easy"),
        ("Which keyword skips the current loop iteration?", "continue", "break", "throw", "yield", "A", "Easy"),
        ("Which keyword is used to define a generic type parameter?", "generic", "where", "No special keyword; type parameters are declared in angle brackets", "template", "C", "Medium"),
        ("Which LINQ method filters a sequence based on a condition?", "Select()", "Where()", "OrderBy()", "GroupBy()", "B", "Medium"),
        ("Which LINQ method sorts a sequence in ascending order by a key?", "Where()", "Select()", "OrderBy()", "First()", "C", "Medium"),
        ("Which keyword is used to inherit from a base class?", "extends", "inherits", ":", "implements", "C", "Easy"),
        ("Which keyword refers to the current instance?", "self", "this", "current", "base", "B", "Easy"),
        ("Which keyword refers to the base class implementation?", "parent", "super", "base", "this", "C", "Medium"),
        ("Which keyword prevents a method from being overridden further?", "virtual", "sealed", "override", "abstract", "B", "Medium"),
        ("Which keyword is used to explicitly throw an exception?", "raise", "throw", "catch", "throws", "B", "Easy"),
        ("Which block executes after try/catch whether or not an exception occurs?", "else", "finally", "default", "using", "B", "Medium"),
        ("Which type represents a 64-bit signed integer in C#?", "int", "short", "long", "byte", "C", "Medium")
    ]
}


def seed_batch():

    app = create_app()

    with app.app_context():

        added_count = 0
        skipped_count = 0

        print("\n========== BATCH 5 STARTED ==========\n")

        for slug, question_list in QUESTION_BANK.items():

            language = Language.query.filter_by(
                slug=slug
            ).first()

            if language is None:
                print(f"Language not found: {slug}")
                continue

            current_count = Question.query.filter_by(
                language_id=language.id
            ).count()

            print(
                f"{language.name}: Starting with {current_count} questions"
            )

            if current_count >= TARGET_COUNT:
                print(f"{language.name}: Already has 100 questions.")
                continue

            for item in question_list:

                # Stop once this language reaches 100
                current_count = Question.query.filter_by(
                    language_id=language.id
                ).count()

                if current_count >= TARGET_COUNT:
                    break

                existing = Question.query.filter_by(
                    language_id=language.id,
                    question_text=item[0]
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
                db.session.flush()

                added_count += 1

            db.session.commit()

        print("\n========== BATCH 5 COMPLETED ==========")
        print(f"New questions added: {added_count}")
        print(f"Duplicate questions skipped: {skipped_count}")

        print("\nFINAL QUESTION COUNTS:")

        all_complete = True

        for slug in QUESTION_BANK:

            language = Language.query.filter_by(
                slug=slug
            ).first()

            if language:

                count = Question.query.filter_by(
                    language_id=language.id
                ).count()

                print(f"{language.name}: {count} questions")

                if count != TARGET_COUNT:
                    all_complete = False

        if all_complete:
            print("\nSUCCESS: All languages have exactly 100 questions!")
        else:
            print(
                "\nSome languages still need questions. "
                "Check the counts above before starting the quiz."
            )

        print("=======================================\n")


if __name__ == "__main__":
    seed_batch()


