from abc import ABC, abstractclassmethod


class VideoInterface(ABC):

    @abstractclassmethod
    def downloadVideo():
        pass