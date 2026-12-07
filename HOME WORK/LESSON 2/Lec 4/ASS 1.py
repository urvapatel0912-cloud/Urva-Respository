class Publication :
    total= 0

    def __init__(self ,name):
        Publication.total+=1
        self.number = Publication.total
        self.name = name

    def print_information(self):
        print("="* 40)

class Book(Publication):
    def __init__(self,name,author,page_count):
        self.author = author
        self.page_count = page_count
        super().__init__(name)

    def print_information(self):
        super().print_information()
        print(f"Book Publication:{self.name} ")
        print(f"Author:{self.author}")
        print(f"Page Count:{self.page_count}")

class Magazine(Publication):
    def __init__(self,name,chief_editor,):
        self.chief_editor = chief_editor
        super().__init__(name)

    def print_information(self):
        super().print_information()
        print(f"Magazine Publication: {self.name}")
        print(f"Chief editor is: {self.chief_editor}")
        print("="* 40)

# main program
publication = []
publication.append(Book("Compartment No. 6", "Rosa Liksom", 192))
publication.append(Magazine(" Donald Duck","Aki Hyyppä"))

for p in publication:
    p.print_information()