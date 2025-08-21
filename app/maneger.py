import json

from fetcher import DAL
from processor import Processor

class Manager:

    def __init__(self):
        self.data = DAL.collection()



    def process_data(self):
        # Call the processor methods here
        processor = Processor(self.data)
        self.data = processor.Add_a_field_with_the_rarest_word()
        self.data = processor.Finding_the_emotion_of_the_text()
        self.data = processor.Adding_a_field_to_the_data_if_a_blacklisted_weapon_is_found()
        dict_data = self.data.to_dict(orient="records")
        json_data = json.dumps(dict_data, ensure_ascii=False)
        return json_data

