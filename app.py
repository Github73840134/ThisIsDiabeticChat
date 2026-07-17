import os,sys,shutil
os.chdir(os.path.dirname(__file__))
sys.path.insert(0,os.path.join(os.getcwd(),'libs'))
TEMPDIR = f"{os.environ["USERPROFILE"]}\\AppData\\Local\\Temp"
try:
	os.mkdir(os.path.join(TEMPDIR,"ThisDiabeticChat"))
except FileExistsError:
	pass
except Exception as e:
	print(e)
	exit()
shutil.copy('assets/base.gif',os.path.join(TEMPDIR,"ThisDiabeticChat","result.gif"))
from PyQt6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
	QMetaObject, QObject, QPoint, QRect,
	QSize, QTime, QUrl, Qt,QTimer)
from PyQt6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
	QCursor, QFont, QFontDatabase, QGradient,
	QIcon, QImage, QKeySequence, QLinearGradient,
	QPainter, QPalette, QPixmap, QRadialGradient,
	QTransform,QMovie)
from PyQt6.QtWidgets import (QApplication, QCheckBox, QComboBox, QGridLayout,
	QGroupBox, QHBoxLayout, QLabel, QLayout,
	QLineEdit, QMainWindow, QMenu, QMenuBar,
	QPushButton, QSizePolicy, QSlider, QSpacerItem,
	QSpinBox, QStatusBar, QVBoxLayout, QWidget)
