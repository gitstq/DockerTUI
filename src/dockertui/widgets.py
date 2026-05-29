"""
Widgets for DockerTUI.
"""

from textual.widgets import Static, Button, DataTable, Header, Footer
from textual.containers import Container, Horizontal, Vertical
from textual.reactive import reactive
from textual.message import Message
from rich.text import Text
from rich.style import Style
from typing import Optional, List
import asyncio

from dockertui.docker_client import ContainerInfo, ImageInfo, VolumeInfo, NetworkInfo


class ContainerList(DataTable):
    """Widget for displaying container list."""
    
    DEFAULT_CSS = """
    ContainerList {
        height: 100%;
        width: 100%;
    }
    """
    
    class ContainerSelected(Message):
        """Message sent when a container is selected."""
        def __init__(self, container: ContainerInfo):
            self.container = container
            super().__init__()
    
    class ContainerAction(Message):
        """Message sent when a container action is requested."""
        def __init__(self, container_id: str, action: str):
            self.container_id = container_id
            self.action = action
            super().__init__()
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._containers: List[ContainerInfo] = []
    
    def on_mount(self):
        self.cursor_type = "row"
        self.zebra_stripes = True
        self.add_columns(
            "Status", "Name", "Image", "State", "CPU%", "Memory", "Ports"
        )
    
    def update_containers(self, containers: List[ContainerInfo]):
        """Update the container list."""
        self._containers = containers
        self.clear()
        
        for container in containers:
            # Status indicator
            status_icon = "🟢" if container.is_running else "🔴"
            status = f"{status_icon} {container.status}"
            
            # Ports
            ports_str = ", ".join(container.ports[:2])
            if len(container.ports) > 2:
                ports_str += f" (+{len(container.ports) - 2})"
            
            self.add_row(
                status,
                container.name,
                container.image,
                container.state,
                f"{container.cpu_percent:.1f}%",
                f"{container.memory_usage} ({container.memory_percent:.1f}%)",
                ports_str or "-",
                key=container.id,
            )
    
    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        """Handle row selection."""
        if event.row_key and self._containers:
            for container in self._containers:
                if container.id == event.row_key:
                    self.post_message(self.ContainerSelected(container))
                    break


class ImageList(DataTable):
    """Widget for displaying image list."""
    
    DEFAULT_CSS = """
    ImageList {
        height: 100%;
        width: 100%;
    }
    """
    
    class ImageSelected(Message):
        """Message sent when an image is selected."""
        def __init__(self, image: ImageInfo):
            self.image = image
            super().__init__()
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._images: List[ImageInfo] = []
    
    def on_mount(self):
        self.cursor_type = "row"
        self.zebra_stripes = True
        self.add_columns("ID", "Tags", "Size", "Created")
    
    def update_images(self, images: List[ImageInfo]):
        """Update the image list."""
        self._images = images
        self.clear()
        
        for image in images:
            self.add_row(
                image.short_id,
                image.tag_str,
                image.size,
                image.created.strftime("%Y-%m-%d %H:%M"),
                key=image.id,
            )


class VolumeList(DataTable):
    """Widget for displaying volume list."""
    
    DEFAULT_CSS = """
    VolumeList {
        height: 100%;
        width: 100%;
    }
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._volumes: List[VolumeInfo] = []
    
    def on_mount(self):
        self.cursor_type = "row"
        self.zebra_stripes = True
        self.add_columns("Name", "Driver", "Mountpoint")
    
    def update_volumes(self, volumes: List[VolumeInfo]):
        """Update the volume list."""
        self._volumes = volumes
        self.clear()
        
        for volume in volumes:
            self.add_row(
                volume.name,
                volume.driver,
                volume.mountpoint,
                key=volume.name,
            )


class NetworkList(DataTable):
    """Widget for displaying network list."""
    
    DEFAULT_CSS = """
    NetworkList {
        height: 100%;
        width: 100%;
    }
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._networks: List[NetworkInfo] = []
    
    def on_mount(self):
        self.cursor_type = "row"
        self.zebra_stripes = True
        self.add_columns("Name", "Driver", "Scope", "Subnet")
    
    def update_networks(self, networks: List[NetworkInfo]):
        """Update the network list."""
        self._networks = networks
        self.clear()
        
        for network in networks:
            self.add_row(
                network.name,
                network.driver,
                network.scope,
                network.subnet or "-",
                key=network.id,
            )


