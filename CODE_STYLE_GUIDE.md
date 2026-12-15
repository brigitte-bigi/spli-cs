# Code style guide

## General rules

### Base coding rules

The base rules are in PEP8 Style Guide: <https://peps.python.org/pep-0008/>.

All specific rules below replace the corresponding base rules. For any subject 
not mentioned below, please refer to the base.

### Commit message

A correct commit message must therefore be structured as:
`name.of.module: Action message`
where Action includes but is not limited to "added", "fixed", "cleaned", "removed".
Example: 
```
sppas.src.annotations.Cuedpseech.whenhend: Fixed test for the model 4 -- custom rules.
\n\nA long description is welcome explaining the reason(s) of these changes but
not the changes themselves.
```

### Naming

- General class names are in Pascal Case. Example: `class WorkerOnSomething:`.
- SPPAS integrated class names are in CamelCase. Example: `class sppasWorkerOnSomething:`
- Function names are Snake Cases: all words lowercase separated by underscores. Example `def work_hard():`
- Variable names and objects are Snake Cases: all words lowercase separated by underscores,
   and must express their use more than their type. Example `work_hard = True`. Exceptions: 
   local iterators variables like i, j, k.
- Constants are Upper Case with Underscores. Example: `MSG_HELLO = _("Hello")`.
- Files that define a class should have the same name as the class but in Snake Case;
   and it should contain only one class. Example: `worker_on_something.py`. Abbreviations are 
   allowed. Example: `worker_on_sth.py`.

### Formatting

- Special characters like page break must be avoided.
- Indentation must use 4 spaces everywhere.
- Two blocks of code which do not do the same thing are separated by a blank line; a
  check which ends a function early is such a block.

### Commenting

Comments are in American English. 
Consider a comment to be like a sentence: it starts with an uppercase,
it contains a verb, and it explains something that is not obvious when reading the lines
of code. The sentences should be in the passive voice, so they do not use 'you' or 'we'.

There can never be too many comments in a program! However, tricky code should not be 
commented on but rewritten! In general, the use of comments should be minimized through
appropriate naming choices and an explicit logical structure.

### Architecture

A package is a folder of Python files; its `__init__.py` file makes it a package.

- The documentation of a package is written in a `README.md` file, in the folder of the
  package: it describes what the package holds. The `__init__.py` file never holds this
  documentation.
- A text file of fewer than 10 lines has no license header.


## Python Programming Language


### Documentation Strings

The base rules are in PEP257 Style Guide: <https://peps.python.org/pep-0257/>.

All specific rules below replace the corresponding base rules. For any subject 
not mentioned below, please refer to the base.

### Type Hints

The base rules are in PEP484 Style Guide: <https://peps.python.org/pep-0484/>.

All specific rules below replace the corresponding base rules. For any subject 
not mentioned below, please refer to the base.


## SPPAS specific rules

### Coding rules

- Limit all lines to a maximum of 119 characters.
- Do not use in-line comments.
- For type hints, **do not use 'typing' library**.
- Do not use property decorator. Use "property" function instead.

- Always explicit what is compared to what. Do not use 'not'. Examples:
```python
>>> # Correct -- also because it makes everything clear:
>>> # if boolean
>>> if greeting is False:
>>>     pass
>>> # if int
>>> if greeting == 0:
>>>     pass
>>> # if string
>>> if greeting == '0':
>>>     pass
>>> # if None
>>> if greeting is None:
>>>     pass
>>> # if list, tuple or dict
>>> if len(greeting) == 0:
>>>    pass

>>> # Wrong because it's too confusing and can induce an error:
>>> if greeting: 
>>>    pass
>>> if not greeting:
>>>    pass
```

### Documentation Strings

- The short summary is limited to 79 characters. It starts with an uppercase and ends with a dot.
- Markdown syntax can be used but is limited to `markdown2` support.
- An extra blank-line must be added before closing.
- Notice that there's a space after 'param' but both 'return', 'raises' and 'example' are surrounded by ":".

