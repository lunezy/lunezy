print("AI Viral Clip Studio")
import sys
from PyQt6.QtWidgets import *
from moviepy.editor import VideoFileClip
import whisper
from googletrans import Translator

class AIClipStudio(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Viral Clip Studio")
        self.setGeometry(300,200,600,400)

        layout = QVBoxLayout()

        self.log = QTextEdit()
        self.log.setReadOnly(True)
        layout.addWidget(self.log)

        load = QPushButton("Video Yükle")
        load.clicked.connect(self.load_video)
        layout.addWidget(load)

        clip = QPushButton("Viral Clip Oluştur")
        clip.clicked.connect(self.make_clip)
        layout.addWidget(clip)

        subtitle = QPushButton("AI Altyazı + Çeviri")
        subtitle.clicked.connect(self.make_sub)
        layout.addWidget(subtitle)

        shorts = QPushButton("Shorts Formatı")
        shorts.clicked.connect(self.make_shorts)
        layout.addWidget(shorts)

        self.setLayout(layout)

    def log_text(self,text):
        self.log.append(text)

    def load_video(self):
        file,_ = QFileDialog.getOpenFileName()
        self.video=file
        self.log_text("Video: "+file)

    def make_clip(self):
        video=VideoFileClip(self.video)
        clip=video.subclip(0,30)
        clip.write_videofile("clip.mp4")
        self.log_text("Clip oluşturuldu")

    def make_sub(self):
        model=whisper.load_model("base")
        result=model.transcribe(self.video)

        translator=Translator()
        tr=translator.translate(result["text"],dest="tr")

        with open("subtitle.txt","w",encoding="utf8") as f:
            f.write(tr.text)

        self.log_text("Altyazı hazır")

    def make_shorts(self):
        video=VideoFileClip(self.video)
        clip=video.subclip(0,30)

        w,h=clip.size
        new_w=int(h*(9/16))

        crop=clip.crop(x_center=w/2,width=new_w)
        crop.write_videofile("shorts.mp4")

        self.log_text("Shorts hazır")

app=QApplication(sys.argv)
window=AIClipStudio()
window.show()
app.exec()
