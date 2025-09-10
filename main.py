import shlex
import os
import tkinter as tk
from tkinter import scrolledtext

def handle(a):
    l = shlex.split(a)

    cmd = ""
    if l:
        cmd = l[0]

    if cmd == "ls" or cmd == "cd":
        return " ".join(l)
    if cmd == "exit":
        root.quit()  # Закрываем GUI вместо exit()
        return ""

    return f"unknown command: {cmd}"

def on_submit():
    user_input = entry.get()
    if not user_input.strip():
        return

    # Обработка команды
    result = handle(user_input)

    # Вывод в поле вывода
    output_text.config(state=tk.NORMAL)
    output_text.insert(tk.END, f"> {user_input}\n")
    output_text.insert(tk.END, f"{result}\n")
    output_text.config(state=tk.DISABLED)

    # Очистка поля ввода
    entry.delete(0, tk.END)

    # Прокрутка вниз
    output_text.yview(tk.END)

# Создание главного окна
root = tk.Tk()
current_dir = os.getcwd()
root.title(f"Эмулятор — {current_dir}")

# Поле вывода (скроллируемое)
output_text = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=70, height=20, state=tk.DISABLED)
output_text.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

# Поле ввода
entry = tk.Entry(root, width=60)
entry.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

# Кнопка "Отправить"
submit_button = tk.Button(root, text="Отправить", command=on_submit)
submit_button.grid(row=1, column=1, padx=5, pady=5)

# Привязка клавиши Enter к отправке
entry.bind("<Return>", lambda event: on_submit())

# Настройка растягивания колонок
root.grid_columnconfigure(0, weight=1)

# Фокус на поле ввода
entry.focus_set()

# Запуск главного цикла
root.mainloop()

# Пасхалка