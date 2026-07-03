import sys
import os

u_unputs = []
if_test = []

if sys.argv[1] != "meow":
    print("errno No argument meow")
    sys.exit()

if len(sys.argv) < 3:
    print("""
░█▄█░█▀▀░█▀█░█░█
░█░█░█▀▀░█░█░█▄█
░▀░▀░▀▀▀░▀▀▀░▀░▀
""")
    print("meow v1.1")
    sys.exit()

if sys.argv[2] == "--help":
    print("""
░█▄█░█▀▀░█▀█░█░█
░█░█░█▀▀░█░█░█▄█
░▀░▀░▀▀▀░▀▀▀░▀░▀
""")
    print("meow v1.1")
    print("   help:                  --help")
    print("   docs:                  --docs")
    print("   russian documentation: --rudocs")
    print("   version:               --version")
    sys.exit()

if sys.argv[2] == "--docs":
    print("""
          Meow documentation 2026 by up-tester

   Usage
   Running a .mw file:
   meow file.mw
   Running a .mw file with a specific path:
   meow /path/to/file/file.mw

Commands
   inp <input text>
Prompts the user for input.
inp enter value <
If the string ends with the "<" symbol, this symbol marks the end of the input.
   {top_inp} - prints the last value entered via inp.

   say <text>
Prints text to the console.
say Hello

Substitution of the last entered value via inp is also supported:

   inp What is your name? <
   say Hello, {inp}!

   stop - immediately stops program execution. Everything after stop will not be executed.

   say Hello
   stop 
   say This will not be printed

   readfile <path>
Opens the specified file and reads its entire contents:
   readfile /path/to/file/file

   repeat <number> + say rep <text>
Repeats the output of the text the specified number of times. The repeat command must be followed by a line starting with say rep.

   repeat 3
   say rep Hello

   if <value>
Checks whether the specified value has appeared among all user responses entered via inp during the entire program execution. It does not print anything by itself; it only stores the check result True/False for subsequent say if / say else.

   inp What is your name?
   if Alex

   say if <text>
Prints text only if the last if check was true (True).

   if Alex 
   say if Hello, Alex

   say else <text>
Prints text only if the last if check was false (False).

   if Alex 
   say else You are not Alex

   Colors
At the end of a say, say if, or say else line, you can add col <color_name> to print the text in that color:

   say Error! col red
   say if Success! col green
   say else Failure col yellow

Available colors
Name
   red
   green
   yellow
   blue
   magenta
   cyan
   white
   black
""")
    sys.exit()

if sys.argv[2] == "--rudocs":
    print("""
    Meow документация 2026 от up-tester

   Использование 
   Запуск .mw файла:
   meow file.mw
   Запуск .mw файла с конкретным путем:
   meow /путь/к/файлу/file.mw

Команды 
   inp <текст ввода> 
Запрашивает ввод у пользователя. 
   inp введи значение <
Если строка заканчивается символом "<", этот символ обозначает конец текста. 
   {top_inp} - печатает последнее введенное значение inp.

   say <текст>
Печатает текст в консоль.
   say Привет

Также поддерживается подстановка последнего введенного значения через inp:

   inp Как тебя зовут? <
   say Привет, {inp}!

   stop - немедленно останавливает выполнение программы. Все, что после stop, не будет выполнено.

   say Привет
   stop 
   say Это не будет выведено

   readfile <путь>
Открывает указанный файл и читает его содержимое целиком:
   readfile /путь/к/файлу/файл

   repeat <число> + say rep <текст>
Повторяет вывод текста указанное количество раз. Команда repeat обязательно должна сопровождаться следующей строкой, начинающейся с say rep.

   repeat 3
   say rep Привет

if <значение>
Проверяет, встречалось ли указанное значение среди всех введенных пользователем ответов (через inp) за всё время выполнения программы. Сама по себе ничего не печатает, только сохраняет результат проверки True/False для последующих say if / say else.

   inp Как тебя зовут?
   if Алекс

   say if <текст>
Печатает текст, только если последняя проверка if была истинной (True).

   if Алекс 
   say if Привет, Алекс

   say else <текст>
Печатает текст, только если последняя проверка if была ложной (False).

   if Алекс 
   say else Ты не Алекс

   Цвета
В конце строки say, say if или say else можно добавить col <имя_цвета>, чтобы вывести текст этим цветом:

   say Ошибка! col red
   say if Успех! col green
   say else Неудача col yellow

Таблица доступных цветов
Имя
   red
   green
   yellow
   blue
   magenta
   cyan
   white
   black
""")
    sys.exit()

if sys.argv[2] == "--version":
    print("meow 1.1")
    sys.exit()

cols = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "black": "\033[30m",
}
res = "\033[0m"

arg = sys.argv[2]

if "/" in arg:
    pass
else:
    script_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    arg = os.path.join(script_dir, arg)

with open(arg, "r") as f:
    lines = f.readlines()

i = 0
while i < len(lines):
    line = lines[i].strip()
    
    if line.startswith("say if "):
        rest = line[7:]
        if " col " in rest:
            base, color_name = rest.rsplit(" col ", 1)
            color_name = color_name.strip()
            if color_name in cols:
                rest = f"{cols[color_name]}{base}{res}"
            else:
                rest = base
        if if_test and if_test[-1]:
            print(rest)
        i += 1
    
    elif line.startswith("say else "):
        rest = line[9:]
        if " col " in rest:
            base, color_name = rest.rsplit(" col ", 1)
            color_name = color_name.strip()
            if color_name in cols:
                rest = f"{cols[color_name]}{base}{res}"
            else:
                rest = base
        if if_test and if_test[-1] == False:
            print(rest)
        i += 1
    
    elif line.startswith("say "):
        rest = line[4:]
        if "{inp}" in rest and u_unputs:
            rest = rest.replace("{inp}", u_unputs[-1])
        if " col " in rest:
            base, color_name = rest.rsplit(" col ", 1)
            color_name = color_name.strip()
            if color_name in cols:
                rest = f"{cols[color_name]}{base}{res}"
            else:
                rest = base
        print(rest)
        i += 1
    
    elif line.startswith("inp "):
        raw_line = lines[i].rstrip("\n").rstrip("\r").lstrip()
        rest = raw_line[4:]
        if rest.endswith("<"):
            rest = rest[:-1]
        else:
            rest = rest.rstrip()
        u_u = input(rest)
        u_unputs.append(u_u)
        i += 1
    
    elif line.startswith("{top_inp}"):
        print(u_unputs[-1])
        i += 1
    
    elif line.startswith("stop"):
        break
    
    elif line.startswith("readfile "):
        open_f = line[9:]
        with open(open_f, "r") as file:
            print(file.read())
        i += 1
    
    elif line.startswith("repeat "):
        count = int(line[7:])
        i += 1
        n_line = lines[i].strip()
        if n_line.startswith("say rep "):
            text = n_line[8:]
            for _ in range(count):
                print(text)
            i += 1
    
    elif line.startswith("if "):
        rest = line[3:]
        if_test.append(rest in u_unputs)
        i += 1
    
    else:
        i += 1