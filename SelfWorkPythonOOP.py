from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, nome, cognome):
        self.nome = nome
        self.cognome = cognome

    @abstractmethod
    def descrizione(self):
        pass

    def stampa_info(self):
        print(f"Nome: {self.nome}")
        print(f"Cognome: {self.cognome}")


class Dipendente(Person, ABC):
    def __init__(self, nome, cognome, stipendio):
        super().__init__(nome, cognome)
        self.stipendio = stipendio

    def stampa_info(self):
        super().stampa_info()
        print(f"Stipendio: {self.stipendio}")


class Studente(Person):
    def __init__(self, nome, cognome, corso):
        super().__init__(nome, cognome)
        self.corso = corso

    def descrizione(self):
        return f"Studente di {self.corso}"

    def stampa_info(self):
        super().stampa_info()
        print(f"Corso: {self.corso}")


class Docente(Dipendente):
    def __init__(self, nome, cognome, stipendio, materia):
        super().__init__(nome, cognome, stipendio)
        self.materia = materia

    def descrizione(self):
        return f"Docente di {self.materia}"

    def stampa_info(self):
        super().stampa_info()
        print(f"Materia: {self.materia}")


class Freelance(Dipendente):
    def __init__(self, nome, cognome, stipendio, progetto):
        super().__init__(nome, cognome, stipendio)
        self.progetto = progetto

    def descrizione(self):
        return f"Freelance per il progetto: {self.progetto}"

    def stampa_info(self):
        super().stampa_info()
        print(f"Progetto: {self.progetto}")


print("Docente:")
docente = Docente("Mario", "Rossi", 2500, "Informatica")
docente.stampa_info()
print(docente.descrizione())

print("\nFreelance:")
freelance = Freelance("Luca", "Bianchi", 1800, "Sito web")
freelance.stampa_info()
print(freelance.descrizione())

print("\nStudente:")
studente = Studente("Anna", "Verdi", "Ingegneria")
studente.stampa_info()
print(studente.descrizione())