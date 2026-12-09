# Learn Python the Hard Way — practice reference for Exercises 01–52
# I am keeping my examples here in exercise order.
# The code is commented out so I can work on one exercise at a time.
# Introduction
# Course video: https://www.youtube.com/watch?v=xFH-77jNMwI
# Practice: Write one sentence about a Python task you want to do independently. Pick one previous program you needed help with. Keep both as a baseline to revisit after Exercise 52.
#
# Setup
# Course video: https://www.youtube.com/watch?v=wlJVOdmBuhs
# Practice: Open the project folder in VS Code. In Git Bash run `python --version` (try `py --version` if needed). Record which command reports Python 3. Use `pwd` and `ls` to locate the README.
#
# For each exercise, read the practice prompt, try the code, and make notes
# about what you expected and what happened.
#


# ====================================================================
# Exercise 01

# Exercise 1: A good first program
# Course video: https://www.youtube.com/watch?v=WPN_gksmLHo
# Practice: Write a script that prints two lines, exactly `Python practice` and `Day one`. Predict the output before running it. Change just the second message and rerun.
#
# ====================================================================

# print("Python practice")
# print("Day two")
# What I noticed: I changed the second print message, and only that line changed.

# ====================================================================
# Exercise 02

# Exercise 2: Comments and Pound Characters
# Course video: https://www.youtube.com/watch?v=8p_K9JjIu_Q
# Practice: Add a comment above your first print statement. Disable the second statement with a comment. Then put a # inside a quoted message and predict what prints.
#
# ====================================================================

# # Display a short message. This comment is ignored when Python runs the file.
# print("Practice #2")
# What I noticed: I commented out one print line, so it did not run.

# ====================================================================
# Exercise 03

# Exercise 3: Numbers and Math
# Course video: https://www.youtube.com/watch?v=S9q_2cJDwR8
# Practice: Calculate the total minutes for three 25-minute sessions and how many complete 20-minute blocks fit. Predict the difference between / and // for those numbers.
#
# ====================================================================

# print(25 * 3)
# print(75 // 20)
# print(75 % 20)
# print(75 / 20)
# What I noticed: // counts complete blocks, % gives the remainder, and / gives a fraction.

# ====================================================================
# Exercise 04

# Exercise 4: Variables and Names
# Course video: https://www.youtube.com/watch?v=DDZUKaq7cCo
# Practice: Store days and minutes_per_day in named variables. Calculate weekly minutes. Change only days from 5 to 4 and verify both totals.
#
# ====================================================================

# days = 5
# minutes_per_day = 30
# print(days * minutes_per_day)
# days = 4
# print(days * minutes_per_day)

# ====================================================================
# Exercise 05

# Exercise 5: More Variables and Printing
# Course video: https://www.youtube.com/watch?v=LH8J-DnvJaI
# Practice: Use an f-string to report a topic and a duration from variables. Change the duration and check that the sentence updates.
#
# ====================================================================

# topic = "Python"
# minutes = 30
# print(f"I studied {topic} for {minutes} minutes.")
# minutes = 45
# print(f"I studied {topic} for {minutes} minutes.")

# ====================================================================
# Exercise 06

# Exercise 6: Strings and Text
# Course video: https://www.youtube.com/watch?v=nOUVwkrr_r8
# Practice: Build a study update from two strings. Embed a variable in one, combine them, then explain where Python substitutes a value.
#
# ====================================================================

# name = "Fred"
# topic = "Python"
# first = f"{name} studied "
# second = topic + " today."
# print(first + second)

# ====================================================================
# Exercise 07

# Exercise 7: More Printing
# Course video: https://www.youtube.com/watch?v=PiZ0qjM3M4Q
# Practice: Assemble a word from separate letter strings. Print two parts on one line using the end argument, then remove that argument and compare.
#
# ====================================================================

# first = "Py"
# second = "thon"
# print(first, end="")
# print(second)
# print(first)
# print(second)

# ====================================================================
# Exercise 08

