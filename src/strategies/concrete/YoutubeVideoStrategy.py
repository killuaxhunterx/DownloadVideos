from strategies.interfaces.VideoInterface import VideoInterface
from pytubefix import YouTube
from components.Ffmpeg import Ffmpeg    
from model.VideoEntity import VideoEntity
from pytubefix.cli import on_progress
from platformdirs import user_downloads_dir

class YoutubeVideoStrategy(VideoInterface):

    def __init__(self, videoEntity: VideoEntity, resolution: str):
        super().__init__()
        self.videoEntity = videoEntity
        self.resolution = resolution
        if 'p' in self.resolution:
            self.resolution = self.resolution.replace('p', '')

    def downloadVideoAndAudioToMerge(self) -> None:
        try:
            if self.videoEntity.url not in "https://www.youtube.com":
                self.videoEntity.url.replace("www.youtube.com", "https://www.youtube.com")
            yt: YouTube = YouTube(self.videoEntity.url, on_progress_callback=on_progress)
            video = yt.streams.filter(adaptive=True).filter(resolution=f'{self.resolution + 'p'}').first()
            audio = yt.streams.filter(only_audio=True).first()
            pathVideo = video.download(output_path='./data')
            pathAudio = audio.download(output_path='./data')
            Ffmpeg.mergeAudioVideo(pathVideo, pathAudio, user_downloads_dir() + f'/{yt.title + self.resolution+'p'}.mp4')
        except Exception as e:
            print(F"Error in downloading video and audio: {e}")
    
    def downloadVideo(self) -> None:
        print(f"🔗 Tentando baixar: {self.videoEntity.url}")
        yt: YouTube = YouTube(self.videoEntity.url)
        print(f"TItulo: {yt.title}")
        self.downloadVideoAndAudioToMerge()
        print("Download concluido✅")
