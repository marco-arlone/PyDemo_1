# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QDialog
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Slot, QTimer, QCoreApplication

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_maindialog import Ui_MainDialog

class MainDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainDialog()
        self.ui.setupUi(self)
        self.timerClick = QTimer()
        self.timerClick.setSingleShot(True)
        self.timerBlink = QTimer()
        self.blinkEnable = False
        self.blinkStateOn = True
        self.ui.lineEdit_Dec.setText('0')
        self.ui.lineEdit_Hex.setText('0')
        self.ui.comboBox_State.addItem('Idle', 0)
        self.ui.comboBox_State.addItem('Slow', 1)
        self.ui.comboBox_State.addItem('Fast', 2)
        self.ui.comboBox_State.addItem('Stopped', 3)
        s = '<H1>Title</H1><HR><i>Italic</i><br><b>Bold</b><br>image: <img src="led-on-th.png" width=16 height=16>'
        self.ui.label_Html.setText(s)
        # updateUi
        self.updateUi()
        # connect
        self.ui.pushButton_Quit.clicked.connect(QCoreApplication.quit)
        self.ui.pushButton_Clear.clicked.connect(self.ui.lineEdit.clear)
        self.ui.pushButton_Preset.clicked.connect(self.preset)
        self.ui.lineEdit.textChanged.connect(self.updateUi)
        self.ui.pushButton_Click.clicked.connect(self.click)
        self.ui.pushButton_Blink.clicked.connect(self.blink)
        self.timerClick.timeout.connect(self.clickTimeout)
        self.timerBlink.timeout.connect(self.blinkTimeout)
        self.ui.lineEdit_Dec.textChanged.connect(self.decChanged)
        self.ui.lineEdit_Hex.textChanged.connect(self.hexChanged)
        self.ui.checkBox_Enable.stateChanged.connect(self.updateUi)
        self.ui.comboBox_State.currentIndexChanged.connect(self.onStateChanged)

    @Slot()
    def updateUi(self):
        self.ui.pushButton_Clear.setEnabled(self.ui.lineEdit.text() != '')
        self.ui.toolButton_A.setEnabled(self.ui.checkBox_Enable.isChecked())
        self.ui.toolButton_B.setEnabled(self.ui.checkBox_Enable.isChecked())
        self.ui.toolButton_C.setEnabled(self.ui.checkBox_Enable.isChecked())

    @Slot()
    def preset(self):
        self.ui.lineEdit.setText('ABCDEF')

    @Slot()
    def click(self):
        self.ui.label_Led.setPixmap(QPixmap(u"led-on-th.png"))
        self.timerClick.start(500)

    @Slot()
    def clickTimeout(self):
        self.ui.label_Led.setPixmap(QPixmap(u"led-off-th.png"))

    @Slot()
    def blink(self):
        if self.blinkEnable:
            self.ui.label_LedBlink.setPixmap(QPixmap(u"led-off-th.png"))
            self.blinkEnable = False
            self.blinkStateOn = True
            self.timerBlink.stop()
        else:
            self.ui.label_LedBlink.setPixmap(QPixmap(u"led-on-th.png"))
            self.blinkEnable = True
            self.blinkStateOn = True
            self.timerBlink.start(300)

    @Slot()
    def blinkTimeout(self):
        if self.blinkEnable:
            if self.blinkStateOn:
                self.blinkStateOn = False
                self.ui.label_LedBlink.setPixmap(QPixmap(u"led-off-th.png"))
            else:
                self.blinkStateOn = True
                self.ui.label_LedBlink.setPixmap(QPixmap(u"led-on-th.png"))

    Slot(str)
    def decChanged(self, s):
        try:
            value = int(s)
            self.ui.lineEdit_Hex.setText(f'{value:X}')
        except ValueError:
            self.ui.lineEdit_Hex.setText('#')

    @Slot(str)
    def hexChanged(self, s):
        try:
            value = int(s, 16)
            self.ui.lineEdit_Dec.setText(f'{value}')
        except ValueError:
            self.ui.lineEdit_Dec.setText('#')

    @Slot(int)
    def onStateChanged(self, state):
        self.ui.label_State.setText(str(state))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainDialog()
    widget.show()
    sys.exit(app.exec())
