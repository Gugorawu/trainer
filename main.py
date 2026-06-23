import tkinter as tk
from tkinter import messagebox

TASKS = [
    {
        "question": "У отца Мэри есть 5 дочерей:\nЧача, Чече, Чичи, Чочо.\nКак зовут пятую дочь?",
        "type": "text",
        "answer": "Мэри",
        "explanation": "В условии сказано: «У отца Мэри» — значит, одну из дочерей уже назвали."
    },
    {
        "question": "Что тяжелее: 1 кг ваты или 1 кг кирпичей?",
        "type": "choice",
        "options": ["1 кг ваты", "1 кг кирпичей", "Одинаково", "Нельзя сравнить"],
        "answer": 2,
        "explanation": "И вата, и кирпичи весят по 1 кг — масса одинаковая."
    },
    {
        "question": "Сколько месяцев в году содержат 28 дней?",
        "type": "choice",
        "options": ["1 (февраль)", "2", "Все 12", "Ни одного"],
        "answer": 2,
        "explanation": "В каждом месяце есть 28 дней (минимум)."
    },
    {
        "question": "Чему равна сумма всех целых чисел от 1 до 100?",
        "type": "text",
        "answer": "5050",
        "explanation": "Формула Гаусса: (100 × 101) / 2 = 5050."
    },
    {
        "question": "Что из этого вы НЕ сможете увидеть в зеркале?",
        "type": "choice",
        "options": ["Свой нос", "Свои глаза", "Свой затылок", "Свои зубы"],
        "answer": 2,
        "explanation": "Зеркало отражает то, что перед ним. Затылок — сзади."
    },
    {
        "question": "Утка весит 2 кг плюс половина своего веса.\nСколько кг весит утка?",
        "type": "text",
        "answer": "4",
        "explanation": "2 + x/2 = x → x = 4 кг."
    },
    {
        "question": "Над полем летели страусы. Охотник выстрелил.\nЧто произошло?",
        "type": "choice",
        "options": ["Все улетели", "Один упал", "Ничего — страусы не летают", "Спрятались в норы"],
        "answer": 2,
        "explanation": "Страусы — нелетающие птицы."
    },
    {
        "question": "Через 10 лет мне будет в 3 раза больше лет,\nчем было 10 лет назад. Сколько мне лет?",
        "type": "text",
        "answer": "20",
        "explanation": "x + 10 = 3(x - 10) → x = 20."
    },
    {
        "question": "В комнате 3 лампочки, в коридоре 3 выключателя.\nМожно зайти в комнату 1 раз.\nКак узнать, какой выключатель к какой лампочке относится?",
        "type": "choice",
        "options": [
            "Включить первый, зайти, выключить, включить второй",
            "Включить первый на минуту, выключить,\nвключить второй, зайти в комнату",
            "Включить все три и зайти",
            "Это невозможно за 1 заход"
        ],
        "answer": 1,
        "explanation": "Горящая = 2-й выключатель, тёплая выключенная = 1-й, холодная = 3-й."
    },
    {
        "question": "В комнате горело 7 свечей. 2 погасли.\nСколько свечей осталось в комнате?",
        "type": "choice",
        "options": ["7", "2", "5", "0"],
        "answer": 1,
        "explanation": "5 догорели и исчезли, остались только 2 погасшие свечи."
    }
]


