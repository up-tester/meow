# Meow documentation 2026 by up-tester

## Usage

Running a `.mw` file:
```
meow file.mw
```

Running a `.mw` file with a specific path:
```
meow /path/to/file/file.mw
```

---

## Commands

### `inp <input text>`

Prompts the user for input.

```
inp enter value <
```

If the string ends with the `<` symbol, this symbol marks the end of the input.

### `{top_inp}`

Prints the last value entered via `inp`.

---

### `say <text>`

Prints text to the console.

```
say Hello
```

Substitution of the last entered value via `inp` is also supported:

```
inp What is your name? <
say Hello, {inp}!
```

---

### `stop`

Immediately stops program execution. Everything after `stop` will not be executed.

```
say Hello
stop
say This will not be printed
```

---

### `readfile <path>`

Opens the specified file and reads its entire contents:

```
readfile /path/to/file/file
```

---

### `repeat <number>` + `say rep <text>`

Repeats the output of the text the specified number of times. The `repeat` command must be followed by a line starting with `say rep`.

```
repeat 3
say rep Hello
```

---

### `if <value>`

Checks whether the specified value has appeared among all user responses entered via `inp` during the entire program execution. It does not print anything by itself; it only stores the check result (`True`/`False`) for subsequent `say if` / `say else`.

```
inp What is your name?
if Alex
```

---

### `say if <text>`

Prints text only if the last `if` check was true (`True`).

```
if Alex
say if Hello, Alex
```

---

### `say else <text>`

Prints text only if the last `if` check was false (`False`).

```
if Alex
say else You are not Alex
```

---

## Colors

At the end of a `say`, `say if`, or `say else` line, you can add `col <color_name>` to print the text in that color:

```
say Error! col red
say if Success! col green
say else Failure col yellow
```

### Available colors

| Name    |
|---------|
| red     |
| green   |
| yellow  |
| blue    |
| magenta |
| cyan    |
| white   |
| black   |
