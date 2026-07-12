import random

# hermes -c "Google Drive Access Setup"

def simple_loader():
    prep_list = ["How was your day?", "Where is the nearest bathroom?", "What is your name?", "Where are you from?"
                     , "How old are you?"]
    prompt_list = ["What happened in Raccoon City?"]


    print(prep_list[random.randint(0,4)])

    english_input = input("English: ")
    spanish_input = input("Spanish: ")


class QBank:
    pass


if __name__ == '__main__':
    simple_loader()
