from strategies.interfaces.VideoInterface import VideoInterface

class VideoContext:

    _videoInterface: VideoInterface

    def __init__(self, videoInterface: VideoInterface):
        self._videoInterface = videoInterface

    @property
    def videoInterface(self) -> VideoInterface:
        return self._videoInterface
    
    @videoInterface.setter
    def videoInterface(self, videoInterface: VideoInterface) -> None:
        self._videoInterface = videoInterface

    def downloadVideo(self) -> None:
        self.videoInterface.downloadVideo()