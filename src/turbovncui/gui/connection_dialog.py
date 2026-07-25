from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QSpinBox, QPushButton, QMessageBox,
    QRadioButton, QButtonGroup, QWidget
)
from turbovncui.models.connection import (
    Connection, SPAN_PRIMARY, SPAN_ALL
)


class ConnectionDialog(QDialog):
    """Dialog for adding or editing VNC connections."""
    
    def __init__(self, parent=None, connection=None):
        """Initialize dialog with optional existing connection."""
        super().__init__(parent)
        self.connection = connection
        self.is_editing = connection is not None
        
        title = "Edit Connection" if self.is_editing else "Add Connection"
        self.setWindowTitle(title)
        self.setModal(True)
        self.setup_ui()
        
        if self.is_editing:
            self.load_connection()
    
    def setup_ui(self):
        """Setup the user interface."""
        layout = QVBoxLayout()
        
        # Form layout for connection details
        form_layout = QFormLayout()
        
        # Connection name
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Enter connection name")
        form_layout.addRow("Name:", self.name_edit)
        
        # Host
        self.host_edit = QLineEdit()
        self.host_edit.setPlaceholderText("Enter hostname or IP address")
        form_layout.addRow("Host:", self.host_edit)
        
        # Port
        self.port_spin = QSpinBox()
        self.port_spin.setRange(1, 65535)
        self.port_spin.setValue(5900)
        form_layout.addRow("Port:", self.port_spin)
        
        # Username
        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText("Enter username (optional)")
        form_layout.addRow("Username:", self.username_edit)
        
        # Full-screen span mode (TurboVNC -Span)
        span_widget = QWidget()
        span_layout = QHBoxLayout(span_widget)
        span_layout.setContentsMargins(0, 0, 0, 0)
        
        self.span_group = QButtonGroup(self)
        self.single_monitor_radio = QRadioButton("Single monitor")
        self.all_monitors_radio = QRadioButton("All monitors")
        self.single_monitor_radio.setChecked(True)
        self.span_group.addButton(self.single_monitor_radio)
        self.span_group.addButton(self.all_monitors_radio)
        
        span_layout.addWidget(self.single_monitor_radio)
        span_layout.addWidget(self.all_monitors_radio)
        span_layout.addStretch()
        
        form_layout.addRow("Full-screen span:", span_widget)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.save_button = QPushButton("Save")
        self.save_button.clicked.connect(self.accept)
        self.save_button.setDefault(True)
        
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.cancel_button)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
        
        # Set reasonable size
        self.resize(400, 200)
    
    def load_connection(self):
        """Load existing connection data into the form."""
        if not self.connection:
            return
        
        self.name_edit.setText(self.connection.name)
        self.host_edit.setText(self.connection.host)
        self.port_spin.setValue(self.connection.port)
        
        if self.connection.username:
            self.username_edit.setText(self.connection.username)
        
        if self.connection.span == SPAN_ALL:
            self.all_monitors_radio.setChecked(True)
        else:
            self.single_monitor_radio.setChecked(True)
    
    def get_span(self) -> str:
        """Get the selected TurboVNC Span value."""
        if self.all_monitors_radio.isChecked():
            return SPAN_ALL
        return SPAN_PRIMARY
    
    def get_connection(self) -> Connection:
        """Get the connection from the form data."""
        name = self.name_edit.text().strip()
        host = self.host_edit.text().strip()
        port = self.port_spin.value()
        username = self.username_edit.text().strip() or None
        
        return Connection(
            name=name,
            host=host,
            port=port,
            username=username,
            span=self.get_span()
        )
    
    def accept(self):
        """Validate and accept the dialog."""
        try:
            self.get_connection()
            super().accept()
        except ValueError as e:
            QMessageBox.warning(self, "Validation Error", str(e))
    
    def get_connection_data(self) -> tuple[Connection, str]:
        """Get connection data and old name (for editing)."""
        connection = self.get_connection()
        old_name = self.connection.name if self.is_editing else None
        return connection, old_name
