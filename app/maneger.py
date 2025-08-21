from fetcher import DAL
from processor import Processor

class Manager:

    def __init__(self, data):
        self.data = DAL.collection()


    def process_data(self):
        # Call the processor methods here
        self.data = Processor.Add_a_field_with_the_rarest_word(self.data)
        self.data = Processor.Finding_the_emotion_of_the_text(self.data)
        self.data = Processor.Adding_a_field_to_the_data_if_a_blacklisted_weapon_is_found(self.data)
        return self.data