from Hangman.controller.controller import Controller
from Hangman.repository.repo import SentenceRepository
from Hangman.ui.console import ConsoleUI

def main():
    repo=SentenceRepository("sentences.txt")
    ctrl=Controller(repo)
    ui=ConsoleUI(ctrl)
    ui.run_app()

if __name__=="__main__":
    main()