# Exercise 8: Printing, Printing
# Course video: https://www.youtube.com/watch?v=GMZTBHrJEcI
# Practice: Create a reusable four-slot template with str.format(). Fill it once with numbers and once with words. Predict what happens if a value is missing.
#
# ====================================================================

# template = "{} studied {} minutes in {} sessions; {} minutes total."
# print(template.format("Fred", 25, 3, 75))
# print(template.format("Alex", "twenty", "three", "many"))
# try:
#     print("{} {} {} {}".format("one", "two", "three"))
# except IndexError as error:
#     print(type(error).__name__, error)

# ====================================================================
# Exercise 09

# Exercise 9: Printing, Printing, Printing
# Course video: https://www.youtube.com/watch?v=mc_yHhTXUwY
# Practice: Print three days on separate lines using one string. Repeat with a triple-quoted string and compare spaces and line breaks.
#
# ====================================================================

# days = "Monday\nTuesday\nWednesday"
# print(days)
# print("---")
# print("""Monday
# Tuesday
# Wednesday""")

# ====================================================================
# Exercise 10

# Exercise 10: What was that?
# Course video: https://www.youtube.com/watch?v=uaL-BmoSPIs
# Practice: Print an indented checklist, a quoted title and a Windows-style path. Predict which backslashes will appear on screen.
#
# ====================================================================

# print("Study checklist:\n\t1. Read\n\t2. Practise")
# print('The title is "Python Basics"')
# print(r"C:\Users\Fred\learn-python")

# ====================================================================
# Exercise 11

# Exercise 11: Asking questions
# Course video: https://www.youtube.com/watch?v=CAQEm68mY2c
# Practice: Ask for a topic and the number of minutes studied. Echo both answers. Check the type of the minutes value.
#
# ====================================================================

# topic = input("What did you study? ")
# minutes = input("How many minutes? ")
# print(f"You studied {topic} for {minutes} minutes.")
# print(type(minutes).__name__)

# ====================================================================
# Exercise 12

# Exercise 12: Prompting people
# Course video: https://www.youtube.com/watch?v=J19mvC8hghE
# Practice: Move the questions inside input(). Convert the minutes to an integer and add five. Try 20 and then twenty and record the difference.
#
# ====================================================================

# topic = input("What did you study? ")
# minutes = int(input("How many minutes? "))
# print(f"{topic}: {minutes} minutes; five more is {minutes + 5}.")

# ====================================================================
# Exercise 13

# Exercise 13: Parameters, Unpacking, Variables
# Course video: https://www.youtube.com/watch?v=nVMxuqgfX7o
# Practice: Accept a topic and a filename from Git Bash using sys.argv. Try a missing argument and explain the final line of the error.
#
# ====================================================================

# import sys
# if len(sys.argv) != 3:
#     raise SystemExit("Usage: python main.py TOPIC FILENAME")
# topic = sys.argv[1]
# filename = sys.argv[2]
# print(f"Topic: {topic}; file: {filename}")

# ====================================================================
# Exercise 14

# Exercise 14: Prompting and passing
# Course video: https://www.youtube.com/watch?v=wR2fuirx_so
# Practice: Pass the learner name at launch. Ask for today's topic while the program runs. Show both values in a summary.
#
# ====================================================================

# import sys
# if len(sys.argv) != 2:
#     raise SystemExit("Usage: python main.py LEARNER_NAME")
# name = sys.argv[1]
# topic = input("What is today's topic? ")
# print(f"{name} studied {topic} today.")

# ====================================================================
# Exercise 15

# Exercise 15: Reading Files
# Course video: https://www.youtube.com/watch?v=UA7vYwGISmQ
# Practice: Create sample.txt with two lines. Read it once using a filename argument and again using a typed filename. Compare when the user supplies each name.
#
# ====================================================================

