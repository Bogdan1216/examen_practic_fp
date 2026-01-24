from Hangman.controller.controller import ControllerError


class ConsoleUI:
    def __init__(self,controller):
        self._controller=controller

    def print_menu(self):
        print("\nHangman")
        print("1. Add sentence")
        print("2. Start Game")
        print("0. Exit")

    def add_sentence_ui(self):
        sentence=input("Sentence: ")
        try:
            self._controller.add(sentence)
            print("Sentence Added")
        except ControllerError as error:
            print("Error",error)


    def gameplay(self):
        try:
            sentence=self._controller.choose_sentence()
        except Exception as ex:
            print("Error",ex)
            return


        output=""
        words=sentence.split(" ")

        for w in words:
            if w =="":
                continue

            first=w[0]
            last=w[-1]

            for ch in w:
                if ch == first or ch == last:
                    output+=ch
                else:
                    output+="_"
            output += " "

        output=output.rstrip()

        hangman=""
        game_over="hangman"
        end_counter=0
        guessed_letters=set()

        print(f"Sentence:{output} - Status:{hangman}")

        while True:
            choice=input("Enter your guess:").strip()

            if len(choice) != 1:
                print("Input must be 1 character")
                continue

            if choice in guessed_letters or choice not in sentence:
                hangman += game_over[end_counter]
                end_counter+=1
            else:
                guessed_letters.add(choice)
                new_output=""
                for i in range(len(sentence)):
                    if sentence[i]==choice:
                        new_output+=choice
                    else:
                        new_output+=output[i]
                output=new_output
            print(f"Your guess:{choice} Sentence : {output} - Status : {hangman} ")
            print()


            if hangman == "hangman":
                print("You lost :(")
                break
            if output == sentence:
                print("You win!!!!")
                break


    def run_app(self):
        while True:
             self.print_menu()
             option=input("Enter your option :")

             if option == "1":
                self.add_sentence_ui()
             elif option == "2":
                self.gameplay()
             elif option == "0":
                print("Bye!")
                break
             else:
                print("Invalid option!")