Example:

```python
>>>def add(a: int, b: int) -> int:
>>>"""Return the sum of two integers.

   It checks the types of given parameters and return their sum if both are integers.
   
   :example:
   >>> add(3, 4)
   7
   >>> add(3, -4)
   -1
   >>> add('3', 4)
   TypeError("First parameter is not an int")
   
   :param a: (int) First value to be added
   :param b: (int) Second value to be added
   :raises: TypeError: First parameter is not an int
   :raises: TypeError: Second parameter is not an int
   :return: (int) The sum of the given parameters

   """
```

See ClammingPy for additional details and examples: <https://clamming.sourceforge.io/>.

### Style Adaptations Explained

The author of the SPPAS has a visual impairment, and these modifications 
to standard coding guidelines are aimed at enhancing code readability and 
accessibility.

While the general principles of PEP8, PEP257, and PEP484 are followed, 
certain adjustments are made to accommodate specific needs related to 
visual clarity, for example:

- Avoiding the 'typing' Library: The use of type hints from the 'typing' 
  library is deliberately avoided as they tend to clutter the code, making 
  declarations more difficult to read. By removing this layer of complexity,   
  the code remains clear and manageable, allowing for faster comprehension 
  and easier maintenance.
- Explicit Comparisons: The preference for explicit comparisons (e.g., if 
  greeting == 0: instead of if greeting:) is designed to minimize ambiguity.
  This makes the logical flow of the code more apparent, reducing the 
  cognitive load when navigating through conditions and comparisons.
- Line Length Limit: A line length of 119 characters is permitted, slightly 
  longer than PEP8’s recommendation of 79. This provides more flexibility, 
  reducing unnecessary line breaks while still maintaining readability on 
  modern wide-screen displays.

These adaptations are essential for maintaining efficient and accessible
coding practices while adhering to the general spirit of Python's style 
guidelines. They ensure that the code remains functional and clean, while 
also addressing the specific needs of developers with visual impairments.


## spli:cs specific rules

The rules below complete the previous ones for the code of spli:cs. The class
`splicsLevel`, in `splics/src/activities/level.py`, and its tests, in
`tests/test_level.py`, follow all of them: read them before writing a class.

### Files and classes

- A text file of 10 lines or more starts with the license header of the project, as
  `level.py` does: the fields `:filename:`, `:author:`, `:contact:` and `:summary:`, then
  the notice of the GNU Affero General Public License.
- A line of dashes separates the imports from the class.
- Every class of spli:cs takes the prefix `splics`: `class splicsLevel:`. The test class
  of a class takes its name without the prefix: `class TestLevel(unittest.TestCase):`.
- Inside a class, the constructor comes first, then the public methods, then the private
  methods, then the methods that override those of Python. Each group has a title between
  two lines of dashes (`# Public methods`, `# Private methods`, `# Overrides`), and a line
  of dashes separates each method from the next one.

### Attributes

- Every attribute is private: its name starts with two underscores (`self.__level`).
- A caller reads an attribute through its get function (`get_level()`), never through a
  property.
- A mutable attribute has no get function: it is never returned.
- An attribute which never changes after the creation of the object has no set function.
- Every attribute is created in the constructor, under a comment which says what it is
  for, where its value comes from, and whether it can change:

```python
>>> # The key of the level, by which the other classes refer to it, and
>>> # which orders the levels from the easiest to the hardest.
>>> # It is given at the creation, and never changes.
>>> self.__level = level
```

### Checking values and raising errors

- Every value that a method receives is checked before anything is stored or changed: a
  refused value leaves the object as it was, or creates no object.
- The type is checked first, then the value: a value of a wrong type raises `TypeError`,
  and a value out of its domain raises `ValueError`.
- A type is compared exactly, with `type(level) is not int`: `isinstance()` would accept a
  boolean as an integer, since Python derives `bool` from `int`.