# from pathlib import Path
# import sys
#
# base = Path(__file__).parent
# sample = base / "sample.txt"
# sample.write_text("Variables\nStrings\n", encoding="utf-8")
#
# if len(sys.argv) > 1:
#     filename = sys.argv[1]
# else:
#     filename = input("Filename: ")
#
# print((base / filename).read_text(encoding="utf-8"))

# ====================================================================
# Exercise 16

# Exercise 16: Reading and Writing Files
# Course video: https://www.youtube.com/watch?v=NeXPLQV7iYI
# Practice: Write two study notes to a disposable practice file, read it back, then append a third. Explain what changed between write and append mode.
#
# ====================================================================

# from pathlib import Path
# path = Path(__file__).parent / "practice.txt"
# path.write_text("Variables\nStrings\n", encoding="utf-8")
# print(path.read_text(encoding="utf-8"))
# with path.open("a", encoding="utf-8") as file:
#     file.write("Functions\n")
# print(path.read_text(encoding="utf-8"))

# ====================================================================
# Exercise 17

# Exercise 17: More Files
# Course video: https://www.youtube.com/watch?v=JD1CHkHlqVI
# Practice: Copy a short text file into a new file. Verify equal contents and try an empty source file.
#
# ====================================================================

# from pathlib import Path
# base = Path(__file__).parent
# source = base / "source.txt"
# target = base / "copy.txt"
# source.write_text("One short note.\n", encoding="utf-8")
# target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
# print(source.read_bytes() == target.read_bytes())
# source.write_text("", encoding="utf-8")
# target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
# print(repr(target.read_text(encoding="utf-8")))

# ====================================================================
# Exercise 18

# Exercise 18: Names, Variables, Code, Functions
# Course video: https://www.youtube.com/watch?v=HuLrEzM5sis
# Practice: Define functions that take zero, one and two arguments. Call each and point out which names are parameters.
#
# ====================================================================

# def start():
#     print("Starting study")
# def study(topic):
#     print(f"Studying {topic}")
# def review(topic, minutes):
#     print(f"Reviewed {topic} for {minutes} minutes")
# start()
# study("Python")
# review("Python", 30)

# ====================================================================
# Exercise 19

# Exercise 19: Functions and Variables
# Course video: https://www.youtube.com/watch?v=fcUhZndqjBA
# Practice: Define a function that reports a session length. Call it with a number, a variable and an arithmetic expression that give the same result.
#
# ====================================================================

# def report(minutes):
#     print(f"Session length: {minutes} minutes")
# report(30)
# minutes = 30
# report(minutes)
# report(15 + 15)

# ====================================================================
# Exercise 20

# Exercise 20: Functions and Files
# Course video: https://www.youtube.com/watch?v=uT0TmdAIiEY
# Practice: Write functions to read one line and to rewind an open file. Read twice, rewind, then read again. Predict the three results.
#
# ====================================================================

# from pathlib import Path
# def read_line(file):
#     return file.readline()
# def rewind(file):
#     file.seek(0)
# path = Path(__file__).parent / "sample.txt"
# path.write_text("First\nSecond\n", encoding="utf-8")
# with path.open(encoding="utf-8") as file:
#     print(read_line(file), end="")
#     print(read_line(file), end="")
#     rewind(file)
#     print(read_line(file), end="")

# ====================================================================
# Exercise 21

# Exercise 21: Functions can return something
# Course video: https://www.youtube.com/watch?v=yZWWr6RCQG4
# Practice: Write a function that returns study minutes from hours. Use the return value in another calculation. Test 0 and 1.5 hours.
#
# ====================================================================

# def minutes_from_hours(hours):
#     return hours * 60
# for hours in (0, 1.5):
#     minutes = minutes_from_hours(hours)
#     print(hours, minutes, minutes + 10)

# ====================================================================
# Exercise 22

# Exercise 22: What do you know so far?
# Course video: https://www.youtube.com/watch?v=03ktbGkiLOU
# Practice: Make a glossary from your own code with five entries. For each give its meaning, a real example and a question you can answer without notes.
#
# ====================================================================

