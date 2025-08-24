#step-1 importing the required library
from spellchecker import spellchecker

#step-2 creating the app class
class spellcheckerApp:
    def _init_(self):
        self.spell = spellchecker()

    def correct_text(self,text):
        words = text.split() #hello world ['hello','world']
        corrected_words = []

        for words in words:
            corrected_word = self.spell.correction(words)
            if corrected_word != word.lower():
                print(f'correcting "{word}" to "{corrected_word}"')
                corrected_word.append(corrected_word)

        #step-4 returning the corrected text
        return ' '.join(corrected_words)

    #step-5 running the app
    def run(self):
        print("\n---spell checker---")

        while true:
            text = input('enter text to check (or type "exit" to quit): ')

            if text.lower() == 'exit':
                print('closing the program....')
                break

            corrected_text = self.corrected_text(text)
            print(f'corrected text : {corrected_text}')


#step-6 running the main program
if __name__ == "_main_":
    spellcheckerapp().run()