- The domain of each value is stated and checked: a key is an integer, positive or zero,
  never a negative number, a float or a boolean.
- The message of an error says what was expected, and what was received:
  `f"Given level must be an integer. Got '{type(level)}' instead."`.

### Closed sets of values

- A closed set of values is held by a frozen class, as `splicsLevelLabel` in
  `level_label.py` and the classes of `splics/core/splicssg.py`, never by a tuple or a
  list of strings, nor by a class which extends `Enum`: a frozen class takes less memory,
  and its members are read faster.

The two were measured with the five labels of the difficulty levels, on Python 3.14:

| Measure                             | `Enum`             | Frozen class |
|-------------------------------------|--------------------|--------------|
| Memory, at the creation             | 4511 to 4791 bytes | 3880 bytes   |
| Reading a member                    | 88 ns              | 23 ns        |
| Checking that a value is a member   | 179 ns             | 161 ns       |

The check is faster only if `__contains__` refuses a value which is not a string, then
searches the values of the dictionary: a loop over the dictionary which skips
`_is_frozen` takes 264 to 313 ns, longer than `Enum`.

- Each value is a member of the frozen class, read by its name
  (`splics_level_labels.easy`). The class refuses to set, change or delete a member once
  it is created. Its members are constants, which the rules on attributes do not concern.
- The file of a frozen class creates its single instance, which the other classes use:
  `splics_level_labels = splicsLevelLabel()`.
- The frozen class defines `__contains__`, so that a value received from a caller is
  checked with `in`: `if label not in splics_level_labels:`.
- A closed set of values carries no order of its own. When the objects that hold its
  values are ordered, the order is carried by one of their attributes, and the
  comparisons belong to their class: the levels are compared by their keys, and their
  labels are never compared.

### Comparisons

- A class whose objects are ordered defines `__lt__`, `__le__`, `__gt__`, `__ge__` and
  `__eq__`, all on the same attribute. Python derives `__ne__` from `__eq__`.
- A class which defines `__eq__` also defines `__hash__`, on the same attribute: Python
  removes the hash of a class that defines `__eq__`, and its objects could no longer be
  items of a set, or keys of a dictionary.
- A comparison with an object of another type returns `NotImplemented`. Python then
  raises `TypeError` for an order, and answers `False` for an equality.

### Documentation strings and comments

- The docstring of a class says what its objects are, the role they play in the
  application, what never changes in them, and how they are compared. It ends with an
  example.
- The docstring of a method gives, after its summary, a paragraph for what the summary
  does not say, if anything: the particular cases, and the refusals. Then come, in this
  order, the fields that apply to the method:
  - `:example:`, with the normal case and each refusal; an error is written as
    `ValueError("Given level must be a positive or zero integer. Got '-1' instead.")`;
  - `:param name: (type)`, followed by the meaning of the value and its domain;
  - `:raises:`, one line for each error that the caller can receive, even when Python
    raises it after a `NotImplemented`;
  - `:return: (type)`, followed by the meaning of the value returned.
- What is not finished is said by a `# TODO:` comment, which says what remains to do,
  and how: the code never looks finished when it is not.

```python
>>> # TODO: The name of a level is to be shown in the language of the
>>> #       interface: it is to be taken from the translation of its value,
>>> #       in a .po file, with gettext.
```

- A comment explains every check whose reason is not obvious when reading it:

```python
>>> # The type is compared exactly, so that a boolean, which Python
>>> # derives from int, is refused as a key.
>>> if type(level) is not int:
```

### Tests

- The tests stand in `tests/`, at the root of the repository. They are written with the
  standard module `unittest`, and run with `python -m unittest discover -s tests`.
- Each class has one test class, in a file named after the file of the class:
  `tests/test_level.py` for `level.py`.
- Each method, the constructor, the protected methods and the methods that override those
  of Python included, has one test method, and one only, named after it: `test_init`,
  `test_get_level`, `test_lt`.