# glossary = {
#     "variable": "A name that refers to a value",
#     "string": "Text in quotes",
#     "function": "Reusable code defined with def",
#     "argument": "A value passed to a function",
#     "return": "A value sent back from a function",
# }
# for term, meaning in glossary.items():
#     print(f"{term}: {meaning}")

# ====================================================================
# Exercise 23

# Exercise 23: Read some code
# Course video: https://www.youtube.com/watch?v=NAyx14VQzs0
# Practice: Trace your earlier text-tokenizer or word-frequency script using two words. Record what happens to the input at each step before running it.
#
# ====================================================================

# def trace_words(text):
#     print("input:", repr(text))
#     words = text.lower().split()
#     print("lowercase words:", words)
#     counts = {}
#     for word in words:
#         if word in counts:
#             counts[word] = counts[word] + 1
#         else:
#             counts[word] = 1
#     print("counts:", counts)
# trace_words("Python python")

# ====================================================================
# Exercise 24

# Exercise 24: More Practice
# Course video: https://www.youtube.com/watch?v=SuxxAiw_4pY
# Practice: Combine a multiline study summary with a function returning three values. Unpack them and check each one independently.
#
# ====================================================================

# def study_summary():
#     return "Python", 2, 60
# topic, sessions, minutes = study_summary()
# summary = f"""Topic: {topic}
# Sessions: {sessions}
# Minutes: {minutes}"""
# print(summary)
# print(topic)
# print(sessions)
# print(minutes)

# ====================================================================
# Exercise 25

# Exercise 25: Even more practice
# Course video: https://www.youtube.com/watch?v=cvZwqjMnRDg
# Practice: Create a module with functions to split and sort words. Import it in a Python shell. Test a three-word string and an empty string.
#
# ====================================================================

# def split_words(text):
#     return text.split()
# def sort_words(text):
#     return sorted(split_words(text))
# if __name__ == "__main__":
#     for sample in ("pear apple plum", ""):
#         print(split_words(sample))
#         print(sort_words(sample))

# ====================================================================
# Exercise 26

# Exercise 26: Congratulations, take a test!
# Course video: https://www.youtube.com/watch?v=_DPvFHt-k8w
# Practice: Debug this two-line program, intended to print 30: line 1 is `minutes = "25"` and line 2 is `print(minute + 5)`. Fix one failure at a time and record both messages.
#
# ====================================================================

# minutes = "25"
# # First fix the misspelled variable name; then convert text to an integer.
# minutes = int(minutes)
# print(minutes + 5)

# ====================================================================
# Exercise 27

# Exercise 27: Memorizing Logic
# Course video: https://www.youtube.com/watch?v=KV7Ct34GaPM
# Practice: Build a truth table for two Boolean values using and, or and not. Predict every row before checking in Python.
#
# ====================================================================

# values = (False, True)
# print("A B | A and B | A or B | not A")
# for a in values:
#     for b in values:
#         print(a, b, "|", a and b, "|", a or b, "|", not a)

# ====================================================================
# Exercise 28

# Exercise 28: Boolean practice
# Course video: https://www.youtube.com/watch?v=tT6Y0a9EGJY
# Practice: Predict the values of `3 < 4 and 4 == 5` and `not (3 < 4 and 4 == 5)`. Show how you evaluated each part.
#
# ====================================================================

# first = 3 < 4
# second = 4 == 5
# combined = first and second
# print(first, "and", second, "=", combined)
# print("not combined =", not combined)

# ====================================================================
# Exercise 29

# Exercise 29: What if
# Course video: https://www.youtube.com/watch?v=J72UUAu0904
# Practice: Print a target-reached message when minutes is at least 30. Test 29, 30 and 31.
#
# ====================================================================

# for minutes in (29, 30, 31):
#     if minutes >= 30:
#         print(minutes, "Target reached")
#     else:
#         print(minutes, "Keep practising")

# ====================================================================
# Exercise 30

