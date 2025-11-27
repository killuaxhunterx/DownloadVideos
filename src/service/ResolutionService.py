from model.ResolutionEntity import ResolutionEntity
from pytubefix import YouTube

class ResolutionService:

    def __init__(self, resolutionEntity: ResolutionEntity):
        self.resolutionEntity = resolutionEntity

    def getAllPossiblesResolutions(self) -> set[str]:
        try:
            yt: YouTube = YouTube(self.resolutionEntity.url)
            streams = yt.streams
            resolutions = set()
            for stream in streams:
                if stream.resolution is not None:
                    resolutions.add(stream.resolution) 
            def sort_key(resolution_str: str) -> int:
                return int(resolution_str.replace('p', ''))  
            sorted_resolutions = sorted(
                resolutions, 
                key=sort_key,
                reverse=True
            )    
            return sorted_resolutions
        except Exception as e:
            print(f'Error on get resolutions: {e}')