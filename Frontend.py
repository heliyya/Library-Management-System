
from tkinter import *
import backend


# ================= FUNCTIONS =================
books_data = []
def clear():
    book_list.delete(0, END)


def fill_list(books):
    global books_data
    books_data = books

    for book in books:
        book_list.insert(
            END,
            f"{book[0]}   {book[1]}   {book[2]}   {book[3]}   {book[4]}"
        )


def viewall():
    clear()
    books = backend.view()
    fill_list(books)


def search():
    clear()
    books = backend.search(
        title_text.get(),
        author_text.get(),
        year_text.get(),
        ISBN_text.get()
    )
    fill_list(books)


def add():
    backend.insert(
        title_text.get(),
        author_text.get(),
        year_text.get(),
        ISBN_text.get()
    )
    viewall()


def delete():
    if 'selected_book' not in globals():
        return

    backend.delete(selected_book[0])
    viewall()


def update():
    if 'selected_book' not in globals():
        return

    backend.update(
        selected_book[0],
        title_text.get(),
        author_text.get(),
        year_text.get(),
        ISBN_text.get()
    )
    viewall()

def get_selected_rows(event):
    global selected_book

    if len(book_list.curselection()) == 0:
        return

    index = book_list.curselection()[0]
    selected_book = books_data[index]

    title_text.set(selected_book[1])
    author_text.set(selected_book[2])
    year_text.set(selected_book[3])
    ISBN_text.set(selected_book[4])

# ================= WINDOW =================

window = Tk()
window.title('My Library')
window.geometry('1000x680')
window.minsize(850, 600)
window.configure(bg='#F4EFE7')


# ================= COLORS =================

BG = '#F4EFE7'
CARD = '#FFFFFF'
BROWN = '#49382A'
GOLD = '#B8956A'
DARK_GOLD = '#96734D'


# ================= HEADER =================

header = Frame(window, bg=BROWN, height=100)
header.pack(fill='x')
header.pack_propagate(False)

Label(
    header,
    text='MY LIBRARY',
    font=('Arial', 25, 'bold'),
    bg=BROWN,
    fg='white'
).pack(pady=(18, 2))

Label(
    header,
    text='BOOK MANAGEMENT SYSTEM',
    font=('Arial', 10),
    bg=BROWN,
    fg='#DCC8AC'
).pack()


# ================= MAIN CONTAINER =================

main = Frame(window, bg=BG)
main.pack(fill='both', expand=True, padx=30, pady=25)


# ================= BOOK INFORMATION =================

info_frame = Frame(main, bg=CARD, padx=20, pady=18)
info_frame.pack(fill='x', pady=(0, 20))

Label(
    info_frame,
    text='Book Information',
    font=('Arial', 16, 'bold'),
    bg=CARD,
    fg=BROWN
).grid(row=0, column=0, columnspan=4, sticky='w', pady=(0, 15))


title_text = StringVar()
year_text = StringVar()
author_text = StringVar()
ISBN_text = StringVar()


def create_field(parent, text, variable, row, column):
    Label(
        parent,
        text=text,
        font=('Arial', 11, 'bold'),
        bg=CARD,
        fg=BROWN
    ).grid(row=row, column=column, sticky='w', padx=10, pady=7)

    Entry(
        parent,
        textvariable=variable,
        font=('Arial', 12),
        relief=FLAT,
        bg='#F8F6F2',
        fg=BROWN,
        insertbackground=BROWN
    ).grid(
        row=row,
        column=column + 1,
        sticky='ew',
        padx=10,
        pady=7,
        ipady=8
    )


create_field(info_frame, 'Title', title_text, 1, 0)
create_field(info_frame, 'Author', author_text, 1, 2)
create_field(info_frame, 'Year', year_text, 2, 0)
create_field(info_frame, 'ISBN', ISBN_text, 2, 2)

info_frame.grid_columnconfigure(1, weight=1)
info_frame.grid_columnconfigure(3, weight=1)


# ================= BOOK LIST =================

content = Frame(main, bg=BG)
content.pack(fill='both', expand=True)

list_frame = Frame(content, bg=CARD, padx=15, pady=15)
list_frame.pack(side='left', fill='both', expand=True, padx=(0, 20))

Label(
    list_frame,
    text='My Books',
    font=('Arial', 16, 'bold'),
    bg=CARD,
    fg=BROWN
).pack(anchor='w', pady=(0, 12))


list_container = Frame(list_frame, bg=CARD)
list_container.pack(fill='both', expand=True)

book_list = Listbox(
    list_container,
    font=('Arial', 12),
    bg='#F8F6F2',
    fg=BROWN,
    selectbackground=GOLD,
    selectforeground='white',
    relief=FLAT,
    borderwidth=0,
    activestyle='none'
)

book_list.pack(side='left', fill='both', expand=True)

scroll = Scrollbar(list_container, command=book_list.yview)
scroll.pack(side='right', fill='y')

book_list.configure(yscrollcommand=scroll.set)
book_list.bind('<<ListboxSelect>>', get_selected_rows)


# ================= BUTTONS =================

button_frame = Frame(content, bg=BG, width=190)
button_frame.pack(side='right', fill='y')
button_frame.pack_propagate(False)

Label(
    button_frame,
    text='Manage Books',
    font=('Arial', 15, 'bold'),
    bg=BG,
    fg=BROWN
).pack(pady=(5, 15))


def create_button(text, command, color=GOLD):
    Button(
        button_frame,
        text=text,
        command=command,
        font=('Arial', 11, 'bold'),
        bg=color,
        fg='white',
        activebackground=DARK_GOLD,
        activeforeground='white',
        relief=FLAT,
        cursor='hand2',
        height=2,
        bd=0
    ).pack(fill='x', pady=6)


create_button('View All Books', viewall)
create_button('Search Book', search, DARK_GOLD)
create_button('Add New Book', add)
create_button('Update Selected', update, DARK_GOLD)
create_button('Delete Selected', delete, '#A65D50')
create_button('Close', window.destroy, BROWN)


# ================= RUN =================

viewall()
window.mainloop()
