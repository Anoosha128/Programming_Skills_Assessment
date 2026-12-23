
from app import create_app
from app.models import db, Language, Question


QUESTION_BANK = {

    # ================= PYTHON =================

    "python": [
        ("Which keyword is used to create an anonymous function?",
         "def", "lambda", "anonymous", "function", "B", "Medium"),

        ("What does the append() method do?",
         "Removes an item", "Adds an item to the end of a list",
         "Sorts a list", "Clears a list", "B", "Easy"),

        ("Which function returns the largest item?",
         "min()", "sum()", "max()", "top()", "C", "Easy"),

        ("Which keyword is used to import a module?",
         "include", "using", "import", "require", "C", "Easy"),

        ("What is the result of bool(0)?",
         "True", "False", "None", "Error", "B", "Easy"),

        ("Which method removes an item from a list by value?",
         "delete()", "remove()", "discard()", "clear()", "B", "Medium"),

        ("Which operator checks whether an item exists in a sequence?",
         "has", "in", "contains", "inside", "B", "Easy"),

        ("Which function converts a value to an integer?",
         "str()", "float()", "int()", "number()", "C", "Easy"),

        ("What does the pop() method normally return when used on a list?",
         "The removed item", "The list length", "The first item",
         "Nothing", "A", "Medium"),

        ("Which keyword is used to define a generator function?",
         "return", "yield", "generate", "async", "B", "Medium"),

        ("Which built-in function returns both index and value while looping?",
         "zip()", "range()", "enumerate()", "items()", "C", "Medium"),

        ("What does the finally block do in exception handling?",
         "Runs only if an error occurs", "Runs only if no error occurs",
         "Normally runs whether an exception occurs or not",
         "Stops the program", "C", "Medium"),

        ("Which method creates a shallow copy of a list?",
         "copy()", "clone()", "duplicate()", "replicate()", "A", "Medium"),

        ("Which data structure stores key-value pairs?",
         "Set", "Tuple", "Dictionary", "List", "C", "Easy"),

        ("What is the result of 2 ** 3?",
         "5", "6", "8", "9", "C", "Easy"),

        ("Which keyword is used to create a context manager block?",
         "with", "using", "context", "manage", "A", "Medium"),

        ("What does isinstance() check?",
         "Object identity", "Object type membership",
         "Variable length", "Memory address", "B", "Medium"),

        ("Which statement stops a loop immediately?",
         "continue", "pass", "break", "return only", "C", "Easy"),

        ("Which module is commonly used to work with dates and times?",
         "calendar_only", "datetime", "timekeeper", "dateutils",
         "B", "Medium"),

        ("What does *args collect inside a function?",
         "Keyword arguments in a dictionary",
         "Extra positional arguments in a tuple",
         "Only integer arguments", "A list of local variables",
         "B", "Hard"),
    ],

    # ================= C++ =================

    "cpp": [
        ("Which header provides the string class?",
         "<iostream>", "<string>", "<cstring.h>", "<text>", "B", "Easy"),

        ("Which keyword is used to define a virtual function?",
         "virtual", "override", "dynamic", "abstract", "A", "Medium"),

        ("What does the break statement do inside a loop?",
         "Skips one iteration", "Ends the loop",
         "Restarts the loop", "Pauses the program", "B", "Easy"),

        ("Which operator accesses a member through a pointer to an object?",
         ".", "->", "::", "&", "B", "Medium"),

        ("Which function is used to get the size of an array in bytes?",
         "length()", "count()", "sizeof", "size()", "C", "Medium"),

        ("Which keyword can be used to prevent a virtual function from being overridden further?",
         "static", "sealed", "final", "const", "C", "Medium"),

        ("What is function overloading?",
         "Using the same function name with different parameter lists",
         "Calling a function repeatedly",
         "Deleting a function", "Making a function private",
         "A", "Medium"),

        ("Which container stores elements in a sequence and supports dynamic resizing?",
         "map", "vector", "set", "pair", "B", "Easy"),

        ("Which header provides the vector container?",
         "<vector>", "<array>", "<list.h>", "<container>", "A", "Easy"),

        ("What does the const keyword indicate for a variable?",
         "It is global", "It cannot be modified after initialization",
         "It is temporary", "It is private", "B", "Easy"),

        ("Which operator is used to allocate memory dynamically in C++?",
         "alloc", "new", "create", "malloc only", "B", "Medium"),

        ("Which operator releases memory allocated with new?",
         "remove", "free", "delete", "clear", "C", "Medium"),

        ("What is the purpose of a constructor?",
         "Initialize an object", "Destroy an object",
         "Return an integer", "Import a header", "A", "Easy"),

        ("Which special member function is called when an object is destroyed?",
         "Constructor", "Destructor", "Operator", "Initializer", "B", "Medium"),

        ("Which keyword is used to refer to the parent class?",
         "parent", "base", "super", "No general super keyword exists in C++",
         "D", "Medium"),

        ("Which STL container stores unique sorted keys?",
         "vector", "map", "queue", "stack", "B", "Medium"),

        ("Which algorithm function sorts a range?",
         "order()", "arrange()", "sort()", "sorted()", "C", "Medium"),

        ("Which symbol begins a preprocessor directive?",
         "$", "#", "@", "&", "B", "Easy"),

        ("What does nullptr represent?",
         "An integer zero", "A null pointer value",
         "An empty string", "A deleted variable", "B", "Medium"),

        ("Which concept allows one interface to represent different underlying forms?",
         "Encapsulation", "Polymorphism", "Compilation", "Iteration",
         "B", "Medium"),
    ],

    # ================= JAVA =================

    "java": [
        ("Which keyword is used to define a constant-like variable in Java?",
         "const", "final", "fixed", "constant", "B", "Easy"),

        ("Which method converts a string into an integer?",
         "Integer.parseInt()", "String.toInt()", "parse.Integer()",
         "int.convert()", "A", "Medium"),

        ("Which keyword is used to start exception handling?",
         "try", "catch", "throw", "finally", "A", "Easy"),

        ("Which keyword manually throws an exception?",
         "throws", "throw", "catch", "exception", "B", "Medium"),

        ("Which keyword declares that a method may pass an exception to its caller?",
         "throw", "throws", "try", "finally", "B", "Medium"),

        ("Which class is commonly used to read keyboard input?",
         "Printer", "Scanner", "ReaderInput", "Keyboard", "B", "Easy"),

        ("Which method returns the length of a Java string?",
         "size()", "length()", "count()", "getSize()", "B", "Easy"),

        ("Which property gives the number of elements in an array?",
         "size()", "length", "count()", "length()", "B", "Easy"),

        ("Which keyword makes a class member belong to the class rather than an instance?",
         "final", "static", "private", "abstract", "B", "Medium"),

        ("Which class is the root of Java's class hierarchy?",
         "Class", "Main", "Object", "System", "C", "Medium"),

        ("Which collection maintains insertion order and allows duplicates?",
         "HashSet", "ArrayList", "TreeSet", "HashMap", "B", "Medium"),

        ("Which interface is commonly used to define a task for a thread?",
         "Runnable", "Serializable", "Comparable", "Cloneable", "A", "Medium"),

        ("Which keyword prevents a class from being extended?",
         "static", "private", "final", "abstract", "C", "Medium"),

        ("Which operator checks whether two primitive values are equal?",
         "equals()", "==", "same()", "compare()", "B", "Easy"),

        ("Which method is used to start a new Thread?",
         "run()", "execute()", "start()", "begin()", "C", "Medium"),

        ("Which keyword is used to create an abstract method?",
         "virtual", "abstract", "interface", "native", "B", "Medium"),

        ("Which package is automatically imported in every Java source file?",
         "java.util", "java.io", "java.lang", "java.net", "C", "Medium"),

        ("Which loop is commonly used to iterate over an array without an index?",
         "enhanced for loop", "do-while only", "switch loop", "try loop",
         "A", "Easy"),

        ("Which interface allows objects to be compared for natural ordering?",
         "Runnable", "Comparable", "Serializable", "Iterable", "B", "Hard"),

        ("What does garbage collection primarily manage?",
         "Source code formatting", "Automatic memory reclamation",
         "Thread scheduling", "File permissions", "B", "Medium"),
    ],

    # ================= JAVASCRIPT =================

    "javascript": [
        ("Which method converts a string to uppercase?",
         "upper()", "toUpperCase()", "capitalize()", "uppercase()", "B", "Easy"),

        ("Which array method removes the first element?",
         "pop()", "shift()", "unshift()", "slice()", "B", "Easy"),

        ("Which array method adds an element at the beginning?",
         "push()", "shift()", "unshift()", "prepend()", "C", "Easy"),

        ("Which method returns the first element that matches a condition?",
         "filter()", "find()", "map()", "reduce()", "B", "Medium"),

        ("What does Promise.resolve() create?",
         "A rejected promise", "A fulfilled promise",
         "An ordinary array", "A callback function", "B", "Medium"),

        ("Which method handles a rejected Promise?",
         "then()", "catch()", "finallyOnly()", "reject()", "B", "Easy"),

        ("Which syntax creates a template literal?",
         "Single quotes", "Double quotes", "Backticks", "Parentheses", "C", "Easy"),

        ("Which operator checks both value and type equality?",
         "==", "===", "=", "!=", "B", "Easy"),

        ("Which DOM property can change the text content of an element?",
         "innerText", "src", "href", "valueOf", "A", "Easy"),

        ("Which method creates a new DOM element?",
         "document.makeElement()", "document.createElement()",
         "document.newElement()", "document.addElement()", "B", "Medium"),

        ("Which method prevents the default action of an event?",
         "stopEvent()", "preventDefault()", "cancel()", "stopDefault()", "B", "Medium"),

        ("Which array method combines all elements into a single value?",
         "map()", "filter()", "reduce()", "find()", "C", "Medium"),

        ("What does Array.isArray() check?",
         "Whether a value is an array",
         "Whether an array is empty",
         "Whether a value is a string",
         "Whether an array is sorted", "A", "Medium"),

        ("Which keyword is used to handle asynchronous functions with await?",
         "async", "defer", "promise", "wait", "A", "Easy"),

        ("What does fetch() commonly return?",
         "A Promise", "A string", "An HTML element", "A number", "A", "Medium"),

        ("Which browser storage keeps data after the browser is closed?",
         "sessionStorage", "localStorage", "Temporary memory", "Event storage",
         "B", "Medium"),

        ("Which method selects all elements matching a CSS selector?",
         "querySelector()", "getElementById()", "querySelectorAll()",
         "selectAll()", "C", "Medium"),

        ("What is the result of typeof null in JavaScript?",
         "null", "undefined", "object", "boolean", "C", "Hard"),

        ("Which operator provides optional property access?",
         "??", "?.", "&&", "::", "B", "Medium"),

        ("Which statement is used to export a value from an ES module?",
         "send", "export", "include", "publish", "B", "Medium"),
    ],

    # ================= C# =================

    "csharp": [
        ("Which keyword declares a variable whose type is inferred by the compiler?",
         "auto", "var", "dynamicType", "infer", "B", "Easy"),

        ("Which method converts a string to an integer?",
         "int.Parse()", "string.ToInt()", "Convert.String()", "Parse.Int()",
         "A", "Easy"),

        ("Which keyword is used to define an enumeration?",
         "enum", "enumeration", "list", "struct", "A", "Easy"),

        ("Which keyword is used to create a namespace?",
         "package", "namespace", "module", "group", "B", "Easy"),

        ("Which operator checks whether an object is compatible with a type?",
         "as", "is", "typeof", "instance", "B", "Medium"),

        ("Which keyword safely attempts a type conversion and returns null if it fails?",
         "is", "cast", "as", "convert", "C", "Medium"),

        ("Which collection stores elements as key-value pairs?",
         "List", "Queue", "Dictionary", "Stack", "C", "Easy"),

        ("Which keyword is used to define a method that can be overridden?",
         "virtual", "static", "sealed", "const", "A", "Medium"),

        ("Which keyword calls a base class constructor or member?",
         "parent", "super", "base", "thisbase", "C", "Medium"),

        ("Which property of a string gives its character count?",
         "Count", "Size", "Length", "Capacity", "C", "Easy"),

        ("Which method is commonly used to convert a string to lowercase?",
         "Lower()", "ToLower()", "lowercase()", "MakeLower()", "B", "Easy"),

        ("Which keyword is used to declare an asynchronous method?",
         "async", "await", "task", "parallel", "A", "Medium"),

        ("Which keyword waits for an asynchronous operation?",
         "async", "await", "wait", "yield", "B", "Medium"),

        ("Which type represents an operation that may produce a result asynchronously?",
         "Thread", "Task<T>", "Array", "Dictionary", "B", "Medium"),

        ("Which loop executes its body at least once?",
         "for", "while", "do-while", "foreach", "C", "Easy"),

        ("Which keyword prevents a class from being inherited?",
         "abstract", "sealed", "static", "readonly", "B", "Medium"),

        ("Which method compares two strings for equality?",
         "String.Compare()", "String.Equals()", "String.Match()",
         "String.Same()", "B", "Medium"),

        ("Which keyword is used to declare a structure?",
         "struct", "structure", "recordtype", "class", "A", "Easy"),

        ("Which interface allows an object to be enumerated?",
         "IDisposable", "IEnumerable", "IComparable", "ICloneable",
         "B", "Hard"),

        ("Which keyword is used to release unmanaged resources deterministically?",
         "using", "release", "delete", "remove", "A", "Medium"),
    ],
}


def seed_batch_two():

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
                added_count += 1

        db.session.commit()

        print("\n================================")
        print("BATCH 2 COMPLETED")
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

        print("\nBatch 2 finished successfully!")


if __name__ == "__main__":
    seed_batch_two()

