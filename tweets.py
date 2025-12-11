"""Defines the data model for a tweet."""

from datetime import datetime

class Tweet:
    """Represents a tweet."""

    def __init__(self, id, text, created_at):
        self.id = id
        self.text = text
        self.created_at = created_at

    def __str__(self):
        return f"{self.id} - {self.text} - {self.created_at}"

    def get_content(self):
        return self.text