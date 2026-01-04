import requests
import json
from tkinter import *
from tkinter import messagebox as mb
from tkinter import ttk


def update_b_label(event):
    code=b_combobox.get()
    name=cur[code]
    b_label.config(text=name)


def exchange():
    b_code=b_combobox.get()

    if b_code:
        try:
            response = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={b_code}&vs_currencies=usd")
            data = response.json()
            if b_code in data:
                exchange_rate = data[b_code]["usd"]
                b_name = cur[b_code]
                mb.showinfo("Курс обмена криптовалюты", f"Курс: {exchange_rate:.2f} долларов за 1 {b_name}")
            else:
                mb.showerror("Ошибка!", f"Криптовалюта {b_code} не найдена!")
        except Exception as e:
            mb.showerror("Ошибка!", f"Произошла ошибка: {e}")
    else:
        mb.showwarning("Внимание!", "Введите код криптовалюты!")


cur={
    "bitcoin": "Bitcoin",
    "ethereum": "Ethereum",
    "ripple": "Ripple",
    "litecoin": "Litecoin",
    "cardano": "Cardano",
    "dash": "Dash"
}

window=Tk()
window.title("Курсы обмена криптовалют")
window.geometry("360x300")

Label(text="Выберите код базовой криптовалюты").pack(padx=10, pady=10)
b_combobox=ttk.Combobox(values=list(cur.keys()))
b_combobox.pack(padx=10, pady=10)
b_combobox.bind("<<ComboboxSelected>>", update_b_label)

b_label=ttk.Label()
b_label.pack(padx=10, pady=10)

Button(text="Получить курс обмена криптовалюты к доллару", command=exchange).pack(padx=10, pady=10)

window.mainloop()
