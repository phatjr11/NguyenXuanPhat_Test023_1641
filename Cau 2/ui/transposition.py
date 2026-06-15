# -*- coding: utf-8 -*-

import sys
import requests
from PyQt5 import QtCore, QtGui, QtWidgets

# URL của Flask API (api.py chạy ở port 5000)
API_BASE_URL = "http://localhost:5000"


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(680, 460)

        # ----- Title Label -----
        self.label_title = QtWidgets.QLabel(Dialog)
        self.label_title.setGeometry(QtCore.QRect(140, 20, 400, 51))
        font_title = QtGui.QFont()
        font_title.setPointSize(22)
        font_title.setBold(True)
        font_title.setWeight(75)
        self.label_title.setFont(font_title)
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_title.setObjectName("label_title")

        # ----- Plain Text -----
        self.lbl_plain = QtWidgets.QLabel(Dialog)
        self.lbl_plain.setGeometry(QtCore.QRect(20, 110, 91, 16))
        font12 = QtGui.QFont()
        font12.setPointSize(12)
        self.lbl_plain.setFont(font12)
        self.lbl_plain.setObjectName("lbl_plain")

        self.txt_plain_text = QtWidgets.QTextEdit(Dialog)
        self.txt_plain_text.setGeometry(QtCore.QRect(120, 90, 250, 71))
        self.txt_plain_text.setObjectName("txt_plain_text")

        # ----- Key -----
        self.lbl_key = QtWidgets.QLabel(Dialog)
        self.lbl_key.setGeometry(QtCore.QRect(20, 190, 91, 16))
        self.lbl_key.setFont(font12)
        self.lbl_key.setObjectName("lbl_key")

        self.txt_key = QtWidgets.QLineEdit(Dialog)
        self.txt_key.setGeometry(QtCore.QRect(120, 185, 250, 28))
        self.txt_key.setObjectName("txt_key")
        self.txt_key.setPlaceholderText("Nhập khóa (số nguyên dương)")

        # ----- Cipher Text -----
        self.lbl_cipher = QtWidgets.QLabel(Dialog)
        self.lbl_cipher.setGeometry(QtCore.QRect(20, 250, 91, 16))
        self.lbl_cipher.setFont(font12)
        self.lbl_cipher.setObjectName("lbl_cipher")

        self.txt_cipher_text = QtWidgets.QTextEdit(Dialog)
        self.txt_cipher_text.setGeometry(QtCore.QRect(120, 230, 250, 71))
        self.txt_cipher_text.setObjectName("txt_cipher_text")

        # ----- Encrypt / Decrypt Buttons -----
        self.btn_encrypt = QtWidgets.QPushButton(Dialog)
        self.btn_encrypt.setGeometry(QtCore.QRect(120, 330, 100, 30))
        self.btn_encrypt.setObjectName("btn_encrypt")

        self.btn_decrypt = QtWidgets.QPushButton(Dialog)
        self.btn_decrypt.setGeometry(QtCore.QRect(270, 330, 100, 30))
        self.btn_decrypt.setObjectName("btn_decrypt")

        # ----- Result -----
        self.lbl_result = QtWidgets.QLabel(Dialog)
        self.lbl_result.setGeometry(QtCore.QRect(400, 90, 91, 16))
        self.lbl_result.setFont(font12)
        self.lbl_result.setObjectName("lbl_result")

        self.txt_result = QtWidgets.QTextEdit(Dialog)
        self.txt_result.setGeometry(QtCore.QRect(400, 110, 260, 200))
        self.txt_result.setObjectName("txt_result")
        self.txt_result.setReadOnly(True)

        # ----- Clear Button -----
        self.btn_clear = QtWidgets.QPushButton(Dialog)
        self.btn_clear.setGeometry(QtCore.QRect(440, 330, 100, 30))
        self.btn_clear.setObjectName("btn_clear")

        # ----- Status Label -----
        self.lbl_status = QtWidgets.QLabel(Dialog)
        self.lbl_status.setGeometry(QtCore.QRect(20, 400, 640, 30))
        font_status = QtGui.QFont()
        font_status.setPointSize(10)
        self.lbl_status.setFont(font_status)
        self.lbl_status.setAlignment(QtCore.Qt.AlignCenter)
        self.lbl_status.setObjectName("lbl_status")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Transposition Cipher"))
        self.label_title.setText(_translate("Dialog", "TRANSPOSITION CIPHER"))
        self.lbl_plain.setText(_translate("Dialog", "Plain Text"))
        self.lbl_key.setText(_translate("Dialog", "Key"))
        self.lbl_cipher.setText(_translate("Dialog", "Cipher Text"))
        self.lbl_result.setText(_translate("Dialog", "Result"))
        self.btn_encrypt.setText(_translate("Dialog", "Encrypt"))
        self.btn_decrypt.setText(_translate("Dialog", "Decrypt"))
        self.btn_clear.setText(_translate("Dialog", "Clear"))
        self.lbl_status.setText(_translate("Dialog", ""))


