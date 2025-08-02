import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QMessageBox,
    QInputDialog, QFileDialog, QListWidgetItem
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from todo_ui import Ui_MainWindow
from task_manager import TaskManager
from task import TaskStatus


class TodoApplication(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Initialize task manager
        self.task_manager = TaskManager()

        # Setup UI connections
        self.setup_connections()

        # Setup initial state
        self.setup_initial_state()

        # Default save file
        self.current_file = "tasks.json"

        # Load existing tasks if file exists
        self.load_tasks()

    def setup_connections(self):
        """Connect UI elements to their respective methods"""
        # Button connections
        self.ui.pushButton_add.clicked.connect(self.add_task)
        self.ui.pushButton_edit.clicked.connect(self.edit_task)
        self.ui.pushButton_delete.clicked.connect(self.delete_task)
        self.ui.pushButton_complete.clicked.connect(self.mark_complete)
        self.ui.pushButton_incomplete.clicked.connect(self.mark_incomplete)

        # Enter key in line edit
        self.ui.lineEdit_newTask.returnPressed.connect(self.add_task)

        # List widget selection
        self.ui.listWidget_tasks.itemSelectionChanged.connect(self.update_button_states)

        # Menu actions (if created in Qt Designer)
        # self.ui.actionSave.triggered.connect(self.save_tasks)
        # self.ui.actionLoad.triggered.connect(self.load_tasks)
        # self.ui.actionExit.triggered.connect(self.close)

    def setup_initial_state(self):
        """Setup initial UI state"""
        self.ui.lineEdit_newTask.setPlaceholderText("Enter a new task...")
        self.update_button_states()
        self.update_task_list()

    def add_task(self):
        """Add a new task"""
        task_text = self.ui.lineEdit_newTask.text().strip()

        if not task_text:
            QMessageBox.warning(self, "Warning", "Please enter a task description.")
            return

        try:
            self.task_manager.add_task(task_text)
            self.ui.lineEdit_newTask.clear()
            self.update_task_list()
            self.save_tasks()  # Auto-save

            # Show success message
            self.statusBar().showMessage(f"Task added: {task_text}", 3000)

        except ValueError as e:
            QMessageBox.warning(self, "Warning", str(e))

    def edit_task(self):
        """Edit selected task"""
        selected_row = self.ui.listWidget_tasks.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a task to edit.")
            return

        current_task = self.task_manager.get_tasks()[selected_row]

        new_text, ok = QInputDialog.getText(
            self,
            "Edit Task",
            "Edit task description:",
            text=current_task.description
        )

        if ok and new_text.strip():
            if self.task_manager.edit_task(selected_row, new_text):
                self.update_task_list()
                self.save_tasks()  # Auto-save
                self.statusBar().showMessage("Task updated successfully", 3000)
            else:
                QMessageBox.warning(self, "Error", "Failed to update task.")

    def delete_task(self):
        """Delete selected task"""
        selected_row = self.ui.listWidget_tasks.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a task to delete.")
            return

        current_task = self.task_manager.get_tasks()[selected_row]

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete:\n'{current_task.description}'?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            if self.task_manager.delete_task(selected_row):
                self.update_task_list()
                self.save_tasks()  # Auto-save
                self.statusBar().showMessage("Task deleted successfully", 3000)

    def mark_complete(self):
        """Mark selected task as complete"""
        selected_row = self.ui.listWidget_tasks.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a task to mark as complete.")
            return

        if self.task_manager.mark_complete(selected_row):
            self.update_task_list()
            self.save_tasks()  # Auto-save
            self.statusBar().showMessage("Task marked as complete", 3000)

    def mark_incomplete(self):
        """Mark selected task as incomplete"""
        selected_row = self.ui.listWidget_tasks.currentRow()

        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a task to mark as incomplete.")
            return

        if self.task_manager.mark_incomplete(selected_row):
            self.update_task_list()
            self.save_tasks()  # Auto-save
            self.statusBar().showMessage("Task marked as incomplete", 3000)

    def update_task_list(self):
        """Update the task list display"""
        self.ui.listWidget_tasks.clear()

        for task in self.task_manager.get_tasks():
            item = QListWidgetItem(str(task))

            # Style completed tasks differently
            if task.status == TaskStatus.COMPLETE:
                font = QFont()
                font.setStrikeOut(True)
                item.setFont(font)
                item.setForeground(Qt.gray)

            self.ui.listWidget_tasks.addItem(item)

        # Update window title with task count
        stats = self.task_manager.get_task_count()
        self.setWindowTitle(f"To-Do List Manager - {stats['total']} tasks ({stats['completed']} completed)")

    def update_button_states(self):
        """Update button enabled/disabled states based on selection"""
        has_selection = self.ui.listWidget_tasks.currentRow() >= 0

        self.ui.pushButton_edit.setEnabled(has_selection)
        self.ui.pushButton_delete.setEnabled(has_selection)
        self.ui.pushButton_complete.setEnabled(has_selection)
        self.ui.pushButton_incomplete.setEnabled(has_selection)

    def save_tasks(self):
        """Save tasks to file"""
        if self.task_manager.save_to_file(self.current_file):
            return True
        else:
            QMessageBox.critical(self, "Error", "Failed to save tasks.")
            return False

    def load_tasks(self):
        """Load tasks from file"""
        if self.task_manager.load_from_file(self.current_file):
            self.update_task_list()
            self.statusBar().showMessage("Tasks loaded successfully", 3000)
        # Don't show error if file doesn't exist (first run)

    def save_tasks_as(self):
        """Save tasks to a specific file"""
        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Save Tasks",
            "tasks.json",
            "JSON Files (*.json);;All Files (*)"
        )

        if filename:
            if self.task_manager.save_to_file(filename):
                self.current_file = filename
                QMessageBox.information(self, "Success", f"Tasks saved to {filename}")
            else:
                QMessageBox.critical(self, "Error", "Failed to save tasks.")

    def load_tasks_from(self):
        """Load tasks from a specific file"""
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Load Tasks",
            "",
            "JSON Files (*.json);;All Files (*)"
        )

        if filename:
            if self.task_manager.load_from_file(filename):
                self.current_file = filename
                self.update_task_list()
                QMessageBox.information(self, "Success", f"Tasks loaded from {filename}")
            else:
                QMessageBox.critical(self, "Error", "Failed to load tasks.")

    def closeEvent(self, event):
        """Handle application close event"""
        self.save_tasks()  # Auto-save on exit
        event.accept()


def main():
    app = QApplication(sys.argv)
    window = TodoApplication()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()