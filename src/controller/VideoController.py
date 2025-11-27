from model.VideoEntity import VideoEntity
from model.ResolutionEntity import ResolutionEntity
from service.ResolutionService import ResolutionService
from strategies.context.VideoContext import VideoContext
from strategies.concrete.YoutubeVideoStrategy import YoutubeVideoStrategy
from strategies.concrete.TiktokVideoStrategy import TiktokVideoStrategy
from strategies.concrete.TwitterVideoStrategy import TwitterVideoStrategy
from strategies.concrete.InstagramVideoStrategy import InstagramVideoStrategy

class VideoController:
    def run(self) -> None:
        url: str = input("Coloque a url: ")
        videoEntity = VideoEntity(url)
        if 'www.youtube.com' in url:
            resolutionEntity = ResolutionEntity(url)
            resolutionService = ResolutionService(resolutionEntity)
            choosedResolution = input(f"Escolha uma das resoluções: {resolutionService.getAllPossiblesResolutions()}: ")
            youtubeContext = VideoContext(YoutubeVideoStrategy(videoEntity, choosedResolution))
            youtubeContext.downloadVideo()
        elif 'www.tiktok.com' in url:
            tiktokContext = VideoContext(TiktokVideoStrategy(videoEntity))
            tiktokContext.downloadVideo()
        elif 'x.com' in url:
            twitterContext = VideoContext(TwitterVideoStrategy(videoEntity))
            twitterContext.downloadVideo()
        elif 'www.instagram.com' in url:
            instagramContext = VideoContext(InstagramVideoStrategy(videoEntity))
            instagramContext.downloadVideo()
