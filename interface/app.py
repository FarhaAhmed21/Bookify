
import gradio as gr

from models.book import Book
from models.member import NormalMember, PremiumMember
from models.library import Library


# =====================================================
#                  HELPER FUNCTIONS
# =====================================================

def get_book_rows(library):
    return [
        [
            book.title,
            book.author,
            book.publication_year,
            "Available" if book.is_available else "Not Available"
        ]
        for book in library.books
    ]


def get_member_rows(library):
    return [
        [
            member.name,
            member.id,
            type(member).__name__,
            len(member.borrowed_books),
            member.borrow_limit
        ]
        for member in library.members
    ]


def get_borrowed_rows(member):
    return [
        [
            book.title,
            book.author,
            book.publication_year
        ]
        for book in member.borrowed_books
    ]


def get_member_choices(library):
    return [
        f"{member.name} (ID: {member.id})"
        for member in library.members
    ]


def get_available_book_choices(library):
    return [
        f"{book.title} - {book.author}"
        for book in library.books
        if book.is_available
    ]


def get_return_member_choices(library):
    return [
        f"{member.name} (ID: {member.id})"
        for member in library.members
        if member.borrowed_books
    ]


def find_member_by_label(library, label):
    for member in library.members:
        if f"{member.name} (ID: {member.id})" == label:
            return member

    return None


def find_book_by_label(library, label):
    for book in library.books:
        if f"{book.title} - {book.author}" == label:
            return book

    return None


def get_dashboard_data(library):
    total_books = len(library.books)
    total_members = len(library.members)

    available_books = sum(
        book.is_available for book in library.books
    )

    borrowed_books = total_books - available_books

    return (
        total_books,
        total_members,
        available_books,
        borrowed_books
    )


def get_dashboard_rows(library):
    if not library.books:
        return "No books in the library yet."

    return "\n".join(
        f"- **{book.title}** by {book.author}"
        for book in library.books
    )


def refresh_dashboard(library):
    return (
        *get_dashboard_data(library),
        get_dashboard_rows(library)
    )


def refresh_all(library):
    """Return updated data for all main tables and dashboard."""

    return (
        get_book_rows(library),
        get_member_rows(library),
        *refresh_dashboard(library)
    )


# =====================================================
#                    BOOK FUNCTIONS
# =====================================================

def add_book(title, author, year, library):

    if not title or not title.strip():
        return (
            library,
            "Please enter a book title.",
            *refresh_all(library)
        )

    if not author or not author.strip():
        return (
            library,
            "Please enter the author's name.",
            *refresh_all(library)
        )

    if year is None or year <= 0 or not float(year).is_integer():
        return (
            library,
            "Please enter a valid publication year.",
            *refresh_all(library)
        )

    title = title.strip()
    author = author.strip()

    if library.find_book(title):
        return (
            library,
            f"'{title}' already exists.",
            *refresh_all(library)
        )

    book = Book(title, author, int(year))

    if library.add_book(book):
        message = f"Successfully added '{book.title}'!"
    else:
        message = "Could not add the book."

    return (
        library,
        message,
        *refresh_all(library)
    )


# =====================================================
#                   MEMBER FUNCTIONS
# =====================================================

def register_member(name, member_id, member_type, library):

    if not name or not name.strip():
        return (
            library,
            "Please enter the member's name.",
            get_member_rows(library),
            gr.update(choices=get_member_choices(library), value=None),
            gr.update(choices=get_return_member_choices(library), value=None),
            *refresh_dashboard(library)
        )

    if (
        member_id is None
        or member_id <= 0
        or not float(member_id).is_integer()
    ):
        return (
            library,
            "Please enter a valid member ID.",
            get_member_rows(library),
            gr.update(choices=get_member_choices(library), value=None),
            gr.update(choices=get_return_member_choices(library), value=None),
            *refresh_dashboard(library)
        )

    member_id = int(member_id)

    if library.find_member(member_id):
        return (
            library,
            "This member ID already exists.",
            get_member_rows(library),
            gr.update(choices=get_member_choices(library), value=None),
            gr.update(choices=get_return_member_choices(library), value=None),
            *refresh_dashboard(library)
        )

    if member_type == "Normal":
        member = NormalMember(name.strip(), member_id)

    else:
        member = PremiumMember(name.strip(), member_id)

    library.register_member(member)

    return (
        library,
        f"Successfully registered {member.name}!",
        get_member_rows(library),
        gr.update(
            choices=get_member_choices(library),
            value=None
        ),
        gr.update(
            choices=get_return_member_choices(library),
            value=None
        ),
        *refresh_dashboard(library)
    )


# =====================================================
#                    BORROW FUNCTIONS
# =====================================================

def refresh_borrow_options(library):

    return (
        gr.update(
            choices=get_member_choices(library),
            value=None
        ),
        gr.update(choices=[], value=None),
        "Select a member and a book."
    )


