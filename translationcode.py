from tabulate import tabulate
from googletrans import Translator
from gtts import gTTS
import os
from playsound import playsound

class TranslateClass(object):
    def __init__(self, word, lang, speak=False):
        self.word = word
        self.lang = lang
        self.speak = speak
        self.Trans = Translator(service_urls=["translate.google.com"])

    def __repr__(self):
        # Detect source language
        detected = self.Trans.detect(self.word).lang

        # Translate to target language
        translated = self.Trans.translate(self.word, dest=self.lang).text

        # Speak if enabled
        if self.speak:
            tts = gTTS(translated, lang=self.lang)
            filename = "translation.mp3"
            tts.save(filename)
            playsound(filename)
            os.remove(filename)  # cleanup after playing

        # Create table
        data = [
            ['Language', "Sentence"],
            [detected.upper(), self.word],
            [self.lang.upper(), translated]
        ]
        table = str(tabulate(data, headers="firstrow", tablefmt="grid"))
        return table


if __name__ == '__main__':
    sentence = input('Enter Sentence: ')
    language = input('Enter target language code (e.g., hi for Hindi, fr for French, es for Spanish): ')
    speak_choice = input('Do you want to hear the translation? (y/n): ').lower()

    speak_flag = True if speak_choice == 'y' else False
    print(TranslateClass(sentence, language, speak=speak_flag))
