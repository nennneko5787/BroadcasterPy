import logging

from .constants import HTTP


class SessionManager:
    def __init__(self):
        self.logger = logging.getLogger("broadcaster.session")