# Exercise 30: Else and If
# Course video: https://www.youtube.com/watch?v=Zsuogw90ICQ
# Practice: Use if, elif and else to classify sessions as zero minutes, under 30, or at least 30. Run the boundary cases 0, 29 and 30.
#
# ====================================================================

# for minutes in (0, 29, 30):
#     if minutes == 0:
#         label = "No study yet"
#     elif minutes < 30:
#         label = "Under 30 minutes"
#     else:
#         label = "At least 30 minutes"
#     print(minutes, label)

# ====================================================================
# Exercise 31

# Exercise 31: Making decisions
# Course video: https://www.youtube.com/watch?v=HxdmqKius6U
# Practice: Create a two-choice terminal menu. Make one option ask a follow-up question. Test each path and an unexpected choice.
#
# ====================================================================

# def show_menu(choice, topic="Python"):
#     if choice == "1":
#         return f"You chose to study {topic}."
#     if choice == "2":
#         return "You chose to review your notes."
#     return "Unknown choice."
# if __name__ == "__main__":
#     print("1 Study\n2 Review")
#     print(show_menu(input("Choose 1 or 2: "), input("Topic: ")))

# ====================================================================
# Exercise 32

# Exercise 32: Loops and Lists
# Course video: https://www.youtube.com/watch?v=TT6nSzmHZ40
# Practice: Loop over [25, 0, 40] and collect the positive durations in a new list. Predict the contents of both lists afterwards.
#
# ====================================================================

# durations = [25, 0, 40]
# positive = []
# for duration in durations:
#     if duration > 0:
#         positive.append(duration)
# print("original:", durations)
# print("positive:", positive)

# ====================================================================
# Exercise 33

# Exercise 33: While Loops
# Course video: https://www.youtube.com/watch?v=8mOuIBOauuo
# Practice: Ask for minutes until the learner types 0. Count completed entries. Test with 0 first and then with 5, 10, 0.
#
# ====================================================================

# def count_entries(values):
#     count = 0
#     for value in values:
#         if value == 0:
#             break
#         count += 1
#     return count
#
# if __name__ == "__main__":
#     count = 0
#     while True:
#         minutes = int(input("Minutes (0 to stop): "))
#         if minutes == 0:
#             break
#         count += 1
#     print("Completed entries:", count)

# ====================================================================
# Exercise 34

# Exercise 34: Accessing Elements of a List
# Course video: https://www.youtube.com/watch?v=LmwjowYrG28
# Practice: Use a list of four topics. Retrieve the first, third and last. Predict what happens when the index equals the list length.
#
# ====================================================================

# topics = ["Python", "Git", "Linux", "SQL"]
# print(topics[0])
# print(topics[2])
# print(topics[-1])
# try:
#     print(topics[len(topics)])
# except IndexError as error:
#     print(type(error).__name__, error)

# ====================================================================
# Exercise 35

# Exercise 35: Branches and Functions
# Course video: https://www.youtube.com/watch?v=x6oncXZ9DFM
# Practice: Write two small room functions for a text adventure. Use a choice in the first to reach the second. Record the route for each ending.
#
# ====================================================================

# def airlock(choice):
#     if choice == "enter":
#         return control_room()
#     return "You return to the station corridor."
# def control_room():
#     return "You reach the control room and launch the rescue pod."
# if __name__ == "__main__":
#     print(airlock(input("Enter or turn back? ").strip().lower()))

# ====================================================================
# Exercise 36

# Exercise 36: Designing and Debugging
# Course video: https://www.youtube.com/watch?v=jPauF_zr7As
# Practice: Sketch the paths through your adventure. Find an input that follows the wrong path, reproduce it and document the fix.
#
# ====================================================================

# def next_room(choice):
#     choice = choice.strip().lower()
#     if choice == "enter":
#         return "control"
#     return "corridor"
# # Bug found: comparing raw input without strip/lower rejects " ENTER ".
# # Fix: normalize before comparing.
# if __name__ == "__main__":
#     print(next_room(input("Choice: ")))

