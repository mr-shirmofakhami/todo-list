from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 500)
        MainWindow.setWindowTitle("To-Do List Manager")

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Main layout
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)

        # Add task section
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.lineEdit_newTask = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_newTask.setObjectName("lineEdit_newTask")
        self.pushButton_add = QtWidgets.QPushButton("Add Task", self.centralwidget)
        self.pushButton_add.setObjectName("pushButton_add")

        self.horizontalLayout.addWidget(self.lineEdit_newTask)
        self.horizontalLayout.addWidget(self.pushButton_add)
        self.verticalLayout.addLayout(self.horizontalLayout)

        # Task list
        self.listWidget_tasks = QtWidgets.QListWidget(self.centralwidget)
        self.listWidget_tasks.setObjectName("listWidget_tasks")
        self.verticalLayout.addWidget(self.listWidget_tasks)

        # Control buttons
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.pushButton_edit = QtWidgets.QPushButton("Edit Task", self.centralwidget)
        self.pushButton_delete = QtWidgets.QPushButton("Delete Task", self.centralwidget)
        self.pushButton_complete = QtWidgets.QPushButton("Mark Complete", self.centralwidget)
        self.pushButton_incomplete = QtWidgets.QPushButton("Mark Incomplete", self.centralwidget)

        self.pushButton_edit.setObjectName("pushButton_edit")
        self.pushButton_delete.setObjectName("pushButton_delete")
        self.pushButton_complete.setObjectName("pushButton_complete")
        self.pushButton_incomplete.setObjectName("pushButton_incomplete")

        self.horizontalLayout_2.addWidget(self.pushButton_edit)
        self.horizontalLayout_2.addWidget(self.pushButton_delete)
        self.horizontalLayout_2.addWidget(self.pushButton_complete)
        self.horizontalLayout_2.addWidget(self.pushButton_incomplete)
        self.verticalLayout.addLayout(self.horizontalLayout_2)

        MainWindow.setCentralWidget(self.centralwidget)

        # Status bar
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)