- A test method checks the normal case, each refusal and the error it raises, the limits
  of the domain (zero for a key), and the values that a careless check would accept (a
  boolean for an integer, a string which is not one of the members of a frozen class).
- The docstring of a test method states the behavior it checks, and a comment introduces
  each group of assertions.
- The data that several test methods use is built by a private method of the test class.
- The coverage of the tests is measured with `coverage`:
  `python -m coverage run -m unittest discover -s tests`, then
  `python -m coverage report -m`, which lists the lines that no test runs.
- The tests are checked with `mutmut`, which changes the code, one small change at a time,
  and runs the tests on each changed version: a change that no test detects shows a case
  that the tests do not check, and a test is written for it.


## Javascript Programming Language

### General Guidelines

As in Python, code readability and reusability are top priorities. Code should 
be designed to be clear, maintainable, and generic to facilitate reuse across 
different contexts. Object-oriented programming (OOP) is strongly encouraged 
to structure and modularize the code effectively.  

All functions, methods, and classes must include well-written docstrings to 
document their purpose, parameters, and return values.

### Coding Rules

- **Use Object-Oriented Programming**: Encapsulate functionality in classes or modules. Avoid global variables.
- **Consistent Naming Convention**: 
  - Classes: PascalCase (e.g., `class DataManager`).
  - Functions, variables, and methods: camelCase (e.g., `fetchData`).
  - Constants: UPPER_SNAKE_CASE (e.g., `DEFAULT_TIMEOUT`).
- **Max Line Length**: Limit all lines to 119 characters.
- **Comments**: Write concise comments in American English. Explain the "why," not the "how."
- **Error Handling**: Provide feedback when objects or elements are not found. 
- **Explicit Comparisons**: Avoid implicit truthy or falsy comparisons. Example:

```javascript
// Correct:
if (items.length === 0) { /* handle empty case */ }
if (user === null) { /* handle null case */ }
if (isActive === true) { /* handle active case */ }

// Wrong:
if (!items) { /* unclear */ }
if (user) { /* unclear */ }
if (isActive) { /* unclear */ }
```


#### Example of Bad Practice

Avoid writing code that is unclear, difficult to debug, or silently makes 
decisions, like this:

```javascript
// Wrong -- unclear logic, silent decisions:
document.querySelector('input[name="general_condition"]:checked')?.value === 'true' || true;
```

This code lacks readability, hides the logic behind the condition, and silently
defaults to true without notifying the user when the expected element is not 
found. Instead, you should explicitly handle the logic and provide feedback 
when issues occur:

```javascript
// Correct -- explicit logic, feedback provided if error:
let value = true;
const input = document.querySelector('input[name="general_condition"]:checked');

if (input === null) {
    console.error('Input not found: general_condition. Set to default: true.');
} else {
    ...
}
```

### Formating

- Use 4 spaces for indentation.
- Use single quotes (') unless double quotes are required.
- End statements with semicolons (;).
- Avoid hardcoding; use constants or configuration variables.
- Favor modular design with ES6 modules.
- Handle errors gracefully using try...catch blocks.
- Reuse code with generic, well-tested utilities.
- Leverage modern syntax (e.g., let, const, template literals, destructuring).


### Commenting and docstrings

Use JSDoc format for documentation. Write in American English. 
Use full sentences, starting with an uppercase letter and ending with a 
period. Explain why the code exists, not what it does (this should be clear 
from the code itself). Avoid over-commenting; instead, strive for clear and 
self-explanatory code.

Example of a well-documented function:

```javascript
/**
 * Fetch data from a given API endpoint.
 *
 * This function sends an HTTP GET request to the specified URL and
 * processes the JSON response. If the request fails, an error is logged.
 *
 * @param {string} url - The API endpoint to fetch data from.
 * @returns {Promise<Object>} The JSON response data.
 * 
 */
async function fetchData(url) {
...
}

```



