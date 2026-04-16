import os
from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QFileDialog,
    QLabel, QPushButton, QListWidget,
    QHBoxLayout, QVBoxLayout
)
from PyQt5.QtCore import Qt

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PIL import Image
from PIL.ImageFilter import (
    BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
    EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN,
    GaussianBlur,UnsharpMask
)

app = QApplication([])
window = QWidget()
window.resize(700,500)
window.setWindowTitle ("Easy Editor")

image_label = QLabel("Картинка")
button_director = QPushButton("Папка")
button_left = QPushButton("Вліво")
button_right = QPushButton("Вправо")
button_mirror = QPushButton("Дзеркало")
button_sharp = QPushButton("Різкість")
button_nw = QPushButton("Ч/Б")
file_list = QListWidget()

button_blur = QPushButton("Розмитя")
button_smooth = QPushButton("Згладжування")
button_detalil = QPushButton("Деталізація")
button_emboss = QPushButton("Тиснення")
button_gaussian = QPushButton("По Гаусу")

button_contour = QPushButton("Контур")
button_edge_enhance_more = QPushButton("Покращення Крайів")
button_smooth_more = QPushButton("Згладження Більше")
button_edge_enhance = QPushButton("Покращення Крайів")
button_unsharpmask = QPushButton("Маска Нерізкості")

row = QHBoxLayout()
col1 = QVBoxLayout()
col2 = QVBoxLayout()
col1.addWidget(button_director)
col1.addWidget(file_list)
col2.addWidget(image_label)
row_buttons = QHBoxLayout()
row_buttons.addWidget(button_left)
row_buttons.addWidget(button_right)
row_buttons.addWidget(button_mirror)
row_buttons.addWidget(button_sharp)
row_buttons.addWidget(button_nw)

row2_buttons = QHBoxLayout()
row2_buttons.addWidget(button_blur)
row2_buttons.addWidget(button_smooth)
row2_buttons.addWidget(button_detalil)
row2_buttons.addWidget(button_emboss)
row2_buttons.addWidget(button_gaussian)

row3_buttons = QHBoxLayout()
row3_buttons.addWidget(button_contour)
row3_buttons.addWidget(button_edge_enhance_more)
row3_buttons.addWidget(button_smooth_more)
row3_buttons.addWidget(button_edge_enhance)
row3_buttons.addWidget(button_unsharpmask)

col2.addLayout(row_buttons)

col2.addLayout(row2_buttons)

col2.addLayout(row3_buttons)

row.addLayout(col1)
row.addLayout(col2)

window.setLayout(row)
window.show()

work_director = ''

def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)
    return result

def chooseDirectory():
    global work_director
    work_director = QFileDialog.getExistingDirectory()

def schowFileList():
    exceptions = ['.jpg', '.jpeg', '.png', '.bmp', '.webp', '.gif']
    chooseDirectory()
    filenames = filter(os.listdir(work_director), exceptions)
    file_list.clear()
    for filename in filenames:
        file_list.addItem(filename)

button_director.clicked.connect(schowFileList)

class ImageProcecessor():
    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.save_dir = "Modded/"

    def loadImage(self, dir, filename):    
        self.dir = dir
        self.filename = filename
        image_path = os.path.join(dir, filename)
        self.image = Image.open(image_path)

    def schowImage(self,path):
        image_label.hide()
        pixmapimage = QPixmap(path)
        w, h = image_label.width(), image_label.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        image_label.setPixmap(pixmapimage)
        image_label.show()

    def do_contour(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(CONTOUR)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_edge_enhance_more(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(EDGE_ENHANCE_MORE)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_smooth_more(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(SMOOTH_MORE)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_edge_enhance(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(EDGE_ENHANCE)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_unsharpmask(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(UnsharpMask)
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_blur(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(BLUR)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_smooth(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(SMOOTH)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_detalil(self):
        self.imagpe = self.image.convert("RGB")
        self.image = self.image.filter(DETAIL)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_emboss(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(EMBOSS)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_gaussin(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(GaussianBlur)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_blackwhite(self):
        self.image = self.image.convert("L")
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_sharp(self):
        self.image = self.image.convert("RGB")
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(self.dir, self.save_dir, self.filename)
        self.schowImage(image_path)

    def saveImage(self):
        path = os.path.join(self.dir, self.save_dir)
        if not (os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        image_path = os.path.join(path, self.filename)
        self.image.save(image_path)

def schowChosenImage():    
    if file_list.currentRow() >= 0:
       filename = file_list.currentItem().text() 
       workimage.loadImage(work_director, filename)
       image_patch = os.path.join(workimage.dir, workimage.filename)
       workimage.schowImage(image_patch)

workimage = ImageProcecessor()
file_list.currentRowChanged.connect(schowChosenImage)
button_nw.clicked.connect(workimage.do_blackwhite)
button_left.clicked.connect(workimage.do_left)
button_right.clicked.connect(workimage.do_right)
button_mirror.clicked.connect(workimage.do_flip)
button_sharp.clicked.connect(workimage.do_sharp)

button_blur.clicked.connect(workimage.do_blur)
button_smooth.clicked.connect(workimage.do_smooth)
button_detalil.clicked.connect(workimage.do_detalil)
button_emboss.clicked.connect(workimage.do_emboss)
button_gaussian.clicked.connect(workimage.do_gaussin)

button_contour.clicked.connect(workimage.do_contour)
button_edge_enhance_more.clicked.connect(workimage.do_edge_enhance_more)
button_smooth_more.clicked.connect(workimage.do_smooth_more)
button_edge_enhance.clicked.connect(workimage.do_edge_enhance)
button_unsharpmask.clicked.connect(workimage.do_unsharpmask)



app.exec()

