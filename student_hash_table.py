"""Student ID Lookup Table - Hashing with Linear Probing (Data Structures Term Work-3, Q1)"""

EMPTY = None
DELETED = "DELETED"          # tombstone marker


class Student:
    def __init__(self, sid, name, section):
        self.sid = sid
        self.name = name
        self.section = section


class StudentHashTable:
    def __init__(self, size=11):
        self.size = size
        self.table = [EMPTY] * size
        self.count = 0

    # hash function: division method
    def hash(self, sid):
        return sid % self.size

    def insert(self, sid, name, section):
        if self.count == self.size:
            print("Table is full! Cannot insert.")
            return False
        if self.search(sid, quiet=True) is not None:
            print(f"ID {sid} already exists. Duplicate not allowed.")
            return False
        index = self.hash(sid)
        for i in range(self.size):
            pos = (index + i) % self.size          # linear probing
            if self.table[pos] is EMPTY or self.table[pos] == DELETED:
                self.table[pos] = Student(sid, name, section)
                self.count += 1
                if i > 0:
                    print(f"Collision handled: {sid} placed at index {pos} after {i} probe(s).")
                else:
                    print(f"Inserted {sid} at index {pos}.")
                return True
        return False

    def search(self, sid, quiet=False):
        index = self.hash(sid)
        for i in range(self.size):
            pos = (index + i) % self.size
            slot = self.table[pos]
            if slot is EMPTY:                       # empty slot => key absent
                break
            if slot != DELETED and slot.sid == sid:
                if not quiet:
                    print(f"Found at index {pos}: ID={slot.sid}, Name={slot.name}, "
                          f"Section={slot.section} (probes: {i + 1})")
                return pos
        if not quiet:
            print(f"ID {sid} not found.")
        return None

    def delete(self, sid):
        pos = self.search(sid, quiet=True)
        if pos is None:
            print(f"ID {sid} not found. Nothing deleted.")
            return False
        self.table[pos] = DELETED                   # tombstone keeps probe chain intact
        self.count -= 1
        print(f"Deleted ID {sid} from index {pos}.")
        return True

    def display(self):
        print("\nIndex | ID     | Name           | Section")
        print("------+--------+----------------+--------")
        for i, slot in enumerate(self.table):
            if slot is EMPTY:
                print(f"{i:<5} | ----   | ----           | ----")
            elif slot == DELETED:
                print(f"{i:<5} | <deleted>")
            else:
                print(f"{i:<5} | {slot.sid:<6} | {slot.name:<14} | {slot.section}")
        print(f"Load factor = {self.count}/{self.size} = {self.count / self.size:.2f}\n")


def main():
    ht = StudentHashTable(11)
    while True:
        print("===== STUDENT ID LOOKUP TABLE =====")
        print("1.Insert  2.Search  3.Delete  4.Display  5.Exit")
        ch = input("Enter choice: ").strip()
        if ch == "1":
            ht.insert(int(input("Student ID: ")), input("Name: ").strip(), input("Section: ").strip())
        elif ch == "2":
            ht.search(int(input("Student ID to search: ")))
        elif ch == "3":
            ht.delete(int(input("Student ID to delete: ")))
        elif ch == "4":
            ht.display()
        elif ch == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