class LogViewer(Static):
    """Widget for displaying container logs."""
    
    DEFAULT_CSS = """
    LogViewer {
        height: 100%;
        width: 100%;
        background: $surface;
        color: $text;
        padding: 1;
        overflow-y: scroll;
    }
    """
    
    logs: reactive[str] = reactive("")
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._container_name: Optional[str] = None
    
    def set_container(self, name: str):
        """Set the container name."""
        self._container_name = name
    
    def update_logs(self, logs: str):
        """Update the logs."""
        self.logs = logs
        self.update(logs)
    
    def clear_logs(self):
        """Clear the logs."""
        self.logs = ""
        self._container_name = None
        self.update("")


class InfoPanel(Static):
    """Widget for displaying Docker info."""
    
    DEFAULT_CSS = """
    InfoPanel {
        height: auto;
        width: 100%;
        background: $surface;
        padding: 1;
        margin: 1;
    }
    
    InfoPanel .title {
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    
    InfoPanel .info-row {
        margin: 0 1;
    }
    """
    
    def update_info(self, info: dict):
        """Update the info panel."""
        if not info:
            self.update("No Docker info available")
            return
        
        content = Text()
        content.append("🐳 Docker Information\n", style=Style(bold=True, color="cyan"))
        content.append("\n")
        content.append(f"  Version: {info.get('version', 'N/A')}\n")
        content.append(f"  API Version: {info.get('api_version', 'N/A')}\n")
        content.append(f"  OS: {info.get('os', 'N/A')}\n")
        content.append(f"  Architecture: {info.get('architecture', 'N/A')}\n")
        content.append(f"  CPUs: {info.get('cpus', 'N/A')}\n")
        content.append(f"  Memory: {info.get('memory', 'N/A')}\n")
        content.append("\n")
        content.append(f"  Containers: {info.get('containers', 0)} ", style=Style(color="green"))
        content.append(f"(Running: {info.get('containers_running', 0)}, ", style=Style(color="yellow"))
        content.append(f"Stopped: {info.get('containers_stopped', 0)})\n", style=Style(color="red"))
        content.append(f"  Images: {info.get('images', 0)}\n")
        
        self.update(content)


class ActionBar(Horizontal):
    """Action bar with buttons."""
    
    DEFAULT_CSS = """
    ActionBar {
        height: auto;
        width: 100%;
        background: $surface-darken-1;
        padding: 1;
        align: center middle;
    }
    
    ActionBar Button {
        margin: 0 1;
        min-width: 12;
    }
    """
    
    class ActionRequested(Message):
        """Message sent when an action is requested."""
        def __init__(self, action: str):
            self.action = action
            super().__init__()
    
    def on_mount(self):
        self.add_buttons()
    
    def add_buttons(self):
        """Add action buttons."""
        actions = [
            ("start", "▶ Start", "green"),
            ("stop", "⏹ Stop", "yellow"),
            ("restart", "🔄 Restart", "blue"),
            ("remove", "🗑 Remove", "red"),
            ("logs", "📋 Logs", "cyan"),
            ("refresh", "↻ Refresh", "white"),
        ]
        
        for action_id, label, color in actions:
            btn = Button(label, id=f"btn-{action_id}", variant="default")
            self.mount(btn)
    
    def on_button_pressed(self, event: Button.Pressed):
        """Handle button press."""
        btn_id = event.button.id
        if btn_id and btn_id.startswith("btn-"):
            action = btn_id[4:]
            self.post_message(self.ActionRequested(action))


class StatusBar(Static):
    """Status bar at the bottom."""
    
    DEFAULT_CSS = """
    StatusBar {
        height: 1;
        width: 100%;
        background: $primary;
        color: $text-on-primary;
        padding: 0 1;
        content-align: left middle;
    }
    """
    
    message: reactive[str] = reactive("Ready")
    
    def set_message(self, msg: str):
        """Set status message."""
        self.message = msg
        self.update(msg)
