from platform import processor

import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from fetcher import DAL

class Processor:

    def __init__(self,data):
        self.data = data

    def Add_a_field_with_the_rarest_word(self):
        """
        Adds a field with the rarest word to the data.
        """
        rarest_words = []
        for item in self.data['Text']:
            rarest_word = self.find_rarest_word(item)
            rarest_words.append(rarest_word)
        self.data['rarest_word'] = rarest_words
        return self.data

    def find_rarest_word(self,text):

        # Implement logic to find the rarest word in the data
        word_counts = {}
        for word in text.split():
            word_counts[word] = word_counts.get(word, 0) + 1
        rarest_word = min(word_counts, key=word_counts.get)
        return rarest_word

    def Finding_the_emotion_of_the_text(self):
        """
        Finds the emotion of the text using VADER sentiment analysis.
        """
        nltk.download('vader_lexicon')  # Compute sentiment labels
        sentiment = []
        for tweet in self.data['Text']:

            score = SentimentIntensityAnalyzer().polarity_scores(tweet)

            if score['compound'] >= 0.5:
                sentiment.append('positive')
            elif score['compound'] <= -0.5:
                sentiment.append('positive')
            else:
                sentiment.append('neutral')
        self.data['sentiment'] = sentiment
        return self.data

    def Adding_a_field_to_the_data_if_a_blacklisted_weapon_is_found(self):
        """
        Adds a field to the data if a blacklisted weapon is found in each text.
        """
        with open(r"C:\Users\shlomo\PycharmProjects\MaliciousTextFeatureEngineeringSystem\data\weapon_list.txt",'r') as file:
            blacklisted_weapons = [line.strip() for line in file.readlines()]

        weapon_found_list = []
        for tweet in self.data['Text']:
            found = ""
            for weapon in blacklisted_weapons:
                if weapon in tweet:
                    found = weapon
                    break
            weapon_found_list.append(found)
        self.data['blacklisted_weapon_found'] = weapon_found_list
        return self.data




# a = Processor({'text': 'your sample your text here text'})
# a.Add_a_field_with_the_rarest_word()
# print(a.data)
# print(a.Finding_the_emotion_of_the_text())
# print(a.Adding_a_field_to_the_data_if_a_blacklisted_weapon_is_found())

