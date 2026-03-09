class Synapse:

    def __init__(self, api_key=None, api_url="http://localhost:8000"):
        self.api_key = api_key
        self.api_url = api_url

    def remember(self, user_id, data):
        """
        Store memory for a user
        """
        pass

    def recall(self, user_id, query):
        """
        Retrieve relevant memories
        """
        pass

    def search(self, user_id, query):
        """
        Search stored memory
        """
        pass

    def forget(self, memory_id):
        """
        Delete memory
        """
        pass