class LogicTrainer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Тренажёр логики")
        self.root.geometry("700x600")
        self.root.configure(bg="#f0f4f8")
        self.root.resizable(False, False)

        self.current = 0
        self.score = 0
        self.answered = set()

        self._build_ui()
        self._show_task(0)
        self.root.mainloop()

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#2c3e50", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(header, text="Тренажёр логики", font=("Arial", 20, "bold"),
                 bg="#2c3e50", fg="white").pack(expand=True)

        info = tk.Frame(self.root, bg="#f0f4f8", pady=10)
        info.pack(fill=tk.X, padx=20)

        self.progress_var = tk.DoubleVar()
        self.progress = tk.Canvas(info, height=12, bg="#ddd",
                                  highlightthickness=0, bd=0)
        self.progress.pack(fill=tk.X, pady=(0, 5))

        bottom = tk.Frame(info, bg="#f0f4f8")
        bottom.pack(fill=tk.X)

        self.counter_label = tk.Label(bottom, text="",
                                      font=("Arial", 11, "bold"),
                                      bg="#f0f4f8", fg="#2c3e50")
        self.counter_label.pack(side=tk.LEFT)

        self.score_label = tk.Label(bottom, text="Счёт: 0 / 0",
                                    font=("Arial", 11),
                                    bg="#f0f4f8", fg="#27ae60")
        self.score_label.pack(side=tk.RIGHT)

        card = tk.Frame(self.root, bg="white", relief=tk.RIDGE,
                        bd=2, padx=25, pady=25)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.question_label = tk.Label(card, text="",
                                       font=("Arial", 13),
                                       bg="white", fg="#2c3e50",
                                       justify=tk.LEFT,
                                       wraplength=600)
        self.question_label.pack(anchor=tk.W)

        self.answer_frame = tk.Frame(card, bg="white", pady=15)
        self.answer_frame.pack(fill=tk.BOTH, expand=True)

        self.var = tk.IntVar()
        self.entry_var = tk.StringVar()

        self.feedback_frame = tk.Frame(card, bg="white")
        self.feedback_label = tk.Label(self.feedback_frame, text="",
                                       font=("Arial", 11),
                                       bg="white",
                                       wraplength=600)
        self.feedback_label.pack()

        self.explanation_label = tk.Label(self.feedback_frame, text="",
                                          font=("Arial", 10, "italic"),
                                          bg="white", fg="#555",
                                          wraplength=600,
                                          justify=tk.LEFT)
        self.explanation_label.pack(pady=(5, 0))

        btn_frame = tk.Frame(self.root, bg="#f0f4f8", pady=15)
        btn_frame.pack(fill=tk.X)

        self.check_btn = tk.Button(btn_frame, text="Проверить",
                                   font=("Arial", 12, "bold"),
                                   bg="#2980b9", fg="white",
                                   padx=25, pady=6, bd=0,
                                   activebackground="#3498db",
                                   activeforeground="white",
                                   cursor="hand2",
                                   command=self._check_answer)
        self.check_btn.pack(side=tk.LEFT, padx=(20, 5))

        self.next_btn = tk.Button(btn_frame, text="Следующий вопрос →",
                                  font=("Arial", 12),
                                  bg="#95a5a6", fg="white",
                                  padx=20, pady=6, bd=0,
                                  activebackground="#bdc3c7",
                                  activeforeground="white",
                                  cursor="hand2",
                                  state=tk.DISABLED,
                                  command=self._next_task)
        self.next_btn.pack(side=tk.RIGHT, padx=(5, 20))

    def _show_task(self, index):
        task = TASKS[index]

        self.counter_label.config(text=f"Вопрос {index + 1} из {len(TASKS)}")
        self.score_label.config(text=f"Счёт: {self.score} / {len(self.answered)}")

        progress = (index) / len(TASKS) * 100
        if index in self.answered:
            progress = (index + 1) / len(TASKS) * 100
        self.progress.delete("all")
        w = self.progress.winfo_width() or 660
        self.progress.create_rectangle(0, 0, int(w * progress / 100),
                                       12, fill="#2ecc71",
                                       outline="", width=0)

        self.question_label.config(text=f"Задача {index + 1}.\n\n{task['question']}")

        for w in self.answer_frame.winfo_children():
            w.destroy()

        self.feedback_label.config(text="")
        self.explanation_label.config(text="")

        if task["type"] == "choice":
            self.var.set(-1)
            for i, opt in enumerate(task["options"]):
                rb = tk.Radiobutton(self.answer_frame,
                                    text=opt,
                                    variable=self.var,
                                    value=i,
                                    font=("Arial", 11),
                                    bg="white",
                                    activebackground="white",
                                    cursor="hand2",
                                    wraplength=580,
                                    justify=tk.LEFT,
                                    anchor=tk.W)
                rb.pack(anchor=tk.W, pady=2)
        else:
            self.entry_var.set("")
            tk.Entry(self.answer_frame,
                     textvariable=self.entry_var,
                     font=("Arial", 13),
                     width=30,
                     bd=2,
                     relief=tk.GROOVE).pack(anchor=tk.W, pady=5)

        self.check_btn.config(state=tk.NORMAL)
        self.next_btn.config(state=tk.DISABLED)

    def _check_answer(self):
        task = TASKS[self.current]
        correct = False

        if task["type"] == "choice":
            selected = self.var.get()
            if selected == -1:
                messagebox.showinfo("Внимание", "Выберите вариант ответа.")
                return
            correct = selected == task["answer"]
        else:
            user = self.entry_var.get().strip()
            if not user:
                messagebox.showinfo("Внимание", "Введите ответ.")
                return
            correct = user.lower() == task["answer"].lower()

        self.answered.add(self.current)
        if correct:
            self.score += 1
            self.feedback_label.config(text="Правильно! ✅",
                                       fg="#27ae60")
        else:
            expected = task["answer"]
            if task["type"] == "choice":
                expected = task["options"][task["answer"]]
            self.feedback_label.config(text=f"Неправильно ❌\nПравильный ответ: {expected}",
                                       fg="#e74c3c")

        self.explanation_label.config(text="Объяснение: " + task["explanation"])
        self.score_label.config(text=f"Счёт: {self.score} / {len(self.answered)}")
        self.check_btn.config(state=tk.DISABLED)

        if self.current < len(TASKS) - 1:
            self.next_btn.config(text="Следующий вопрос →",
                                state=tk.NORMAL)
        else:
            self.next_btn.config(text="Результат",
                                state=tk.NORMAL)

        progress = (self.current + 1) / len(TASKS) * 100
        w = self.progress.winfo_width() or 660
        self.progress.delete("all")
        self.progress.create_rectangle(0, 0, int(w * progress / 100),
                                       12, fill="#2ecc71",
                                       outline="", width=0)

    def _next_task(self):
        if self.current < len(TASKS) - 1:
            self.current += 1
            self._show_task(self.current)
        else:
            self._show_result()

    def _show_result(self):
        for w in self.answer_frame.winfo_children():
            w.destroy()
        for w in self.feedback_frame.winfo_children():
            w.destroy()

        percent = round(self.score / len(TASKS) * 100)

        grade = "Отлично!" if percent >= 90 else \
                "Хорошо!" if percent >= 70 else \
                "Неплохо." if percent >= 50 else \
                "Стоит потренироваться ещё."

        result_text = (
            f"Тест завершён!\n\n"
            f"Правильных ответов: {self.score} из {len(TASKS)}\n"
            f"Результат: {percent}%\n\n"
            f"{grade}"
        )

        self.question_label.config(text="")
        self.counter_label.config(text="Результат")
        self.score_label.config(text="")

        self.progress.delete("all")
        w = self.progress.winfo_width() or 660
        self.progress.create_rectangle(0, 0, w, 12,
                                       fill="#2ecc71",
                                       outline="", width=0)

        tk.Label(self.answer_frame, text=result_text,
                 font=("Arial", 16, "bold"),
                 bg="white", fg="#2c3e50",
                 justify=tk.CENTER).pack(expand=True, pady=30)

        self.feedback_label.config(text="")
        self.explanation_label.config(text="")

        self.check_btn.pack_forget()
        self.next_btn.config(text="Начать заново",
                             command=self._restart, state=tk.NORMAL)

    def _restart(self):
        self.current = 0
        self.score = 0
        self.answered.clear()

        self.check_btn.pack(side=tk.LEFT, padx=(20, 5))
        self.next_btn.config(text="Следующий вопрос →",
                             command=self._next_task)

        self._show_task(0)


if __name__ == "__main__":
    LogicTrainer()
