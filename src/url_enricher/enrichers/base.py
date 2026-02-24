class Enricher:
    """ Base class for all enrichers. """
    
    def __init__(self):
        self.name = self.__class__.__name__

    def enrich(self, url: str) -> dict:
        raise NotImplementedError

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name