import webcolors
from PIL import Image,ImageSequence,ImageDraw,ImageFont
class Ui_MainWindow(object):
	def setupUi(self, MainWindow):
		if not MainWindow.objectName():
			MainWindow.setObjectName(u"MainWindow")
		MainWindow.resize(794, 579)
		sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
		sizePolicy.setHorizontalStretch(0)
		sizePolicy.setVerticalStretch(0)
		sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
		MainWindow.setSizePolicy(sizePolicy)
		self.actionLoad_Pallete = QAction(MainWindow)
		self.actionLoad_Pallete.setObjectName(u"actionLoad_Pallete")
		self.actionSave_Pallet = QAction(MainWindow)
		self.actionSave_Pallet.setObjectName(u"actionSave_Pallet")
		self.actionExport = QAction(MainWindow)
		self.actionExport.setObjectName(u"actionExport")
		self.actionGo_to_repo_page = QAction(MainWindow)
		self.actionGo_to_repo_page.setObjectName(u"actionGo_to_repo_page")
		self.centralwidget = QWidget(MainWindow)
		self.centralwidget.setObjectName(u"centralwidget")
		self.gridLayout_5 = QGridLayout(self.centralwidget)
		self.gridLayout_5.setObjectName(u"gridLayout_5")
		self.auto_generate = QCheckBox(self.centralwidget)
		self.auto_generate.setObjectName(u"auto_generate")
		self.auto_generate.setChecked(True)

		self.gridLayout_5.addWidget(self.auto_generate, 1, 0, 1, 1)

		self.gridLayout_2 = QGridLayout()
		self.gridLayout_2.setObjectName(u"gridLayout_2")
		self.gridLayout_2.setContentsMargins(-1, -1, 0, -1)
		self.verticalLayout_6 = QVBoxLayout()
		self.verticalLayout_6.setSpacing(0)
		self.verticalLayout_6.setObjectName(u"verticalLayout_6")
		self.verticalLayout_6.setContentsMargins(-1, 0, -1, -1)
		self.label_result = QLabel(self.centralwidget)
		self.label_result.setObjectName(u"label_result")

		self.verticalLayout_6.addWidget(self.label_result)

		self.result = QLabel(self.centralwidget)
		self.movie = QMovie(os.path.join(TEMPDIR,"ThisDiabeticChat",'result.gif'))
		
		self.result.setObjectName(u"result")
		self.result.setMovie(self.movie)
		self.movie.start()

		self.verticalLayout_6.addWidget(self.result)

		self.horizontalLayout_7 = QHBoxLayout()
		self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
		self.copytoclipboard = QPushButton(self.centralwidget)
		self.copytoclipboard.setObjectName(u"copytoclipboard")

		self.horizontalLayout_7.addWidget(self.copytoclipboard)

		self.save = QPushButton(self.centralwidget)
		self.save.setObjectName(u"save")

		self.horizontalLayout_7.addWidget(self.save)


		self.verticalLayout_6.addLayout(self.horizontalLayout_7)


		self.gridLayout_2.addLayout(self.verticalLayout_6, 1, 2, 1, 1)

		self.generate = QPushButton(self.centralwidget)
		self.generate.setObjectName(u"generate")
		self.generate.setMinimumSize(QSize(0, 150))

		self.gridLayout_2.addWidget(self.generate, 1, 0, 1, 1)

		self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

		self.gridLayout_2.addItem(self.horizontalSpacer, 1, 1, 1, 1)


		self.gridLayout_5.addLayout(self.gridLayout_2, 14, 0, 1, 1)

		self.label_copyright = QLabel(self.centralwidget)
		self.label_copyright.setObjectName(u"label_copyright")
		sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
		sizePolicy1.setHorizontalStretch(0)
		sizePolicy1.setVerticalStretch(0)
		sizePolicy1.setHeightForWidth(self.label_copyright.sizePolicy().hasHeightForWidth())
		self.label_copyright.setSizePolicy(sizePolicy1)

		self.gridLayout_5.addWidget(self.label_copyright, 5, 0, 1, 1)

		self.horizontalLayout_4 = QHBoxLayout()
		self.horizontalLayout_4.setSpacing(0)
		self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
		self.horizontalLayout_4.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
		self.horizontalLayout_4.setContentsMargins(-1, -1, 0, -1)
		self.groupBox = QGroupBox(self.centralwidget)
		self.groupBox.setObjectName(u"groupBox")
		sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
		sizePolicy2.setHorizontalStretch(0)
		sizePolicy2.setVerticalStretch(0)
		sizePolicy2.setHeightForWidth(self.groupBox.sizePolicy().hasHeightForWidth())
		self.groupBox.setSizePolicy(sizePolicy2)
		self.label_3 = QLabel(self.groupBox)
		self.label_3.setObjectName(u"label_3")
		self.label_3.setGeometry(QRect(10, 100, 101, 31))
		self.label_2 = QLabel(self.groupBox)
		self.label_2.setObjectName(u"label_2")
		self.label_2.setGeometry(QRect(10, 60, 49, 31))
		self.callee_name = QLineEdit(self.groupBox)
		self.callee_name.setObjectName(u"callee_name")
		self.callee_name.setGeometry(QRect(50, 60, 113, 31))
		self.callee_effects = QComboBox(self.groupBox)
		self.callee_effects.addItem("")
		self.callee_effects.addItem("")
		self.callee_effects.addItem("")
		self.callee_effects.addItem("")
		self.callee_effects.addItem("")
		self.callee_effects.setObjectName(u"callee_effects")
		self.callee_effects.setGeometry(QRect(110, 100, 191, 31))
		self.label = QLabel(self.groupBox)
		self.label.setObjectName(u"label")
		self.label.setGeometry(QRect(10, 20, 49, 31))
		self.caller_name = QLineEdit(self.groupBox)
		self.caller_name.setObjectName(u"caller_name")
		self.caller_name.setGeometry(QRect(50, 20, 113, 31))

		self.horizontalLayout_4.addWidget(self.groupBox)

		self.groupBox_2 = QGroupBox(self.centralwidget)
		self.groupBox_2.setObjectName(u"groupBox_2")
		sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
		sizePolicy3.setHorizontalStretch(0)
		sizePolicy3.setVerticalStretch(0)
		sizePolicy3.setHeightForWidth(self.groupBox_2.sizePolicy().hasHeightForWidth())
		self.groupBox_2.setSizePolicy(sizePolicy3)
		self.groupBox_3 = QGroupBox(self.groupBox_2)
		self.groupBox_3.setObjectName(u"groupBox_3")
		self.groupBox_3.setGeometry(QRect(10, 20, 181, 161))
		sizePolicy3.setHeightForWidth(self.groupBox_3.sizePolicy().hasHeightForWidth())
		self.groupBox_3.setSizePolicy(sizePolicy3)
		self.caller_color_r_slider = QSlider(self.groupBox_3)
		self.caller_color_r_slider.setObjectName(u"caller_color_r_slider")
		self.caller_color_r_slider.setGeometry(QRect(90, 20, 81, 21))
		self.caller_color_r_slider.setMaximum(255)
		self.caller_color_r_slider.setPageStep(10)
		self.caller_color_r_slider.setValue(255)
		self.caller_color_r_slider.setSliderPosition(255)
		self.caller_color_r_slider.setOrientation(Qt.Orientation.Horizontal)
		self.caller_color_g_slider = QSlider(self.groupBox_3)
		self.caller_color_g_slider.setObjectName(u"caller_color_g_slider")
		self.caller_color_g_slider.setGeometry(QRect(90, 50, 81, 16))
		self.caller_color_g_slider.setMaximum(255)
		self.caller_color_g_slider.setValue(255)
		self.caller_color_g_slider.setOrientation(Qt.Orientation.Horizontal)
		self.caller_color_b_slider = QSlider(self.groupBox_3)
		self.caller_color_b_slider.setObjectName(u"caller_color_b_slider")
		self.caller_color_b_slider.setGeometry(QRect(90, 80, 81, 16))
		self.caller_color_b_slider.setMaximum(255)
		self.caller_color_b_slider.setValue(255)
		self.caller_color_b_slider.setOrientation(Qt.Orientation.Horizontal)
		self.label_caller_color_r = QLabel(self.groupBox_3)
		self.label_caller_color_r.setObjectName(u"label_caller_color_r")
		self.label_caller_color_r.setGeometry(QRect(10, 20, 16, 21))
		self.label_caller_color_g = QLabel(self.groupBox_3)
		self.label_caller_color_g.setObjectName(u"label_caller_color_g")
		self.label_caller_color_g.setGeometry(QRect(10, 50, 16, 21))
		self.label_caller_color_b = QLabel(self.groupBox_3)
		self.label_caller_color_b.setObjectName(u"label_caller_color_b")
		self.label_caller_color_b.setGeometry(QRect(10, 80, 16, 21))
		self.caller_color_b = QSpinBox(self.groupBox_3)
		self.caller_color_b.setObjectName(u"caller_color_b")
		self.caller_color_b.setGeometry(QRect(20, 80, 71, 21))
		self.caller_color_b.setMaximum(255)
		self.caller_color_b.setValue(255)
		self.caller_color_g = QSpinBox(self.groupBox_3)
		self.caller_color_g.setObjectName(u"caller_color_g")
		self.caller_color_g.setGeometry(QRect(20, 50, 71, 21))
		self.caller_color_g.setMaximum(255)
		self.caller_color_g.setValue(255)
		self.caller_color_r = QSpinBox(self.groupBox_3)
		self.caller_color_r.setObjectName(u"caller_color_r")
		self.caller_color_r.setGeometry(QRect(20, 20, 71, 21))
		self.caller_color_r.setMaximum(255)
		self.caller_color_r.setValue(255)
		self.caller_color_hex = QLineEdit(self.groupBox_3)
		self.caller_color_hex.setObjectName(u"caller_color_hex")
		self.caller_color_hex.setGeometry(QRect(40, 100, 113, 26))
		self.label_9 = QLabel(self.groupBox_3)
		self.label_9.setObjectName(u"label_9")
		self.label_9.setGeometry(QRect(10, 95, 31, 31))
		self.caller_color_preview = QLabel(self.groupBox_3)
		self.caller_color_preview.setObjectName(u"caller_color_preview")
		self.caller_color_preview.setGeometry(QRect(10, 130, 49, 16))
		self.groupBox_4 = QGroupBox(self.groupBox_2)
		self.groupBox_4.setObjectName(u"groupBox_4")
		self.groupBox_4.setGeometry(QRect(200, 20, 181, 161))
		sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
		sizePolicy4.setHorizontalStretch(1)
		sizePolicy4.setVerticalStretch(1)
		sizePolicy4.setHeightForWidth(self.groupBox_4.sizePolicy().hasHeightForWidth())
		self.groupBox_4.setSizePolicy(sizePolicy4)
		self.callee_color_r_slider = QSlider(self.groupBox_4)
		self.callee_color_r_slider.setObjectName(u"callee_color_r_slider")
		self.callee_color_r_slider.setGeometry(QRect(90, 20, 81, 21))
		self.callee_color_r_slider.setMaximum(255)
		self.callee_color_r_slider.setPageStep(10)
		self.callee_color_r_slider.setValue(255)
		self.callee_color_r_slider.setSliderPosition(255)
		self.callee_color_r_slider.setOrientation(Qt.Orientation.Horizontal)
		self.callee_color_g_slider = QSlider(self.groupBox_4)
		self.callee_color_g_slider.setObjectName(u"callee_color_g_slider")
		self.callee_color_g_slider.setGeometry(QRect(90, 50, 81, 16))
		self.callee_color_g_slider.setMaximum(255)
		self.callee_color_g_slider.setValue(255)
		self.callee_color_g_slider.setOrientation(Qt.Orientation.Horizontal)
		self.callee_color_b_slider = QSlider(self.groupBox_4)
		self.callee_color_b_slider.setObjectName(u"callee_color_b_slider")
		self.callee_color_b_slider.setGeometry(QRect(90, 80, 81, 16))
		self.callee_color_b_slider.setMaximum(255)
		self.callee_color_b_slider.setValue(255)
		self.callee_color_b_slider.setOrientation(Qt.Orientation.Horizontal)
		self.label_10 = QLabel(self.groupBox_4)
		self.label_10.setObjectName(u"label_10")
		self.label_10.setGeometry(QRect(10, 20, 16, 21))
		self.label_11 = QLabel(self.groupBox_4)
		self.label_11.setObjectName(u"label_11")
		self.label_11.setGeometry(QRect(10, 50, 16, 21))
		self.label_12 = QLabel(self.groupBox_4)
		self.label_12.setObjectName(u"label_12")
		self.label_12.setGeometry(QRect(10, 80, 16, 21))
		self.callee_color_b = QSpinBox(self.groupBox_4)
		self.callee_color_b.setObjectName(u"callee_color_b")
		self.callee_color_b.setGeometry(QRect(20, 80, 71, 21))
		self.callee_color_b.setMaximum(255)
		self.callee_color_b.setValue(255)
		self.callee_color_g = QSpinBox(self.groupBox_4)
		self.callee_color_g.setObjectName(u"callee_color_g")
		self.callee_color_g.setGeometry(QRect(20, 50, 71, 21))
		self.callee_color_g.setMaximum(255)
		self.callee_color_g.setValue(255)
		self.callee_color_r = QSpinBox(self.groupBox_4)
		self.callee_color_r.setObjectName(u"callee_color_r")
		self.callee_color_r.setGeometry(QRect(20, 20, 71, 21))
		self.callee_color_r.setMaximum(255)
		self.callee_color_r.setValue(255)
		self.callee_color_hex = QLineEdit(self.groupBox_4)
		self.callee_color_hex.setObjectName(u"callee_color_hex")
		self.callee_color_hex.setGeometry(QRect(40, 100, 113, 26))
		self.label_13 = QLabel(self.groupBox_4)
		self.label_13.setObjectName(u"label_13")
		self.label_13.setGeometry(QRect(10, 95, 31, 31))
		self.callee_color_preview = QLabel(self.groupBox_4)
		self.callee_color_preview.setObjectName(u"callee_color_preview")
		self.callee_color_preview.setGeometry(QRect(10, 130, 161, 16))

		self.horizontalLayout_4.addWidget(self.groupBox_2)


		self.gridLayout_5.addLayout(self.horizontalLayout_4, 0, 0, 1, 1)

		self.label_url = QLabel(self.centralwidget)
		self.label_url.setObjectName(u"label_url")
		sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
		sizePolicy5.setHorizontalStretch(0)
		sizePolicy5.setVerticalStretch(0)
		sizePolicy5.setHeightForWidth(self.label_url.sizePolicy().hasHeightForWidth())
		self.label_url.setSizePolicy(sizePolicy5)

		self.gridLayout_5.addWidget(self.label_url, 7, 0, 1, 1)

		self.label_version = QLabel(self.centralwidget)
		self.label_version.setObjectName(u"label_version")
		sizePolicy1.setHeightForWidth(self.label_version.sizePolicy().hasHeightForWidth())
		self.label_version.setSizePolicy(sizePolicy1)
		self.label_version.setLineWidth(1)
		self.label_version.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
		self.label_version.setMargin(0)
		self.label_version.setIndent(0)

		self.gridLayout_5.addWidget(self.label_version, 4, 0, 1, 1)

		MainWindow.setCentralWidget(self.centralwidget)
		self.menubar = QMenuBar(MainWindow)
		self.menubar.setObjectName(u"menubar")
		self.menubar.setGeometry(QRect(0, 0, 794, 33))
		self.menuFile = QMenu(self.menubar)
		self.menuFile.setObjectName(u"menuFile")
		MainWindow.setMenuBar(self.menubar)
		self.statusbar = QStatusBar(MainWindow)
		self.statusbar.setObjectName(u"statusbar")
		MainWindow.setStatusBar(self.statusbar)

		self.menubar.addAction(self.menuFile.menuAction())
		self.menuFile.addAction(self.actionLoad_Pallete)
		self.menuFile.addAction(self.actionSave_Pallet)
		self.menuFile.addAction(self.actionGo_to_repo_page)

		self.retranslateUi(MainWindow)

		QMetaObject.connectSlotsByName(MainWindow)
	# setupUi

	def retranslateUi(self, MainWindow):
		MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