def update_borrow_books(member_label, library):

    if not member_label:
        return gr.update(choices=[], value=None)

    return gr.update(
        choices=get_available_book_choices(library),
        value=None
    )


def borrow_book(member_label, book_label, library):

    if not member_label or not book_label:
        message = "Please select a member and a book."

    else:
        member = find_member_by_label(library, member_label)
        book = find_book_by_label(library, book_label)

        if not member or not book:
            message = "Member or book not found."

        elif member.borrow_book(book):
            message = (
                f"Successfully borrowed '{book.title}' "
                f"for {member.name}!"
            )

        elif not book.is_available:
            message = f"'{book.title}' is not available."

        else:
            message = (
                f"{member.name} reached the borrowing limit "
                f"of {member.borrow_limit} books."
            )

    return (
        library,
        message,
        gr.update(
            choices=get_available_book_choices(library),
            value=None
        ),
        gr.update(
            choices=get_return_member_choices(library),
            value=None
        ),
        get_member_rows(library),
        *refresh_dashboard(library)
    )


# =====================================================
#                    RETURN FUNCTIONS
# =====================================================

def refresh_return_options(library):

    return (
        gr.update(
            choices=get_return_member_choices(library),
            value=None
        ),
        gr.update(choices=[], value=None),
        "Select a member to see their borrowed books."
    )


def update_return_books(member_label, library):

    if not member_label:
        return gr.update(choices=[], value=None)

    member = find_member_by_label(library, member_label)

    if not member:
        return gr.update(choices=[], value=None)

    choices = [
        f"{book.title} - {book.author}"
        for book in member.borrowed_books
    ]

    return gr.update(
        choices=choices,
        value=None
    )


def return_book(member_label, book_label, library):

    if not member_label or not book_label:
        message = "Please select a member and a book."

    else:
        member = find_member_by_label(library, member_label)
        book = find_book_by_label(library, book_label)

        if not member or not book:
            message = "Member or book not found."

        elif member.return_book(book):
            message = f"Successfully returned '{book.title}'!"

        else:
            message = "Return operation failed."

    return (
        library,
        message,
        gr.update(
            choices=get_return_member_choices(library),
            value=None
        ),
        gr.update(choices=[], value=None),
        gr.update(
            choices=get_available_book_choices(library),
            value=None
        ),
        get_member_rows(library),
        *refresh_dashboard(library)
    )


# =====================================================
#                  GRADIO INTERFACE
# =====================================================