# ====================================================================
# Exercise 37

# Exercise 37: Symbol Review
# Course video: https://www.youtube.com/watch?v=UdsS2Rv8qzU
# Practice: Pick six symbols from your code, including =, == and :. Give an example of each and explain its job aloud.
#
# ====================================================================

# # = assigns; == compares; : starts a suite; () calls/groups; [] indexes/lists; . accesses an attribute.
# minutes = 30
# print(minutes == 30)
# if minutes > 0:
#     print(["Python"][0].upper())

# ====================================================================
# Exercise 38

# Exercise 38: Doing things to lists
# Course video: https://www.youtube.com/watch?v=88sQUsk2j1g
# Practice: Start with three pending tasks. Append a fourth, pop one and join the remaining names into one printable line. Track the list after each operation.
#
# ====================================================================

# tasks = ["read", "code", "review"]
# print(tasks)
# tasks.append("commit")
# print(tasks)
# removed = tasks.pop()
# print(removed, tasks)
# print(", ".join(tasks))

# ====================================================================
# Exercise 39

# Exercise 39: Dictionaries, Oh Lovely Dictionaries
# Course video: https://www.youtube.com/watch?v=HLzar1LUuK4
# Practice: Store study minutes by topic in a dictionary. Update an existing topic and look up a missing topic with a default. Verify both cases.
#
# ====================================================================

# minutes_by_topic = {"Python": 30, "Git": 15}
# minutes_by_topic["Python"] = 45
# print(minutes_by_topic["Python"])
# print(minutes_by_topic.get("Linux", 0))

# ====================================================================
# Exercise 40

# Exercise 40: Modules, Classes, and Objects
# Course video: https://www.youtube.com/watch?v=RP_1Ng52BRY
# Practice: Put a StudySession class in a module. Create two instances with different topics. Change one and check the other.
#
# ====================================================================

# class StudySession:
#     def __init__(self, topic, minutes):
#         self.topic = topic
#         self.minutes = minutes
#     def describe(self):
#         return f"{self.topic}: {self.minutes} minutes"
# first = StudySession("Python", 30)
# second = StudySession("Git", 15)
# first.topic = "Python functions"
# print(first.describe())
# print(second.describe())

# ====================================================================
# Exercise 41

# Exercise 41: Listening to speak Object Oriented
# Course video: https://www.youtube.com/watch?v=tMXj7VNasdA
# Practice: Use your StudySession code to explain class, instance, attribute and method in four sentences. Match every term to a line of code.
#
# ====================================================================

# from study_session import StudySession
# session = StudySession("Python", 30)
# print(session.describe())
# # class: StudySession is the blueprint.
# # instance: session is one object made from that class.
# # attribute: topic and minutes store data on that object.
# # method: describe() is a function attached to the class.

# ====================================================================
# Exercise 42

# Exercise 42: Is-a, has-a, Objects, and Classes
# Course video: https://www.youtube.com/watch?v=Ly8tdvrKccg
# Practice: Model a TimedSession that is a StudySession and a StudyLog that has sessions. Draw the two relationships and demonstrate one of each.
#
# ====================================================================

# from study_session import StudySession
# class TimedSession(StudySession):
#     def hours(self):
#         return self.minutes / 60
# class StudyLog:
#     def __init__(self):
#         self.sessions = []
#     def add(self, session):
#         self.sessions.append(session)
# timed = TimedSession("Python", 90)
# log = StudyLog()
# log.add(timed)
# print(timed.hours(), len(log.sessions))

# ====================================================================
# Exercise 43

# Exercise 43: Gothons from Planet Percal #25
# Course video: https://www.youtube.com/watch?v=5BVxf_hlg3U
# Practice: Design a small space-station adventure. List scenes and actions, then implement two scenes and an ending. Trace how the engine chooses the next scene.
#
# ====================================================================

