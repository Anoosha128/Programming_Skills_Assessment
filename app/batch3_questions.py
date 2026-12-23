
from app import create_app
from app.models import db, Language, Question


QUESTION_BANK = {

    # ================= PYTHON =================

    "python": [
        ("What does the zip() function do?",
         "Sorts values", "Combines iterables element by element",
         "Removes duplicates", "Counts elements", "B", "Medium"),

        ("Which keyword is used to define a generator expression?",
         "generate", "yield", "No special keyword is required",
         "generator", "C", "Medium"),

        ("What does the dict.get() method return for a missing key without a default?",
         "0", "False", "None", "Error", "C", "Medium"),

        ("Which operator performs floor division?",
         "/", "//", "%", "**", "B", "Easy"),

        ("Which built-in function returns the absolute value?",
         "absolute()", "abs()", "positive()", "magnitude()", "B", "Easy"),

        ("What does the enumerate() function provide?",
         "Only values", "Only indexes", "Indexes and values",
         "Sorted values", "C", "Medium"),

        ("Which keyword is used to create a nested function?",
         "nested", "inner", "def", "function", "C", "Easy"),

        ("What does the pass statement do?",
         "Ends a loop", "Does nothing as a placeholder",
         "Skips the program", "Raises an exception", "B", "Easy"),

        ("Which method removes all items from a dictionary?",
         "remove()", "delete()", "clear()", "popall()", "C", "Easy"),

        ("What is a tuple in Python?",
         "A mutable sequence", "An immutable sequence",
         "A key-value collection", "A set of unique values", "B", "Easy"),

        ("Which module is used to generate pseudo-random numbers?",
         "math", "random", "numbers", "statistics", "B", "Easy"),

        ("What does the __str__ method provide?",
         "An object's readable string representation",
         "An object's memory address only",
         "A new object", "A class constructor", "A", "Medium"),

        ("Which keyword is used to check multiple conditions in sequence?",
         "elseif", "elif", "otherwise", "case", "B", "Easy"),

        ("What does list slicing [1:4] select?",
         "Indexes 1 through 4 inclusive",
         "Indexes 1, 2, and 3",
         "Indexes 0 through 4",
         "Only index 4", "B", "Medium"),

        ("Which function returns the sum of iterable numeric values?",
         "total()", "add()", "sum()", "plus()", "C", "Easy"),

        ("What is the purpose of __name__ == '__main__'?",
         "Checks whether a module is run directly",
         "Creates a main class",
         "Imports all functions",
         "Starts a loop", "A", "Medium"),

        ("Which method reads the entire contents of a file?",
         "read()", "readline()", "readbyte()", "get()", "A", "Easy"),

        ("Which exception is raised when converting invalid text to an integer?",
         "TypeError", "ValueError", "KeyError", "IndexError", "B", "Medium"),

        ("What does the @property decorator allow?",
         "Accessing a method like an attribute",
         "Creating a global variable",
         "Deleting a class",
         "Importing a module", "A", "Hard"),

        ("Which built-in function applies a function to each item of an iterable?",
         "filter()", "map()", "reduce()", "apply()", "B", "Medium"),
    ],

    # ================= C++ =================

    "cpp": [
        ("Which header provides the std::map container?",
         "<map>", "<vector>", "<stack>", "<queue>", "A", "Easy"),

        ("What does the continue statement do in a loop?",
         "Ends the loop", "Skips the current iteration",
         "Restarts the program", "Exits the function", "B", "Easy"),

        ("Which keyword declares a reference variable?",
         "ref", "&", "*", "reference", "B", "Medium"),

        ("Which operator is used to access a static class member?",
         ".", "->", "::", "#", "C", "Medium"),

        ("What is the purpose of a copy constructor?",
         "Creates an object from another object of the same class",
         "Deletes an object", "Converts a class to a function",
         "Allocates an array", "A", "Medium"),

        ("Which header provides std::queue?",
         "<queue>", "<stack>", "<map>", "<deque.h>", "A", "Easy"),

        ("What does the virtual keyword support?",
         "Compile-time comments", "Runtime polymorphism",
         "Memory allocation only", "Loop control", "B", "Medium"),

        ("Which keyword is used to handle an exception?",
         "try", "catch", "Both try and catch are used",
         "handle", "C", "Easy"),

        ("What does std::endl do?",
         "Ends the program", "Inserts a newline and flushes the stream",
         "Deletes a line", "Declares a variable", "B", "Medium"),

        ("Which container follows Last In, First Out?",
         "queue", "vector", "stack", "map", "C", "Easy"),

        ("Which container follows First In, First Out?",
         "stack", "queue", "set", "map", "B", "Easy"),

        ("What is the purpose of an initializer list in a constructor?",
         "Initialize members before the constructor body",
         "Create a loop", "Delete members",
         "Declare global variables", "A", "Medium"),

        ("Which keyword indicates that a member function does not modify the object?",
         "static", "const", "virtual", "final", "B", "Medium"),

        ("Which header provides std::unique_ptr?",
         "<memory>", "<utility>", "<pointer>", "<new>", "A", "Hard"),

        ("What does the auto keyword do in modern C++?",
         "Creates a pointer", "Deducts a variable's type",
         "Makes a variable global", "Declares an array", "B", "Medium"),

        ("Which operator is used to dereference a pointer?",
         "&", "*", "->", "::", "B", "Medium"),

        ("What is a namespace used for?",
         "Grouping names and avoiding naming conflicts",
         "Allocating memory", "Creating loops", "Sorting arrays", "A", "Medium"),

        ("Which algorithm checks whether a value exists in a sorted range?",
         "find()", "binary_search()", "sort()", "reverse()", "B", "Hard"),

        ("What does the explicit keyword commonly prevent?",
         "Implicit conversions through constructors",
         "Function overloading", "Inheritance",
         "Pointer creation", "A", "Hard"),

        ("Which C++ feature allows a function to have a default parameter value?",
         "Default arguments", "Virtual arguments",
         "Static arguments", "Pointer arguments", "A", "Medium"),
    ],

    # ================= JAVA =================

    "java": [
        ("Which keyword is used to define a package?",
         "namespace", "package", "module", "import", "B", "Easy"),

        ("Which method converts a string to lowercase?",
         "toLowerCase()", "lower()", "makeLower()", "caseLower()", "A", "Easy"),

        ("Which collection does not allow duplicate elements?",
         "ArrayList", "HashSet", "LinkedList", "Vector", "B", "Easy"),

        ("Which keyword is used to refer to a parent class?",
         "this", "parent", "super", "base", "C", "Medium"),

        ("Which method checks whether a string contains a sequence of characters?",
         "includes()", "contains()", "has()", "findText()", "B", "Easy"),

        ("Which class is commonly used to create a mutable sequence of characters?",
         "String", "StringBuilder", "Character", "Text", "B", "Medium"),

        ("Which keyword is used to explicitly implement an interface method?",
         "implements", "override", "@Override annotation",
         "extends", "C", "Medium"),

        ("What is method overriding?",
         "Defining a method in a subclass with a compatible signature",
         "Creating two methods with different parameters",
         "Deleting a method", "Making a method static", "A", "Medium"),

        ("Which method returns the number of elements in an ArrayList?",
         "length", "size()", "count()", "capacity()", "B", "Easy"),

        ("Which interface is the parent of the List interface?",
         "Collection", "Runnable", "Serializable", "Comparator", "A", "Medium"),

        ("Which keyword is used to define a lambda expression's arrow?",
         "->", "=>", "::", "==", "A", "Medium"),

        ("Which block is executed after try and catch, whether an exception occurs or not?",
         "final", "finally", "finish", "default", "B", "Easy"),

        ("Which method can be used to convert an integer to a string?",
         "Integer.toString()", "String.toInteger()",
         "int.toString()", "Convert.Integer()", "A", "Medium"),

        ("Which collection maintains elements in sorted order?",
         "HashSet", "TreeSet", "ArrayList", "LinkedList", "B", "Medium"),

        ("What does the transient keyword indicate?",
         "A field should be excluded from default serialization",
         "A method is temporary", "A class is abstract",
         "A variable is constant", "A", "Hard"),

        ("Which keyword is used to define a generic type parameter?",
         "generic", "template", "A type parameter such as T",
         "var", "C", "Medium"),

        ("Which method is called when a thread's run method executes?",
         "start()", "run()", "begin()", "execute()", "B", "Medium"),

        ("Which class represents a date without a time in modern Java?",
         "DateOnly", "LocalDate", "CalendarDate", "SimpleDate", "B", "Medium"),

        ("Which operator is used for a method reference?",
         "::", "->", ".", "=>", "A", "Hard"),

        ("What does the synchronized keyword help control?",
         "Access to shared resources between threads",
         "Class inheritance", "String formatting",
         "File naming", "A", "Hard"),
    ],

    # ================= JAVASCRIPT =================

    "javascript": [
        ("Which method converts an array into a string with a separator?",
         "join()", "split()", "concatOnly()", "merge()", "A", "Easy"),

        ("Which method returns the index of the first matching element?",
         "find()", "indexOf()", "searchAll()", "position()", "B", "Easy"),

        ("Which array method creates a shallow copy of part of an array?",
         "splice()", "slice()", "shift()", "sort()", "B", "Medium"),

        ("Which method changes the original array by removing or replacing elements?",
         "slice()", "map()", "splice()", "filter()", "C", "Medium"),

        ("Which value represents an intentional absence of an object value?",
         "undefined", "null", "NaN", "false", "B", "Easy"),

        ("What does Number.isNaN() check?",
         "Whether a value is exactly NaN",
         "Whether a value is a number string",
         "Whether a value is zero",
         "Whether a value is null", "A", "Medium"),

        ("Which method converts a number to a string?",
         "toString()", "toNumber()", "stringifyNumber()", "convertText()", "A", "Easy"),

        ("Which event is commonly triggered when a form is submitted?",
         "click", "submit", "load", "mouseover", "B", "Easy"),

        ("What does event.stopPropagation() do?",
         "Prevents the event from bubbling or capturing further",
         "Prevents the default browser action",
         "Deletes the event",
         "Reloads the page", "A", "Medium"),

        ("Which browser API can store data for the current tab session?",
         "localStorage", "sessionStorage", "cookieStoreOnly",
         "databaseStorage", "B", "Medium"),

        ("Which method can convert an iterable into an array?",
         "Array.from()", "Array.make()", "Array.convert()",
         "Array.createFrom()", "A", "Medium"),

        ("What does the spread syntax do with an iterable?",
         "Deletes its values", "Expands its elements",
         "Sorts its elements", "Converts it to JSON", "B", "Medium"),

        ("Which syntax is used for object destructuring?",
         "const [name] = person", "const {name} = person",
         "const (name) = person", "const <name> = person", "B", "Medium"),

        ("What does Promise.all() do?",
         "Waits for all input promises to fulfill, or rejects if one rejects",
         "Runs only the first promise",
         "Converts promises to callbacks",
         "Ignores rejected promises", "A", "Hard"),

        ("Which method runs a callback after every element in an array?",
         "forEach()", "filter()", "find()", "some()", "A", "Easy"),

        ("What does the some() array method return?",
         "A new array", "A boolean",
         "The first element", "The array length", "B", "Medium"),

        ("Which operator checks whether a property exists in an object or its prototype chain?",
         "has", "in", "exists", "contains", "B", "Medium"),

        ("What is a closure in JavaScript?",
         "A function with access to its lexical scope",
         "A closed browser tab", "A type of loop",
         "A Promise rejection", "A", "Hard"),

        ("Which keyword is used to define a class constructor?",
         "init", "constructor", "create", "classinit", "B", "Medium"),

        ("What does Object.keys() return?",
         "An array of an object's own enumerable property names",
         "An array of property values",
         "A JSON string", "A new object", "A", "Medium"),
    ],

    # ================= C# =================

    "csharp": [
        ("Which keyword is used to create a delegate?",
         "delegate", "event", "function", "callback", "A", "Medium"),

        ("Which keyword declares an event?",
         "signal", "event", "delegateEvent", "notify", "B", "Medium"),

        ("Which method converts a string to uppercase?",
         "Upper()", "ToUpper()", "MakeUpper()", "upperCase()", "B", "Easy"),

        ("Which collection stores items in Last In, First Out order?",
         "Queue", "Stack", "List", "Dictionary", "B", "Easy"),

        ("Which collection stores items in First In, First Out order?",
         "Stack", "Queue", "HashSet", "Dictionary", "B", "Easy"),

        ("Which keyword is used to handle exceptions?",
         "try", "catch", "Both try and catch are used",
         "error", "C", "Easy"),

        ("Which keyword is used to release resources automatically at the end of a scope?",
         "delete", "using", "release", "disposeOnly", "B", "Medium"),

        ("Which interface is commonly implemented to release unmanaged resources?",
         "IEnumerable", "IDisposable", "IComparable", "ICloneable",
         "B", "Medium"),

        ("Which method returns the number of elements in a List<T>?",
         "Length", "Count", "Size", "CapacityOnly", "B", "Easy"),

        ("Which keyword allows a method to be declared without an implementation in an abstract class?",
         "virtual", "abstract", "override", "sealed", "B", "Medium"),

        ("Which keyword can be used to pass an argument by reference?",
         "out", "ref", "Both ref and out", "pointer", "C", "Medium"),

        ("Which keyword indicates that a method returns no value?",
         "null", "empty", "void", "none", "C", "Easy"),

        ("Which LINQ method filters a sequence by a condition?",
         "Select()", "Where()", "OrderBy()", "GroupBy()", "B", "Medium"),

        ("Which LINQ method sorts a sequence in ascending order?",
         "Where()", "Select()", "OrderBy()", "First()", "C", "Medium"),

        ("Which keyword is used to declare a nullable value type?",
         "nullable", "?", "nulltype", "optional", "B", "Medium"),

        ("Which type is commonly used to represent an asynchronous operation without a result?",
         "Task", "Thread", "Action", "voidTask", "A", "Medium"),

        ("Which keyword creates an expression-bodied member?",
         "=>", "->", "::", "==", "A", "Medium"),

        ("Which method checks whether a string contains a substring?",
         "Has()", "Contains()", "Includes()", "Find()", "B", "Easy"),

        ("Which keyword is used to define a record type?",
         "record", "tuple", "structrecord", "data", "A", "Medium"),

        ("Which interface provides an enumerator for a collection?",
         "IDisposable", "IEnumerable", "IComparable", "IFormattable",
         "B", "Medium"),
    ],
}


def seed_batch_three():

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
        print("BATCH 3 COMPLETED")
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

        print("\nBatch 3 finished successfully!")


if __name__ == "__main__":
    seed_batch_three()

