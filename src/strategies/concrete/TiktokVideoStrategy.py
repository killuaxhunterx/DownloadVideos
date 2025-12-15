from strategies.interfaces.VideoInterface import VideoInterface
from model.VideoEntity import VideoEntity
from platformdirs import user_downloads_dir
import yt_dlp

class TiktokVideoStrategy(VideoInterface):

    def __init__(self, videoEntity: VideoEntity):
        super().__init__()
        self.videoEntity = videoEntity
        
    def downloadVideo(self) -> None:
        ydl_opts = {
        'cookiesfrombrowser': ('brave',),
        'outtmpl': user_downloads_dir()+'/'+'%(title)s-%(id)s.%(ext)s',
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
        'merge_output_format': 'mp4',
        }

        try: 
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print(f"🔗 Tentando baixar: {self.videoEntity.url}")
                ydl.download([self.videoEntity.url])
                print(f"✅ Download concluído")
        except Exception as e:
            print(f'Erro on downloading twitter video: {e}')
        
    