# SCENES = {
#     "airlock": {
#         "text": "At the airlock. Type enter or retreat.",
#         "moves": {"enter": "bridge", "retreat": "end"},
#     },
#     "bridge": {
#         "text": "At the bridge. Type launch to rescue the crew.",
#         "moves": {"launch": "win", "retreat": "end"},
#     },
#     "win": {"text": "The crew is rescued. You win!", "moves": {}},
#     "end": {"text": "The mission ends.", "moves": {}},
# }
# def play(scene="airlock"):
#     print(SCENES[scene]["text"])
#     if scene == "win" or scene == "end":
#         return
#     choice = input("> ")
#     choice = choice.strip().lower()
#     if choice in SCENES[scene]["moves"]:
#         next_scene = SCENES[scene]["moves"][choice]
#         play(next_scene)
#     else:
#         print("I don't know that choice.")
#         play(scene)
# play()

# ====================================================================
# Exercise 44

# Exercise 44: Inheritance vs Composition
# Course video: https://www.youtube.com/watch?v=XnVfkAUY0iw
# Practice: Give two scenes a common parent method, override it in one, then give a scene a separate log object. Explain which behaviour each approach shares.
#
# ====================================================================

# class Scene:
#     def describe(self):
#         return "A scene in the station."
# class Bridge(Scene):
#     def describe(self):
#         return "The bridge: consoles glow."
# class EngineRoom(Scene):
#     pass
# class MissionLog:
#     def __init__(self):
#         self.entries = []
#     def record(self, message):
#         self.entries.append(message)
# bridge = Bridge()
# engine = EngineRoom()
# log = MissionLog()
# print(bridge.describe(), engine.describe())
# log.record("Entered bridge")
# print(log.entries)

# ====================================================================
# Exercise 45

# Exercise 45: You make a Game
# Course video: https://www.youtube.com/watch?v=VMC2OV0vyI8
# Practice: Design your own three-scene adventure. Implement a winning path, a retry and an ending. Record a sample playthrough.
#
# ====================================================================

# def play(choices):
#     rooms = {
#         "airlock": {"enter": "bridge", "wait": "retry"},
#         "bridge": {"launch": "win", "retreat": "retry"},
#         "retry": {"again": "airlock", "quit": "end"},
#         "win": {},
#         "end": {},
#     }
#     room = "airlock"
#     for choice in choices:
#         if room == "win" or room == "end":
#             break
#         room = rooms[room].get(choice, "retry")
#     return room
# print("Sample:", play(["enter", "launch"]))

# ====================================================================
# Exercise 46

# Exercise 46: A project skeleton
# Course video: https://www.youtube.com/watch?v=uc44PPV6JbE
# Practice: Organise a copy of your game into a Python package with a separate tests folder. Verify that you can import the game from the project root.
#
# ====================================================================

# # This exercise normally uses a separate game.py file.
# # The small game example is in Exercise 45 above.

# ====================================================================
# Exercise 47

# Exercise 47: Automated Testing
# Course video: https://www.youtube.com/watch?v=bjrm1tKxX3k
# Practice: Write automated tests for a valid scene transition, an unknown command and an ending. Introduce one deliberate mistake and confirm that the matching test fails.
#
# ====================================================================

# from game import next_scene
# def test_valid_transition():
#     assert next_scene("airlock", "enter") == "bridge"
#
# def test_unknown_command_stays_put():
#     assert next_scene("airlock", "xyz") == "airlock"
#
# def test_ending():
#     assert next_scene("bridge", "launch") == "win"

# ====================================================================
# Exercise 48

# Exercise 48: Advanced User Input
# Course video: https://www.youtube.com/watch?v=TlZON3Xta7s
# Practice: Build a scanner that turns walk north and take 2 into labelled word or number tokens. Include an unknown-word case and write expected results first.
#
# ====================================================================