#if QT_CONFIG(statustip)
		MainWindow.setStatusTip(QCoreApplication.translate("MainWindow", u"Ready", None))
#endif // QT_CONFIG(statustip)
		self.actionLoad_Pallete.setText(QCoreApplication.translate("MainWindow", u"Load Pallete", None))
		self.actionSave_Pallet.setText(QCoreApplication.translate("MainWindow", u"Save Pallete", None))
		self.actionExport.setText(QCoreApplication.translate("MainWindow", u"Export", None))
		self.actionGo_to_repo_page.setText(QCoreApplication.translate("MainWindow", u"Go to repo page", None))
		self.auto_generate.setText(QCoreApplication.translate("MainWindow", u"Auto Generate", None))
		self.label_result.setText(QCoreApplication.translate("MainWindow", u"Result:", None))
		self.result.setText("")
		self.copytoclipboard.setText(QCoreApplication.translate("MainWindow", u"Copy to clipboard", None))
		self.save.setText(QCoreApplication.translate("MainWindow", u"Save", None))
		self.generate.setText(QCoreApplication.translate("MainWindow", u"Generate", None))
		self.label_copyright.setText(QCoreApplication.translate("MainWindow", u"(C)2026 Seth Edwards (Github73840134)", None))
		self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Text", None))
		self.label_3.setText(QCoreApplication.translate("MainWindow", u"Callee Alterations:", None))
		self.label_2.setText(QCoreApplication.translate("MainWindow", u"Callee:", None))
		self.callee_name.setText(QCoreApplication.translate("MainWindow", u"Owl", None))
		self.callee_effects.setItemText(0, QCoreApplication.translate("MainWindow", u"No alterations", None))
		self.callee_effects.setItemText(1, QCoreApplication.translate("MainWindow", u"(callee) unsurprisingly", None))
		self.callee_effects.setItemText(2, QCoreApplication.translate("MainWindow", u"Also (callee)", None))
		self.callee_effects.setItemText(3, QCoreApplication.translate("MainWindow", u"Also (callee) unsurprisingly", None))
		self.callee_effects.setItemText(4, "")

		self.label.setText(QCoreApplication.translate("MainWindow", u"Caller:", None))
		self.caller_name.setText(QCoreApplication.translate("MainWindow", u"Owl", None))
		self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"Effects", None))
		self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"Caller Color", None))
		self.label_caller_color_r.setText(QCoreApplication.translate("MainWindow", u"R", None))
		self.label_caller_color_g.setText(QCoreApplication.translate("MainWindow", u"G", None))
		self.label_caller_color_b.setText(QCoreApplication.translate("MainWindow", u"B", None))
		self.caller_color_hex.setText(QCoreApplication.translate("MainWindow", u"#ffffff", None))
		self.label_9.setText(QCoreApplication.translate("MainWindow", u"Hex:", None))
		self.caller_color_preview.setText(QCoreApplication.translate("MainWindow", u"Sample", None))
		self.groupBox_4.setTitle(QCoreApplication.translate("MainWindow", u"Callee Color", None))
		self.label_10.setText(QCoreApplication.translate("MainWindow", u"R", None))
		self.label_11.setText(QCoreApplication.translate("MainWindow", u"G", None))
		self.label_12.setText(QCoreApplication.translate("MainWindow", u"B", None))
		self.callee_color_hex.setText(QCoreApplication.translate("MainWindow", u"#ffffff", None))
		self.label_13.setText(QCoreApplication.translate("MainWindow", u"Hex:", None))
		self.callee_color_preview.setText(QCoreApplication.translate("MainWindow", u"Sample", None))
		self.label_url.setText(QCoreApplication.translate("MainWindow", u"https://github.com/Github73840134/ThisIsDiabeticChat", None))
		self.label_version.setText(QCoreApplication.translate("MainWindow", u"Version 1.0", None))
		self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
	# retranslateUi

