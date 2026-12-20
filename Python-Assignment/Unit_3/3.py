
from datetime import date, timedelta
class LibraryError(Exception):
    pass
class Book:
    def __init__(self, isbn, title, author):
        if not Book.is_valid_isbn(isbn):
            raise LibraryError(f"Invalid ISBN: {isbn}")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True
    @staticmethod
    def is_valid_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

    def __str__(self):
        return f"{self.isbn:<15}{self.title:<28}{self.author:<18}{'Available' if self.available else 'Issued'}"
class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}          
        self.fine = 0.0
class Library:
    loan_days = 14
    fine_per_day = 2.0
    def __init__(self):
        self.catalog, self.members, self.log = {}, {}, []
    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def _record(self, text):
        self.log.append(f"{date.today()} | {text}")

    def add_book(self, book):
        self.catalog[book.isbn] = book
        self._record(f"Book added: {book.title}")

    def add_member(self, member):
        self.members[member.member_id] = member
        self._record(f"Member added: {member.name}")

    def search(self, keyword):
        k = keyword.lower()
        return [b for b in self.catalog.values() if k in b.title.lower() or k in b.author.lower()]

    def issue(self, member_id, isbn, today=None):
        today = today or date.today()
        m, b = self.members.get(member_id), self.catalog.get(isbn)
        if not m or not b:
            raise LibraryError("Member or book not found")
        if not b.available:
            raise LibraryError(f"'{b.title}' is currently unavailable")
        if len(m.borrowed) >= Member.MAX_BOOKS:
            raise LibraryError(f"{m.name} reached the borrowing limit ({Member.MAX_BOOKS})")
        if m.fine > 0:
            raise LibraryError(f"{m.name} has pending fine Rs.{m.fine:.2f}")
        b.available = False
        m.borrowed[isbn] = today + timedelta(days=Library.loan_days)
        self._record(f"ISSUED '{b.title}' to {m.name}, due {m.borrowed[isbn]}")

    def return_book(self, member_id, isbn, today=None):
        today = today or date.today()
        m, b = self.members.get(member_id), self.catalog.get(isbn)
        if not m or not b or isbn not in m.borrowed:
            raise LibraryError("This book was not issued to this member")
        late = (today - m.borrowed.pop(isbn)).days
        fine = max(0, late) * Library.fine_per_day
        m.fine += fine
        b.available = True
        self._record(f"RETURNED '{b.title}' by {m.name}, fine Rs.{fine:.2f}")
        return fine


def main():
    lib = Library()
    for isbn, t, a in [("978-0132350884", "Clean Code", "Robert Martin"),
                       ("978-0201633610", "Design Patterns", "Erich Gamma"),
                       ("0-13-110362-8", "The C Programming Lang", "Kernighan"),
                       ("978-1491957660", "Fluent Python", "Luciano Ramalho")]:
        lib.add_book(Book(isbn, t, a))
    lib.add_member(Member(1, "Anita"))
    lib.add_member(Member(2, "Rohan"))

    menu = "\n1.Show catalog 2.Search 3.Issue 4.Return 5.Set loan days 6.Show log 0.Exit"
    while True:
        print(menu)
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                for b in lib.catalog.values():
                    print(" ", b)
            elif ch == "2":
                res = lib.search(input("Title/author keyword: "))
                for b in res: print(" ", b)
                if not res: print("  No match.")
            elif ch == "3":
                lib.issue(int(input("Member id: ")), input("ISBN: "))
                print("  Book issued.")
            elif ch == "4":
                mid, isbn = int(input("Member id: ")), input("ISBN: ")
                days = int(input("Days after issue (0 = today): ") or 0)
                fine = lib.return_book(mid, isbn, date.today() + timedelta(days=days))
                print(f"  Returned. Fine: Rs.{fine:.2f}")
            elif ch == "5":
                Library.set_loan_days(int(input("New loan days: ")))
            elif ch == "6":
                print(*lib.log, sep="\n")
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except LibraryError as e:
            print("  Error:", e)
        except ValueError:
            print("  Invalid numeric input.")
if __name__ == "__main__":
    main()