# def scan(text):
#     tokens = []
#     for word in text.split():
#         if word.isdigit():
#             tokens.append(("number", int(word)))
#         elif word in ["walk", "north", "take", "key", "south"]:
#             tokens.append(("word", word))
#         else:
#             tokens.append(("error", word))
#     return tokens
# if __name__ == "__main__":
#     sample = "walk north"
#     print(sample, "=>", scan(sample))
#     sample = "take 2"
#     print(sample, "=>", scan(sample))
#     sample = "fly west"
#     print(sample, "=>", scan(sample))

# ====================================================================
# Exercise 49

# Exercise 49: Making Sentences
# Course video: https://www.youtube.com/watch?v=aJh0uL0qptI
# Practice: Feed the scanner output into a parser that recognises a verb and an object. Test a valid instruction, a missing verb and an unexpected token.
#
# ====================================================================

# from scanner import scan
# def parse(tokens):
#     if len(tokens) != 2:
#         return ("error", "expected verb and object")
#     verb, obj = tokens
#     if verb[0] != "word" or verb[1] not in ["walk", "take"]:
#         return ("error", "invalid verb")
#     if obj[0] == "error":
#         return ("error", "unknown token")
#     return ("command", verb[1], obj[1])
# if __name__ == "__main__":
#     text = "walk north"
#     print(text, parse(scan(text)))
#     text = "north"
#     print(text, parse(scan(text)))
#     text = "fly west"
#     print(text, parse(scan(text)))

# ====================================================================
# Exercise 50

# Exercise 50: Your First Website
# Course video: https://www.youtube.com/watch?v=zlDtSUn2XDA
# Practice: Create a local Flask page that shows the name of your game using a template. Verify the page in your browser and test an unknown URL.
#
# ====================================================================

# from flask import Flask, render_template
# app = Flask(__name__)
# @app.route("/")
# def home():
#     return render_template("index.html", game_name="Station Rescue")
#
# if __name__ == "__main__":
#     app.run(debug=True)

# ====================================================================
# Exercise 51

# Exercise 51: Getting Input from a Browser
# Course video: https://www.youtube.com/watch?v=LzTdCFIyWog
# Practice: Create a form for a player name. Show the submitted name on a response page. Test the initial page, a valid submission and an empty submission.
#
# ====================================================================

# from flask import Flask, render_template, request
# app = Flask(__name__)
# @app.route("/", methods=["GET", "POST"])
# def home():
#     name = None
#     error = None
#     if request.method == "POST":
#         name = request.form.get("player_name", "").strip()
#         if not name:
#             error = "Please enter a name."
#     return render_template("index.html", name=name, error=error)
#
# if __name__ == "__main__":
#     app.run(debug=True)

# ====================================================================
# Exercise 52

# Exercise 52: The Start of your Web Game
# Course video: https://www.youtube.com/watch?v=_bRLj0ltyfA
# Practice: Bring the scene logic from Exercise 43 into your Flask app. Store progress between requests, play from start to finish, and test restart and invalid moves.
#
# ====================================================================

# from flask import Flask, render_template, request, session, redirect, url_for
# from game import SCENES
# app = Flask(__name__)
# app.secret_key = "change-this-for-local-practice"
# @app.route("/", methods=["GET", "POST"])
# def home():
#     if request.method == "POST":
#         session["room"] = "airlock"
#         return redirect(url_for("game"))
#     return render_template("start.html")
# @app.route("/game", methods=["GET", "POST"])
# def game():
#     room = session.get("room", "airlock")
#     message = ""
#     if request.method == "POST":
#         choice = request.form.get("choice", "").strip().lower()
#         next_room = SCENES.get(room, {}).get("moves", {}).get(choice)
#         if next_room:
#             session["room"] = next_room
#         else:
#             message = "That move is not available."
#         room = session.get("room", room)
#     return render_template(
#         "game.html",
#         room=room,
#         text=SCENES[room]["text"],
#         message=message,
#         moves=SCENES[room]["moves"],
#     )
# @app.post("/restart")
# def restart():
#     session.clear()
#     return redirect(url_for("home"))
# if __name__ == "__main__":
#     app.run(debug=True)
