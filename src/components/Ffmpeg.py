import ffmpeg

class Ffmpeg:

    def mergeAudioVideo(videoFile: str, audioFile: str, outPutFile: str) -> None:
        try:
            videoStream = ffmpeg.input(videoFile)
            audioStream = ffmpeg.input(audioFile)
            outPut = ffmpeg.output(
                videoStream.video,
                audioStream.audio,
                outPutFile,
                vcodec='copy',
                acodec='aac',
                shortest=None
            )
            print(f"Starting merging files to: {outPutFile}")   
            ffmpeg.run(outPut, overwrite_output=True)
            print(f"Merging finished to: {outPutFile}") 
        except Exception as e:
            print(f"Error on merging files: {e}")  