class TranspositionDialog(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        # Connect buttons to handlers
        self.ui.btn_encrypt.clicked.connect(self.handle_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.handle_decrypt)
        self.ui.btn_clear.clicked.connect(self.handle_clear)

    def get_key(self):
        """Lấy và kiểm tra key từ input."""
        key_text = self.ui.txt_key.text().strip()
        if not key_text:
            self.show_status("Lỗi: Vui lòng nhập khóa!", error=True)
            return None
        try:
            key = int(key_text)
            if key <= 0:
                self.show_status("Lỗi: Khóa phải là số nguyên dương!", error=True)
                return None
            return key
        except ValueError:
            self.show_status("Lỗi: Khóa phải là số nguyên!", error=True)
            return None

    def handle_encrypt(self):
        """Mã hóa plain text - gọi API /api/transposition/encrypt."""
        plain_text = self.ui.txt_plain_text.toPlainText().strip()
        if not plain_text:
            self.show_status("Lỗi: Vui lòng nhập Plain Text!", error=True)
            return

        key = self.get_key()
        if key is None:
            return

        try:
            response = requests.post(
                f"{API_BASE_URL}/api/transposition/encrypt",
                json={"plain_text": plain_text, "key": key},
                timeout=5
            )
            if response.status_code == 200:
                data = response.json()
                # api.py trả về 'encrypted_text'
                encrypted = data.get("encrypted_text", "")
                self.ui.txt_cipher_text.setPlainText(encrypted)
                self.ui.txt_result.setPlainText(
                    f"[Encrypt]\n"
                    f"Plain Text : {plain_text}\n"
                    f"Key        : {key}\n"
                    f"Cipher Text: {encrypted}"
                )
                self.show_status("Mã hóa thành công!", error=False)
            else:
                self.show_status(f"Lỗi API: {response.status_code} - {response.text}", error=True)

        except requests.exceptions.ConnectionError:
            self.show_status("Lỗi: Không kết nối được API. Hãy chạy api.py trước!", error=True)
        except requests.exceptions.Timeout:
            self.show_status("Lỗi: API timeout!", error=True)
        except Exception as e:
            self.show_status(f"Lỗi: {str(e)}", error=True)

    def handle_decrypt(self):
        """Giải mã cipher text - gọi API /api/transposition/decrypt."""
        cipher_text = self.ui.txt_cipher_text.toPlainText().strip()
        if not cipher_text:
            self.show_status("Lỗi: Vui lòng nhập Cipher Text!", error=True)
            return

        key = self.get_key()
        if key is None:
            return

        try:
            response = requests.post(
                f"{API_BASE_URL}/api/transposition/decrypt",
                json={"cipher_text": cipher_text, "key": key},
                timeout=5
            )
            if response.status_code == 200:
                data = response.json()
                # api.py trả về 'decrypted_text'
                decrypted = data.get("decrypted_text", "")
                self.ui.txt_plain_text.setPlainText(decrypted)
                self.ui.txt_result.setPlainText(
                    f"[Decrypt]\n"
                    f"Cipher Text : {cipher_text}\n"
                    f"Key         : {key}\n"
                    f"Plain Text  : {decrypted}"
                )
                self.show_status("Giải mã thành công!", error=False)
            else:
                self.show_status(f"Lỗi API: {response.status_code} - {response.text}", error=True)

        except requests.exceptions.ConnectionError:
            self.show_status("Lỗi: Không kết nối được API. Hãy chạy api.py trước!", error=True)
        except requests.exceptions.Timeout:
            self.show_status("Lỗi: API timeout!", error=True)
        except Exception as e:
            self.show_status(f"Lỗi: {str(e)}", error=True)

    def handle_clear(self):
        """Xóa tất cả các trường nhập liệu."""
        self.ui.txt_plain_text.clear()
        self.ui.txt_key.clear()
        self.ui.txt_cipher_text.clear()
        self.ui.txt_result.clear()
        self.ui.lbl_status.setText("")
        self.ui.lbl_status.setStyleSheet("")

    def show_status(self, message, error=False):
        """Hiển thị trạng thái."""
        self.ui.lbl_status.setText(message)
        if error:
            self.ui.lbl_status.setStyleSheet("color: red;")
        else:
            self.ui.lbl_status.setStyleSheet("color: green;")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    dialog = TranspositionDialog()
    dialog.show()
    sys.exit(app.exec_())
