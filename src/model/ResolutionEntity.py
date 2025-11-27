from dataclasses import dataclass

@dataclass
class ResolutionEntity:
    
    _url: str

    @property
    def url(self) -> str:
        return self._url
    
    @url.setter
    def url(self, url: str) -> None:
        self._url = url

