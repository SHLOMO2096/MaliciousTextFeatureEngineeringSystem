import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

class Processor:

    def __init__(self, data):
        self.data = data

    @staticmethod
    def Add_a_field_with_the_rarest_word(self):
        """
        Adds a field with the rarest word to the data.
        """
        rarest_word = self.find_rarest_word()
        self.data['rarest_word'] = rarest_word
        return self.data

    @staticmethod
    def find_rarest_word(self):
        # Implement logic to find the rarest word in the data
        word_counts = {}
        for tweet in self.data['text']:
            for word in tweet.split():
                word_counts[word] = word_counts.get(word, 0) + 1
        rarest_word = min(word_counts, key=word_counts.get)
        return rarest_word

    @staticmethod
    def Finding_the_emotion_of_the_text(self):
        """
        Finds the emotion of the text using VADER sentiment analysis.
        """
        sentiment = {}
        nltk.download('vader_lexicon')  # Compute sentiment labels
        for tweet in self.data['text']:
            score = SentimentIntensityAnalyzer().polarity_scores(tweet)
            if score['compound'] >= 0.5:
                sentiment['sentiment'] = 'positive'
            elif score['compound'] <= -0.5:
                sentiment['sentiment'] = 'negative'
        else:
            sentiment['sentiment'] = 'neutral'
        return sentiment

    @staticmethod
    def Adding_a_field_to_the_data_if_a_blacklisted_weapon_is_found(self):
        """
        Adds a field to the data if a blacklisted weapon is found.
        """
        with open(r"C:\Users\shlomo\PycharmProjects\MaliciousTextFeatureEngineeringSystem\data\weapon_list.txt", 'r') as file:
            blacklisted_weapons = [line.strip() for line in file.readlines()]
        for tweet in self.data['text']:
            for weapon in blacklisted_weapons:
                if weapon in tweet:
                    self.data['blacklisted_weapon_found'] = weapon
                    return self.data
        self.data['blacklisted_weapon_found'] = ""
        return self.data
    

# a = Processor({'text': 'your sample your text here text'})
# a.Add_a_field_with_the_rarest_word()
# print(a.data)
# print(a.Finding_the_emotion_of_the_text())
# print(a.Adding_a_field_to_the_data_if_a_blacklisted_weapon_is_found())