TextOptions = [
	"{callee}",
	"{callee} unsurprisingly",
	"Also {callee}",
	"Also {callee} unsurprisingly",

]
import win32clipboard
import win32con

def copy_file_to_clipboard(path):
    # CF_HDROP data is a double-null-terminated UTF-16 string list
    data = ("\0" + path + "\0\0").encode("utf-16le")

    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardData(win32con.CF_HDROP, data)
    finally:
        win32clipboard.CloseClipboard()


class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		self.ui = Ui_MainWindow()
		self.ui.setupUi(self)
		self.setWindowTitle("This Is Diabetic Chat")
		# Connect signals to slots
		self.ui.generate.clicked.connect(self.generate_clicked)
		self.ui.caller_name.textEdited.connect(self.autogen)
		self.ui.callee_name.textEdited.connect(self.autogen)

		self.ui.callee_color_r_slider.valueChanged.connect(self.onsliderchange)
		self.ui.callee_color_g_slider.valueChanged.connect(self.onsliderchange)
		self.ui.callee_color_b_slider.valueChanged.connect(self.onsliderchange)
		self.ui.callee_color_r.valueChanged.connect(self.onvaluechange)
		self.ui.callee_color_g.valueChanged.connect(self.onvaluechange)
		self.ui.callee_color_b.valueChanged.connect(self.onvaluechange)
		self.ui.callee_color_hex.textEdited.connect(self.onhexchange)

		self.ui.caller_color_r_slider.valueChanged.connect(self.onsliderchange)
		self.ui.caller_color_g_slider.valueChanged.connect(self.onsliderchange)
		self.ui.caller_color_b_slider.valueChanged.connect(self.onsliderchange)
		self.ui.caller_color_r.valueChanged.connect(self.onvaluechange)
		self.ui.caller_color_g.valueChanged.connect(self.onvaluechange)
		self.ui.caller_color_b.valueChanged.connect(self.onvaluechange)
		self.ui.caller_color_hex.textEdited.connect(self.onhexchange)
	
		self.ui.callee_effects.currentIndexChanged.connect(self.autogen)

		self.ui.copytoclipboard.clicked.connect(self.copy_clicked)
		self.ui.save.clicked.connect(self.save_clicked)
		self.ui.auto_generate.toggled.connect(self.auto_generate_changed)
		self.generateImage()
	def onsliderchange(self):
		import webcolors
		r = self.ui.callee_color_r_slider.value()
		g = self.ui.callee_color_g_slider.value()
		b = self.ui.callee_color_b_slider.value()
		self.ui.callee_color_r.setValue(r)
		self.ui.callee_color_g.setValue(g)
		self.ui.callee_color_b.setValue(b)
		self.ui.callee_color_preview.setStyleSheet(f"color: {webcolors.rgb_to_hex((r,g,b))};")
		self.ui.callee_color_hex.setText(webcolors.rgb_to_hex((r,g,b)))
		r = self.ui.caller_color_r_slider.value()
		g = self.ui.caller_color_g_slider.value()
		b = self.ui.caller_color_b_slider.value()
		self.ui.caller_color_r.setValue(r)
		self.ui.caller_color_g.setValue(g)
		self.ui.caller_color_b.setValue(b)
		self.ui.caller_color_preview.setStyleSheet(f"color: {webcolors.rgb_to_hex((r,g,b))};")
		self.ui.caller_color_hex.setText(webcolors.rgb_to_hex((r,g,b)))
		self.autogen()
	def onhexchange(self):
		try:
			r,g,b = webcolors.hex_to_rgb(self.ui.callee_color_hex.text())
			self.ui.callee_color_r.setValue(r)
			self.ui.callee_color_g.setValue(g)
			self.ui.callee_color_b.setValue(b)
			self.ui.callee_color_r_slider.setValue(r)
			self.ui.callee_color_g_slider.setValue(g)
			self.ui.callee_color_b_slider.setValue(b)
			self.ui.caller_color_preview.setStyleSheet(f"color: {webcolors.rgb_to_hex((r,g,b))};")

			r,g,b = webcolors.hex_to_rgb(self.ui.caller_color_hex.text())
			self.ui.caller_color_r.setValue(r)
			self.ui.caller_color_g.setValue(g)
			self.ui.caller_color_b.setValue(b)
			self.ui.caller_color_r_slider.setValue(r)
			self.ui.caller_color_g_slider.setValue(g)
			self.ui.caller_color_b_slider.setValue(b)
			self.ui.caller_color_preview.setStyleSheet(f"color: {webcolors.rgb_to_hex((r,g,b))};")
			self.autogen()
		except:
			pass
	def onvaluechange(self):
		r = self.ui.callee_color_r.value()
		g = self.ui.callee_color_g.value()
		b = self.ui.callee_color_b.value()
		self.ui.callee_color_r_slider.setValue(r)
		self.ui.callee_color_g_slider.setValue(g)
		self.ui.callee_color_b_slider.setValue(b)
		self.ui.callee_color_preview.setStyleSheet(f"color: {webcolors.rgb_to_hex((r,g,b))};")
		self.ui.callee_color_hex.setText(webcolors.rgb_to_hex((r,g,b)))
		r = self.ui.caller_color_r.value()
		g = self.ui.caller_color_g.value()
		b = self.ui.caller_color_b.value()
		self.ui.caller_color_r_slider.setValue(r)
		self.ui.caller_color_g_slider.setValue(g)
		self.ui.caller_color_b_slider.setValue(b)
		self.ui.caller_color_preview.setStyleSheet(f"color: {webcolors.rgb_to_hex((r,g,b))};")
		self.ui.caller_color_hex.setText(webcolors.rgb_to_hex((r,g,b)))
		self.autogen()


	def autogen(self):
		if self.ui.auto_generate.isChecked():
			QTimer.singleShot(0,self.generateImage)
	def generateImage(self):
		self.setStatusTip("Generating...")
		self.ui.movie.stop()
		try:
			gif = Image.open("assets/base.gif")
			font = ImageFont.truetype("arial.ttf", 24)
			texta = self.ui.caller_name.text()
			textb = TextOptions[self.ui.callee_effects.currentIndex()].format(callee=self.ui.callee_name.text())


			frames = []
			durations = []

			for frame in ImageSequence.Iterator(gif):
				# Work in RGBA to preserve transparency
				img = frame.convert("RGBA")

				draw = ImageDraw.Draw(img)

				

				# Measure the text
				if len(frames) >= 24:
					bbox = draw.textbbox((0, 0), textb, font=font)
				else:
					bbox = draw.textbbox((0, 0), texta, font=font)
				text_width = bbox[2] - bbox[0]
				text_height = bbox[3] - bbox[1]

				# Center at the top
				x = (img.width - text_width) // 2
				y = (img.height - text_height) // 2
				if len(frames) >= 24:
					draw.text((x, y), textb, font=font, fill=self.ui.callee_color_hex.text())
				else:
					draw.text((x, y), texta, font=font, fill=self.ui.caller_color_hex.text())

				

				frames.append(img)
				durations.append(frame.info.get("duration", 100))

			frames[0].save(
				os.path.join(TEMPDIR,"ThisDiabeticChat",'result.gif'),
				save_all=True,
				append_images=frames[1:],
				duration=durations,
				loop=gif.info.get("loop", 0),
				disposal=2,
			)
		except Exception as e:
			self.setStatusTip(f"Error while generating: {str(e)}")
			return
			
		self.ui.movie.start()
		self.setStatusTip("Ready...")

	def generate_clicked(self):
		self.generateImage()

	def copy_clicked(self):
		import pyperclip
		from PyQt6.QtCore import QMimeData, QUrl

		path = os.path.join(TEMPDIR,"ThisDiabeticChat",'result.gif')

		mime = QMimeData()
		mime.setUrls([QUrl.fromLocalFile(path)])

		clipboard = app.clipboard()
		clipboard.setMimeData(mime)

	def save_clicked(self):
		from tkinter import filedialog,messagebox
		fn = filedialog.asksaveasfilename(defaultextension="gif")
		if fn != None:
			try:
				shutil.copy(os.path.join(TEMPDIR,"ThisDiabeticChat",'result.gif'),fn)
			except Exception as e:
				messagebox.showerror("Unable to save-This Is Diabetic Chat",f"An error occured while trying to save:\n{e}")


	def auto_generate_changed(self, checked):
		print("Auto generate:", checked)

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())