with gr.Blocks(title="Bookify - Library Management System") as demo:

    # Initialize state INSIDE Blocks
    library_state = gr.State(
        value=Library("ALX Library")
    )

    gr.Markdown(
        """
        # 📚 Bookify - Library Management System

        Manage your books, members, and borrowing operations.
        """
    )

    # =================================================
    #                     DASHBOARD
    # =================================================

    with gr.Tab("Dashboard"):

        gr.Markdown("## Library Overview")

        with gr.Row():

            total_books = gr.Number(
                label="Total Books",
                interactive=False
            )

            total_members = gr.Number(
                label="Total Members",
                interactive=False
            )

            available_books = gr.Number(
                label="Available Books",
                interactive=False
            )

            borrowed_books = gr.Number(
                label="Borrowed Books",
                interactive=False
            )

        refresh_dashboard_btn = gr.Button("Refresh Dashboard")

        gr.Markdown("### All Books")

        dashboard_books = gr.Markdown()

        refresh_dashboard_btn.click(
            fn=refresh_dashboard,
            inputs=[library_state],
            outputs=[
                total_books,
                total_members,
                available_books,
                borrowed_books,
                dashboard_books
            ]
        )

    # =================================================
    #                    BOOKS TAB
    # =================================================

    with gr.Tab("Books"):

        gr.Markdown("## 📖 Book Management")

        with gr.Row():

            with gr.Column():

                book_title = gr.Textbox(
                    label="Book Title",
                    placeholder="Enter book title"
                )

                book_author = gr.Textbox(
                    label="Author",
                    placeholder="Enter author name"
                )

                book_year = gr.Number(
                    label="Publication Year",
                    value=2026,
                    precision=0
                )

                add_book_btn = gr.Button(
                    "Add Book",
                    variant="primary"
                )

                book_message = gr.Textbox(
                    label="Status",
                    interactive=False
                )

        gr.Markdown("### All Books")

        books_table = gr.Dataframe(
            headers=[
                "Title",
                "Author",
                "Publication Year",
                "Status"
            ],
            datatype=[
                "str",
                "str",
                "number",
                "str"
            ],
            interactive=False
        )

    # =================================================
    #                   MEMBERS TAB
    # =================================================

    with gr.Tab("Members"):

        gr.Markdown("## 👥 Member Management")

        member_name = gr.Textbox(
            label="Member Name",
            placeholder="Enter member name"
        )

        member_id = gr.Number(
            label="Member ID",
            value=1,
            precision=0
        )

        member_type = gr.Dropdown(
            choices=["Normal", "Premium"],
            value="Normal",
            label="Membership Type"
        )

        register_btn = gr.Button(
            "Register Member",
            variant="primary"
        )

        member_message = gr.Textbox(
            label="Status",
            interactive=False
        )

        gr.Markdown("### All Members")

        members_table = gr.Dataframe(
            headers=[
                "Name",
                "ID",
                "Membership Type",
                "Borrowed Books",
                "Borrow Limit"
            ],
            datatype=[
                "str",
                "number",
                "str",
                "number",
                "number"
            ],
            interactive=False
        )

    # =================================================
    #                  BORROW BOOK TAB
    # =================================================

    with gr.Tab("Borrow Book"):

        gr.Markdown("## 📕 Borrow a Book")

        refresh_borrow_btn = gr.Button("Refresh Options")

        borrow_member = gr.Dropdown(
            choices=[],
            label="Select Member"
        )

        borrow_book_dropdown = gr.Dropdown(
            choices=[],
            label="Select Available Book"
        )

        borrow_btn = gr.Button(
            "Borrow Book",
            variant="primary"
        )

        borrow_message = gr.Textbox(
            label="Status",
            interactive=False
        )

    # =================================================
    #                  RETURN BOOK TAB
    # =================================================

    with gr.Tab("Return Book"):

        gr.Markdown("## 📗 Return a Book")

        refresh_return_btn = gr.Button("Refresh Options")

        return_member = gr.Dropdown(
            choices=[],
            label="Select Member"
        )

        return_book_dropdown = gr.Dropdown(
            choices=[],
            label="Select Borrowed Book"
        )

        return_btn = gr.Button(
            "Return Book",
            variant="primary"
        )

        return_message = gr.Textbox(
            label="Status",
            interactive=False
        )

    # =================================================
    #                    EVENT HANDLERS
    # =================================================

    # Initial Dashboard
    demo.load(
        fn=refresh_dashboard,
        inputs=[library_state],
        outputs=[
            total_books,
            total_members,
            available_books,
            borrowed_books,
            dashboard_books
        ]
    )

    # Add Book
    add_book_btn.click(
        fn=add_book,
        inputs=[
            book_title,
            book_author,
            book_year,
            library_state
        ],
        outputs=[
            library_state,
            book_message,
            books_table,
            members_table,
            total_books,
            total_members,
            available_books,
            borrowed_books,
            dashboard_books
        ]
    ).then(
        fn=lambda: ("", "", 2026),
        inputs=[],
        outputs=[
            book_title,
            book_author,
            book_year
        ]
    )

    # Register Member
    register_btn.click(
        fn=register_member,
        inputs=[
            member_name,
            member_id,
            member_type,
            library_state
        ],
        outputs=[
            library_state,
            member_message,
            members_table,
            borrow_member,
            return_member,
            total_books,
            total_members,
            available_books,
            borrowed_books,
            dashboard_books
        ]
    ).then(
        fn=lambda: ("", 1, "Normal"),
        inputs=[],
        outputs=[
            member_name,
            member_id,
            member_type
        ]
    )

    # Refresh Borrow Options
    refresh_borrow_btn.click(
        fn=refresh_borrow_options,
        inputs=[library_state],
        outputs=[
            borrow_member,
            borrow_book_dropdown,
            borrow_message
        ]
    )

    # Update Available Books When Member Changes
    borrow_member.change(
        fn=update_borrow_books,
        inputs=[
            borrow_member,
            library_state
        ],
        outputs=[borrow_book_dropdown]
    )

    # Borrow Book
    borrow_btn.click(
        fn=borrow_book,
        inputs=[
            borrow_member,
            borrow_book_dropdown,
            library_state
        ],
        outputs=[
            library_state,
            borrow_message,
            borrow_book_dropdown,
            return_member,
            members_table,
            total_books,
            total_members,
            available_books,
            borrowed_books,
            dashboard_books
        ]
    )

    # Refresh Return Options
    refresh_return_btn.click(
        fn=refresh_return_options,
        inputs=[library_state],
        outputs=[
            return_member,
            return_book_dropdown,
            return_message
        ]
    )

    # Update Borrowed Books When Member Changes
    return_member.change(
        fn=update_return_books,
        inputs=[
            return_member,
            library_state
        ],
        outputs=[return_book_dropdown]
    )

    # Return Book
    return_btn.click(
        fn=return_book,
        inputs=[
            return_member,
            return_book_dropdown,
            library_state
        ],
        outputs=[
            library_state,
            return_message,
            return_member,
            return_book_dropdown,
            borrow_book_dropdown,
            members_table,
            total_books,
            total_members,
            available_books,
            borrowed_books,
            dashboard_books
        ]
    )


# =====================================================
#                  EXPORT INTERFACE
# =====================================================

if __name__ == "__main__":
    demo.launch()
